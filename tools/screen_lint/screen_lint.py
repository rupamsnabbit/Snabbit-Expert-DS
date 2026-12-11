"""Screen lint — the repeat rejections, caught before the design lead sees a screen.

    python3 tools/screen_lint/screen_lint.py page  "<page name>" [--file <fileId>]   every artboard on a Paper page (Paper must be open)
    python3 tools/screen_lint/screen_lint.py boards <fileId> <artboardId> [...]      named artboards
    python3 tools/screen_lint/screen_lint.py files <dir or .jsx> [...]               Paper JSX already on disk (a walkthrough's paper/ folder)
    python3 tools/screen_lint/screen_lint.py files tools/screen_lint/selftest        the self-test: a bad screen on which every check fires

It reads Paper's own code for each screen (get_jsx, inline styles) and checks what `principles/CRAFT.md` § 5 can be
checked by a machine. Three levels:

  ERROR  the lead has rejected this every time. Fix before showing. Exit code 1.
  WARN   usually wrong; look at each one and either fix it or be able to say why it stands.
  NOTE   a fact to carry into the review (a value the token set lacks, a tall screen). Not a fault by itself.

What it cannot see: whether the screen starts from a current frame, whether the hierarchy has one hero, whether a
line survives the delete-a-line check, whether the data holds across the flow. Those are the reviewer's job
(`.claude/skills/screen-check/SKILL.md`). A clean lint is not a passed review.

Checks
  E1 font        a text node that does not render in Outfit (the status-bar clock is exempt)
  E2 dot         a middle dot in her copy (CRAFT 14)
  E3 label       OK / Submit / Continue as a label, or lorem ipsum
  E4 frame       an artboard that is neither 393 nor 360 wide (wider than 500 is a flow board and is skipped, with a line saying so)
  E5 cta         a wide filled black button (the primary action is pink)
  W1 words       more than two sentence-length lines on one screen (P1: one instruction line)
  W2 twice       the same line of text twice on one screen
  W3 primaries   more than one filled pink button on one screen (P2: one next action)
  W5 vocabulary  a word from the "Not" column of the vocabulary table
  W6 emoji       an emoji in her copy
  W7 small       a filled pink button under 48 tall
  N1 sizes       font sizes outside the type scale (copied from the frame? then an ask of core)
  N2 levels      more than five font sizes on one screen (CRAFT 8: three type levels)
  N3 colours     raw colours that are not tokens
  N4 tall        taller than one screen: check answer, visual and action are in the first fold
  N5 narrow      drawn at 360 (the device check), not 393
  N6 unbound     raw colours that equal a token: bind them on whatever you changed (exact imports carry some)

Calibrated 2026-12-11 on the 15 exact imports in Paper "Snabbit · Current library": they raise no ERROR and no WARN,
and `selftest/` (a deliberately bad screen) raises 7 errors and 5 warnings. When a check fires on an exact import of a current
frame, the check is wrong, not the frame: fix it here.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "tools", "walkthrough"))
from jsx2html import parse, Node

SCALE = {10, 12, 14, 16, 18, 20, 24, 28, 32}
BLACKS = {"#000000", "#000", "#111827", "#0f172a", "#1f2937", "#111111", "#18181b"}
PINK = {"#f70f79"}
LABELS = re.compile(r"^(ok|okay|submit|continue)$", re.I)
LOREM = re.compile(r"lorem ipsum|dolor sit amet", re.I)
VOCAB = re.compile(r"\b(worker|runner|helper|maid|gig|sign in|sign out|beneficiary|nominee)\b", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF]")
HEX = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b")
COLOUR_KEYS = ("color", "background-color", "border-color", "background", "fill", "stroke", "border", "outline-color")


def walk(n):
    yield n
    for c in n.children:
        if isinstance(c, Node): yield from walk(c)


def is_leaf(n):
    return bool(n.children) and all(isinstance(c, str) for c in n.children)


def is_text(n):
    """A text block: an element with words of its own (it may also hold inline spans)."""
    return any(isinstance(c, str) and c.strip() for c in n.children)


def text_blocks(root):
    """Text blocks, outermost first: a span inside a text block belongs to that block and inherits its font."""
    out = []
    def go(n, inside):
        mine = is_text(n) and not inside
        if mine: out.append(n)
        for c in n.children:
            if isinstance(c, Node): go(c, inside or mine)
    go(root, False)
    return out


def norm(s):
    return re.sub(r"\s+", " ", s or "").strip()


class Screen:
    def __init__(self, sid, name, jsx, tokens, width=None, height=None):
        self.id, self.name, self.tokens = sid, name or sid, tokens
        self.w, self.h = width, height
        self.root = parse(jsx)
        self.out = []          # (level, code, message)
        self.by_hex = {}
        for k, v in tokens.items():
            h = self.resolve(v)
            if isinstance(h, str) and HEX.fullmatch(h): self.by_hex.setdefault(h.lower(), k)

    # ── helpers
    def resolve(self, v):
        v = str(v or "").strip()
        for _ in range(5):
            m = re.fullmatch(r"var\((--[\w-]+)(?:,[^)]*)?\)", v)
            if not m or m.group(1) not in self.tokens: break
            v = str(self.tokens[m.group(1)]).strip()
        return v

    def px(self, v):
        m = re.fullmatch(r"(-?[\d.]+)px", self.resolve(v))
        return float(m.group(1)) if m else None

    def st(self, n, key):
        s = n.style or {}
        if key in s: return s[key]
        camel = re.sub(r"-(\w)", lambda m: m.group(1).upper(), key)
        return s.get(camel)

    def add(self, level, code, msg):
        self.out.append((level, code, msg))

    def status_bar_nodes(self):
        skip = set()
        for n in walk(self.root):
            t = norm(n.text())
            h = self.px(self.st(n, "height")) or 0
            if re.match(r"^\d{1,2}:\d{2}", t) and len(t) <= 6 and (is_leaf(n) or 40 <= h <= 60):
                for m in walk(n): skip.add(id(m))
        return skip

    # ── checks
    def run(self):
        root = self.root
        w = self.w or self.px(self.st(root, "width"))
        h = self.h or self.px(self.st(root, "height"))
        self.size = f"{int(w) if w else '?'} × {int(h) if h else 'auto'}"
        self.board = bool(w and w > 500)          # a flow board or notes artboard, not a phone screen
        if self.board: return self
        if w and int(w) not in (393, 360):
            self.add("ERROR", "E4 frame", f"artboard is {int(w)} wide; current screens are 393 (360 is the device check)")
        elif w and int(w) == 360:
            self.add("NOTE", "N5 narrow", "drawn at 360 wide; current frames are 393 × 852")
        if h and h > 900:
            self.add("NOTE", "N4 tall", f"{int(h)} tall: check the answer, the visual and the action sit in the first 852")

        skip = self.status_bar_nodes()
        texts = [(n, norm(n.text())) for n in text_blocks(root) if norm(n.text()) and id(n) not in skip]

        sizes, off, seen, long_lines = set(), set(), {}, []
        for n, t in texts:
            fam = self.resolve(self.st(n, "font-family") or "")
            first = fam.split(",")[0].strip().strip("'\"").lower()
            asset_numeral = first == "bebas neue" and re.fullmatch(r"[-\d]{1,3}", t)   # the number drawn on a red card
            if first != "outfit" and not fam.startswith("var(--font-sans") and not asset_numeral:
                what = f"in {fam.split(',')[0].strip()}" if fam else "with no font set (Paper falls back to the system face)"
                self.add("ERROR", "E1 font", f'"{t[:40]}" renders {what}  [{n.attrs.get("id", "")}]')
            fs = self.px(self.st(n, "font-size"))
            if fs:
                sizes.add(fs)
                if fs not in SCALE: off.add(fs)
            if "·" in t:
                self.add("ERROR", "E2 dot", f'middle dot in "{t[:50]}"  [{n.attrs.get("id", "")}]')
            if LABELS.match(t):
                self.add("ERROR", "E3 label", f'"{t}" as a label: name the outcome with a verb')
            if LOREM.search(t):
                self.add("ERROR", "E3 label", f'placeholder text: "{t[:40]}"')
            m = VOCAB.search(t)
            if m: self.add("WARN", "W5 vocabulary", f'"{m.group(0)}" in "{t[:50]}" (see the vocabulary table)')
            if EMOJI.search(t): self.add("WARN", "W6 emoji", f'emoji in "{t[:40]}"')
            data = "|" in t or len(re.findall(r"\d+", t)) >= 2          # a row of data (ids, times, amounts), not a sentence
            if len(t.split()) >= 7 and not data and t not in long_lines: long_lines.append(t)
            if len(t.split()) >= 5 and not data: seen.setdefault(t.lower(), []).append(n)

        if len(long_lines) > 2:
            self.add("WARN", "W1 words", f"{len(long_lines)} sentence-length lines (P1: one instruction line; run the delete-a-line check):")
            for t in long_lines[:6]: self.add("WARN", "", f'    "{t[:90]}"')
        for t, ns in seen.items():
            if len(ns) > 1: self.add("WARN", "W2 twice", f'said {len(ns)} times: "{t[:60]}"')
        if off:
            self.add("NOTE", "N1 sizes", "font sizes outside the scale: " + ", ".join(f"{s:g}" for s in sorted(off)) + " (from the source frame? list as an ask of core)")
        if len(sizes) > 5:
            self.add("NOTE", "N2 levels", f"{len(sizes)} font sizes on one screen: " + ", ".join(f"{s:g}" for s in sorted(sizes)))

        # buttons: a short label on a filled, rounded box about one row tall
        pinks = []
        for n in walk(root):
            if id(n) in skip: continue
            hh = self.px(self.st(n, "height"))
            bg = self.resolve(self.st(n, "background-color") or "").lower()
            label = norm(n.text())
            if not (hh and 36 <= hh <= 64 and bg and self.st(n, "border-radius") and label and len(label.split()) <= 5): continue
            if any(isinstance(c, Node) and self.px(self.st(c, "height")) == hh and self.st(c, "background-color") for c in n.children): continue
            ww = self.px(self.st(n, "width"))
            wide = (ww is None and (self.st(n, "align-self") == "stretch" or self.st(n, "flex-grow") or self.st(n, "flex"))) or (ww or 0) >= 200
            if bg in PINK or "primary-600" in str(self.st(n, "background-color")) or "interactive-default" in str(self.st(n, "background-color")):
                if wide: pinks.append(label)
            if bg in BLACKS and wide and hh >= 44:
                self.add("ERROR", "E5 cta", f'"{label}" is a filled black button; the primary action is pink')
            if wide and hh < 48 and bg in PINK:
                self.add("WARN", "W7 small", f'"{label}" button is {hh:g} tall (targets are 48 or more)')
        if len(pinks) > 1:
            self.add("WARN", "W3 primaries", f"{len(pinks)} filled pink buttons: " + " / ".join(pinks[:4]) + " (one next action; ignore if one is on the screen behind a sheet)")

        # colours
        unbound, raw = {}, set()
        for n in walk(root):
            if id(n) in skip: continue
            for k, v in (n.style or {}).items():
                kk = re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), k)
                if not any(kk.startswith(c) for c in COLOUR_KEYS): continue
                for hx in HEX.findall(str(v)):
                    tok = self.by_hex.get(hx.lower())
                    if tok: unbound[hx.lower()] = tok
                    else: raw.add(hx.lower())
        if unbound:
            self.add("NOTE", "N6 unbound", f"{len(unbound)} raw colours equal a token; bind the ones on what you changed, e.g. " + ", ".join(f"{h} → {t}" for h, t in list(unbound.items())[:4]))
        if raw:
            self.add("NOTE", "N3 colours", f"{len(raw)} raw colours that are not tokens: " + ", ".join(sorted(raw)[:8]))
        return self


def report(screens):
    e = w = 0
    boards = [s for s in screens if getattr(s, "board", False)]
    screens = [s for s in screens if not getattr(s, "board", False)]
    for b in boards: print(f"– {b.name}   {b.size}   skipped: wider than a phone, read as a flow board")
    for s in screens:
        errs = [o for o in s.out if o[0] == "ERROR"]; warns = [o for o in s.out if o[0] == "WARN" and o[1]]
        e += len(errs); w += len(warns)
        mark = "✗" if errs else ("!" if warns else "✓")
        print(f"\n{mark} {s.name}   {s.size}   [{s.id}]")
        for level in ("ERROR", "WARN", "NOTE"):
            for lv, code, msg in s.out:
                if lv == level: print(f"    {lv:<5} {code:<13} {msg}" if code else f"                        {msg}")
    clean = sum(1 for s in screens if not any(o[0] in ("ERROR", "WARN") for o in s.out))
    print(f"\n{len(screens)} screen(s) · {e} error(s) · {w} warning(s) · {clean} clean")
    print("A clean lint is not a passed review: run the reviewer next (.claude/skills/screen-check/SKILL.md).")
    return 1 if e else 0


def from_files(paths):
    files = []
    for p in paths:
        if os.path.isdir(p): files += sorted(os.path.join(p, f) for f in os.listdir(p) if f.endswith(".jsx"))
        else: files.append(p)
    out = []
    for f in files:
        d = os.path.dirname(f); tokens, names, dims = {}, {}, {}
        pj = os.path.join(d, "paper.json")
        if os.path.exists(pj):
            j = json.load(open(pj)); tokens = token_map(j.get("tokens")); names = {a["id"]: a["name"] for a in j.get("artboards", [])}; dims = {a["id"]: a for a in j.get("artboards", [])}
        sid = os.path.basename(f)[:-4]
        out.append(Screen(sid, names.get(sid), open(f).read(), tokens, dims.get(sid, {}).get("width"), dims.get(sid, {}).get("height")).run())
    return out


def token_map(tokens):
    """Paper's get_tokens → {--name: value}, whatever shape it comes in."""
    m = {}
    if isinstance(tokens, dict):
        for k, v in tokens.items():
            if isinstance(v, dict): v = v.get("value", v.get("resolvedValue"))
            if isinstance(v, (str, int, float)): m[k if str(k).startswith("--") else "--" + str(k)] = v
    elif isinstance(tokens, list):
        for t in tokens:
            if isinstance(t, dict) and "name" in t:
                k = t["name"]; m[k if k.startswith("--") else "--" + k] = t.get("value", t.get("resolvedValue", ""))
    return m


def from_paper(file_id, page_id=None, ids=None):
    from walkthrough import Paper
    p = Paper()
    args = {"fileId": file_id}
    if page_id: args["pageId"] = page_id
    info = p.json("get_basic_info", args)
    tokens = token_map(p.json("get_tokens", {"fileId": file_id}).get("tokens"))
    boards = [a for a in info["artboards"] if not ids or a["id"] in ids]
    if ids:
        known = {a["id"] for a in boards}
        boards += [{"id": i, "name": i} for i in ids if i not in known]
    return [Screen(a["id"], a.get("name"), p.call("get_jsx", {"fileId": file_id, "nodeId": a["id"], "format": "inline-styles"}), tokens,
                   a.get("width"), a.get("height")).run() for a in boards]


def main(argv):
    if len(argv) < 2 or argv[0] not in ("page", "boards", "files"): sys.exit(__doc__)
    if argv[0] == "files": return report(from_files(argv[1:]))
    if argv[0] == "boards": return report(from_paper(argv[1], ids=argv[2:]))
    from walkthrough import find
    name, file_id = argv[1], (argv[argv.index("--file") + 1] if "--file" in argv else None)
    hits = [h for h in find(name) if not file_id or h["file"] == file_id]
    if not hits: sys.exit(f'No Paper page called "{name}" in the open or recent files.')
    if len(hits) > 1: sys.exit("More than one page has that name; pass --file <fileId>:\n" + "\n".join(f'  {h["file"]}  {h["file_name"]}' for h in hits))
    return report(from_paper(hits[0]["file"], page_id=hits[0]["page"]))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
