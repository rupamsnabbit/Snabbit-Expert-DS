# Snabbit Expert Design System — agent instructions

> Identical to `CLAUDE.md`. Cursor, Codex and other tools read this file; Claude reads `CLAUDE.md`. Edit both together.

This repository is the **mobile design system** for the Snabbit Expert app (Compose Multiplatform, Android + iOS). It is not the app; it holds tokens, principles, component specs and the documentation site that is generated from them. Anything you produce here — a spec, a component, a screen mockup, a translation of a reference — must follow the files below. They are binding, in this order of precedence: the user's explicit instruction → **the current Figma screens** (how it looks) → `principles/` (how it behaves) → `tokens/` → this file.

## The visual law — current Figma wins

Decided by the design lead on 2026-11-13 (`DECISIONS.md`). **How a screen looks is decided by the current Figma screens, not by the specs in this repository.** The specs were written in September 2026 as a reform of the app; the app and the team's Figma moved on, and work drawn from the specs was rejected as "not like our designs". So:

- **Current Figma decides the look**: frame size and margins, case, type styles, surfaces (gradients, shadows, tints), icons, assets, and every word already on a screen. The current files are listed in `references/SCREENS.md` § *Current working files*.
- **The Master is where you look first.** *Expert App (Master)* (`crIpLr3EAN0l6U9s7HerTj`, page *All flows*) holds every current screen of the app on one board, stage by stage, built by the design lead for the founder (`DECISIONS.md` 2026-12-11). It says which screens the app has and which version of each is current. `references/master/README.md` indexes every row and screen with its node id. Find the screen there before opening any other file. If a working file has a newer version of the same screen, say so in one line and ask; never pick silently. Never read from its page *Sources (Not to refer)*.
- **Principles decide the behaviour**: one next action, target sizes, states, sound, safety, four scripts. A principle never restyles a current screen by itself.
- **Specs are proposals where they differ.** A departure in a spec's *What changes* table is not drawn unless the design lead asks for it. Where a spec and a current frame disagree and the difference matters to the task, say so in one line and ask; never resolve it silently in the spec's favour.
- **Every first drawing is an import.** Find the nearest current frame, bring it into Paper as it is, check it against the Figma screenshot, then make only the project's change on it. A screen with no current frame borrows a sibling frame's card, row or sheet. Drawing a screen from the specs alone is the failure this section exists to stop.
- **Craft rules learned in review** are in `principles/CRAFT.md`. Read it before showing anything.

Known differences, and the ruling for each:

| | Specs and tokens say | Current Figma has | When drawing |
| --- | --- | --- | --- |
| Frame | 360 × 800, margin 16 | 393 × 852, margin 20 on full screens | Draw at 393 × 852 with the source frame's margins. 360 × 800 stays the device check (P8) |
| Case | Sentence case, no caps | Title Case actions (*Turn On Data*, *Complete Job*), caps labels (*TIME LEFT*, *MOBILE DATA OFF*) | As the frame has it |
| Type | 400 / 500 / 600, smallest 12 | `H3/20-Bold`, `Small/10-Medium` exist | The library's text styles, by their names |
| Surfaces | Flat, border hierarchy | Gradient heroes, soft card shadows, tinted bands | As the frame has it |
| Icons | Phosphor `regular` outline | Filled glyphs in discs, library icon set | The frame's icon. Phosphor only for a meaning no current frame has, in the weight of its neighbours |
| Words | Shield, sentence-case labels | *Snabbit Kavach*, *Login*, *Your Hotspot* | The word on the screen |
| Misses | "No red shouting" (P6) | The red card moment is loud on purpose | As the frame has it; dignity lives in the copy |

A row in this table is closed by updating the spec or token to match, never by restyling the screen.

## Read before doing anything

0. **The nearest current frame.** `references/master/README.md` (the Master board: every current screen, by stage, with node ids), then `references/current/README.md` (frames already imported into the Paper library) and `references/SCREENS.md` § *Current working files* → look at the frame closest to what you are about to draw. This comes before any spec.
1. `principles/PRINCIPLES.md` — who the expert is, the ten principles, the new-job reference case, the 16-row component acceptance checklist, the vocabulary. **Read in full on every task that touches UI.**
2. `principles/EXTENDING.md` — the three tiers, the rule of three, and the **reference read** procedure for screenshots and inspiration. **Read whenever the user shares a screenshot, a Mobbin/Pinterest/Dribbble link, says "something like this", or asks not to stick strictly to the system.**
3. `tokens/tokens.json` — the machine-readable source of truth for colour, type, spacing, radius, border, elevation, icon, button and grid values. `tokens/DESIGN_TOKENS.md` is the human-readable contract of the same values.
4. `components/*.md` — one spec per core component (anatomy, states, tokens, behaviour, checks). Read the spec of a component **you are changing or adding**; for a component you are only reusing, the current frame is the reference. Do not read all 45 before every task.
5. `principles/CRAFT.md` — what review has rejected and what passed. Short; read before showing a screen.

## Hard rules

- **Build from the current app, and prove it before you draw.** No screen is drawn — in Paper, Figma or code — until its **build plan** exists: every screen mapped to the current frame it starts from and what changes on it, and every new region mapped to what it is built from, in this order of sources and no other: current Figma frame → shipped app → `patterns/` → `components/` → Mobbin → invention. See *Before you draw a screen* below. A screen without a plan is Tier 0.
- **Tokens only — with the library's values.** No raw hex, dp, sp, radius or shadow that you made up. Every value is a token from `tokens/tokens.json` (`textPrimary`, `spacing.5`, `radius.lg`, `ButtonLg`) or, when a current frame uses something the token set does not have yet (a gradient, a shadow, 10 px, Bold), the Figma library's own variable or style, copied exactly and listed in the project's `SCOPE.md` → *Asks of core* as a token to add. Copying the frame's value is not a violation; inventing a value is.
- **Light mode only** for now. Do not invent dark-mode values.
- **Outfit** is the only type family. Sizes and line heights come from the type scale and the Figma library's text styles; nothing else. Indic scripts fall back to the system face — never add a second family; use line height × 1.15 where Hindi/Marathi/Kannada may appear.
- **Icons as the current frame has them; Phosphor for anything new.** An icon that exists in a current frame is used as drawn — its glyph, weight, disc and colour. A meaning no current frame has takes a Phosphor icon in the weight of the icons around it (never `thin`, `light`), registered in `foundations/icons.md`. No emoji as icons.
- **Assets are two layers and registered.** Illustration (flat vector, soft shading, pink stage) for scenes, pictograms, characters, faces; metallic 3D only for rewards (badges, tiers, coins, red cards). Check `foundations/assets.md` before creating or placing one; one asset, one meaning; use the class's style prompt and the reference sheet; never make an informational asset glossy or a reward flat. Source archive: Figma *Snabbit Assets* (`QhbyjXwWU3rukCUuDcLuRD`).
- **Tier every piece of UI** as Core / Composition / Local per `EXTENDING.md`, and say which. Never produce Tier 0 (a detached, hand-styled, unnamed thing).
- **One project, one boundary.** Project work lives in `projects/<slug>/` — the PRD verbatim, its reference reads, its tier table, its scope contract. While building a project, read **that project's folder and the system** (`tokens/`, `components/`, `foundations/`, `principles/`, `patterns/`); **never another project's folder**. Another project's ask is a different ask from a different stakeholder, not context. Every decision traces to this project's ask, the principles or the tokens. Work travels between projects only as a capability landed in the shared system — never as content copied from another project. **Read `projects/ACTIVE` before any project work** — it names the one project in play, and is how a new session knows where it is; if it says `none`, ask. A project may start without a PRD: capture the ask into `prd.md` and get it confirmed before designing. See `projects/README.md`; run it with the `prd` skill.
- **Translate, don't transplant.** A reference supplies ideas (structure, order, interaction); the system supplies expression (tokens, components, voice). "Don't stick strictly to the design system" means *run the reference read and translate*, never *restyle the screenshot*.
- **Principles pass.** Anything with a state, an action or text runs the acceptance checklist in `PRINCIPLES.md`. Cite principle numbers when you make or request a change (*"P3: decline is adjacent to accept"*).
- **Vocabulary.** Expert (not worker/runner/helper), Job, Shift, Login/Logout, Check in/out, Earnings, Payout, Tier, Streak, SOS, Kavach, Hub. See the table in `PRINCIPLES.md`. A word already on a current screen is the word.
- **Copy: keep what is on the screen; write only what is new.** A label that exists in a current frame stays exactly as it is — wording and case. Only a string with no current equivalent is written, and it is written in the register of the screens around it: plain, short, simple but not casual, numbers first, no internal terms, no middle dot, fitted for Hindi, Kannada and Marathi at large font size (`foundations/content.md`, `principles/CRAFT.md` § Copy). New actions are verbs (*Accept Job*), never *OK / Submit / Continue*; the § 9 banned list is enforced by the lint.
- **Show, don't tell — words are the last medium.** Picture → shape → icon → number → word, in that order (P1 · *Text is the last medium*). One instruction line per task screen; a sequence of steps is a sequence of screens, never a numbered list of sentences; a rule about what to avoid goes into the picture or the voice line, not a caption; context she already has is not repeated on a step screen. Say only what is new to her or what she could get wrong — she does this job every day, and explaining more is talking down to her, not being kind. A placeholder illustration is *described* (what it must show), never compensated for with text. Understanding the persona is not the same as writing it onto the screen: the persona tells you what to leave out.

## When the user shares a screenshot or reference

Do the six-step reference read in `principles/EXTENDING.md` and deliver step 6 (reference and translation side by side, every difference stated as one sentence). Save the screenshot and the read to `references/` with a short `.md`. Do not start drawing or coding before step 4 (tier named).

**Mobbin is source four of five** (*Before you draw a screen*, below): it is reached only for a region the shipped app, `patterns/` and `components/` cannot build, and the plan row says what was tried. When it is reached, **Mobbin is the preferred source of inspiration** (`EXTENDING.md` § Where inspiration comes from): it shows shipped flows with their states, which is the standard of evidence this system holds. Search Mobbin by *flow* (onboarding, check-in, earnings, payout, referral, permissions, offline), prefer worker-side and low-literacy-audience apps, read three apps' versions before translating, save the flow and its read under `references/<app>-<flow>/` (internal only — never published, never traced), then translate. Pinterest and Dribbble are for mood only; nothing structural is borrowed from a screen that never shipped.

**Browse where the design lead can watch.** When asked to look at Pinterest, Dribbble or any website for references, open it in the built-in browser pane of the Claude window and bring the pane forward, so the search is seen as it happens (the lead, 2026-12-11). Never search out of sight and report back afterwards. Mobbin through its connector is the exception; say what was searched.

## Projects — one project, one boundary

An ask — a PRD, or a conversation that starts "let's build X" — becomes a project in `projects/<slug>/` (`cp -r projects/_template projects/<slug> && echo "<slug>" > projects/ACTIVE`) holding `prd.md` (the ask, written down once and never edited afterwards — disagreements go to *Open questions*), **`BUILD.md`** (the build plan — every region of every screen mapped to the component it is built from, written before drawing), `SCOPE.md` (the contract: boundary, answers with, asks of core, sits beside, open questions, log), `TIERS.md` (every surface placed in a tier before anything is drawn) and `reads/` (that project's reference reads).

**A new session starts by reading `projects/ACTIVE`** — one slug, or `none`. That file, not the conversation, is what makes the boundary survive a new chat: it says which project is in play, and `SCOPE.md` → *Status* and *Log* say what was done last and what is next. Never infer the project from the git branch, from recently edited files, or from what happens to be open. Switching is explicit ("switch to `<slug>`"), carries nothing across, and rewrites `ACTIVE`. One project per sitting.

**The guard.** `ACTIVE` can change from another chat while an older conversation is still being typed in. So before every write to a project folder, re-read `projects/ACTIVE`: if it names a different project than the session has been working on, **stop, write nothing, name both, and ask which is right** — never resolve it silently, and never rewrite `ACTIVE` to match what the session believes. `ACTIVE` is written only when the user has just said which project is in play.

**A project does not need a PRD to exist.** "Let's start a new project" is a valid start: create the folder, set `ACTIVE`, then capture the ask into `prd.md` in the detail a PRD would carry — what, for whom, what problem, in and out of scope, already decided, still open — read it back, get it confirmed, and only then design. Once confirmed it is evidence and is not edited. An ask that stays in conversation drifts and cannot be checked against later.

The project folder is a **workspace**, not a second library. Working files stay in it; finished outputs graduate to the shared system — `patterns/<flow>.md`, `briefs/<slug>-<thing>.md`, changes to `components/`, `tokens/`, `foundations/` — because the expert uses one app and the app has one pattern library.

Projects never read each other. They meet in exactly one place: the system. When a project needs something core does not have, that is an *ask of core*, made per `EXTENDING.md` → *Changing core* and named in `SCOPE.md`; once landed, every project has it, including ones not started. Solving it privately inside the project folder is a fork, and a fork is Tier 0.

A new ask is usually a **variant of a flow that already exists**, not a new flow — `patterns/check-in-out.md` is already a job cycle, and *Shift* already has a meaning in the vocabulary table. Name the relationship in `SCOPE.md` → *Sits beside* at intake. A second pattern file that duplicates four of five screens is how the system rots.

Two projects at once: land the shared core changes from both tier passes first, then finish one end to end, then the other. Sequence, do not interleave.

## Repository layout

```
tokens/         DESIGN_TOKENS.md (contract) · tokens.json (source of truth)
principles/     PRINCIPLES.md · EXTENDING.md · CRAFT.md (what review rejects and what passes)
components/     one spec per core component (button.md, …); each has a live page site/components/<name>.template.html
projects/       one folder per project — prd.md (the ask: a PRD verbatim, or captured in conversation) · SCOPE.md (contract, asks of core, log) · TIERS.md · reads/; ACTIVE names the project in play; `_template/` to copy; walkthrough/<page>/ — flow.json (the taps) and the built walkthrough of a Paper page
briefs/         Tier 3 / change-to-core briefs (template in EXTENDING.md)
patterns/       one flow per file (new-job-alert.md, …); each has a page site/pattern-<name>.html built by build_doc.py
references/     SCREENS.md (the screen files: current working files, which pages are read, shipped vs proposed) · master/ (README.md — index of the Master board: every current screen by stage, with node ids; rows/ — one picture per row, local only) · current/ (README.md — the Paper library of imported current frames · IMPORT.md — how to import one) · reference screenshots + their reads
foundations/    icons.md (Phosphor meaning register) · assets.md (illustration style lock + register) · motion.md (durations, easing, timeouts, reduced motion) · type.md (four scripts: fallback faces, ×1.15, budgets, wrapping, font scale) · accessibility.md (measured contrast, targets, focus, screen reader, test pass) · content.md (voice, grammar, actions, states, formats, spoken copy, four-language process, vocabulary, banned words)
DECISIONS.md    dated design decisions and their consequences
GOVERNANCE.md   status lifecycle (Proposed → Reconciled → Stable), review step, how changes are recorded, releases
CHANGELOG.md    one section per release, Unreleased on top — a line for anything that changes what a designer or engineer must do
ROADMAP.md      what is done and what is left (components, foundations, patterns, governance) — update in the same commit as the work
audit/          FIGMA_AUDIT.md — tier classification of every Figma frame · BENCHMARK.md — gaps vs M3/Base/Asphalt · frames.json
tools/screen_lint/  screen_lint.py — the repeat rejections checked from Paper's own code before a screen is shown (selftest/ is a bad screen on which every check fires); run with the `screen-check` skill, which adds a fresh reviewer
tools/walkthrough/  a Paper page → a tap-through walkthrough on the Android emulator (walkthrough.py · shell.html · serve.py · open.sh); run with the `walkthrough` skill
site/           generated documentation site
  build.py               tokens.json + template.html → index.html
  build_doc.py           any markdown → page in site chrome (principles.html, benchmark.html)
  build_audit.py         audit/frames.json + classification → audit.html + FIGMA_AUDIT.md
  lint.py                spec lint (tokens, motion, icons, sections, pairing, nav, staleness)
  index.html · principles.html · benchmark.html · audit.html · template.html
```

## Commands

```bash
bash site/build_all.sh   # rebuild every page: tokens, docs, components, audit — ends with the lint report
python3 site/lint.py     # spec lint alone; exit 1 on errors (raw hex, off-scale ms, unregistered icons, missing sections, stale pages)
python3 tools/screen_lint/screen_lint.py page "<Paper page>"   # screen lint: fonts, dots, labels, frame, CTAs, words (Paper open); run through the screen-check skill
```

`build_all.sh` runs `site/build.py` (tokens.json → index.html + site/components/*.html), `site/build_doc.py` for each markdown doc, and `site/build_audit.py`. Add new docs/components to `build_all.sh` **and** to the site nav in `site/nav.py`.

Status changes, reviews and releases follow `GOVERNANCE.md`; behaviour changes get a line in `CHANGELOG.md` § Unreleased. Regenerate the site in the same change as the source you edited. Never hand-edit a generated `site/*.html`. **Run `python3 site/lint.py` before committing** and fix every ERROR: E1 raw hex · E2 millisecond not on the motion/timeout scale · E3 Phosphor icon not registered in `foundations/icons.md` · E4 spec missing *What changes* / *Accessibility* / *Figma reconciliation* / checklist · E5 spec without a template (or the reverse) · E6 nav ↔ build mismatch · E7 generated page older than its source. Warnings (banned copy such as *OK / Submit / Continue / Oops*) are to be fixed too unless the line is quoting what *not* to write.

## Before you draw a screen — the build plan

Tech has low bandwidth and the system is large. Both facts point the same way: **read the system first, build from it,
and write down what each part is built from before the first artboard.** This is a gate, not advice.

**1. Find the frame, then read what the change touches.** For each screen, find the nearest current frame
(`references/master/README.md` first, then `references/SCREENS.md` § *Current working files*) and screenshot it; that frame is how the screen looks. Then read
`references/shipped-app-*/` and the `patterns/` and `components/` files **for the regions you are changing or adding**
— not all of them. Most of what a new region needs already exists under a name you have not searched for: a ledger is
a `Statement`, a tracker header is a `HeroCard`, a week is a `WeekStrip`, a money row is a `ListItem` with `Amount S`
— search `components/README.md` by what the region *does* before concluding nothing fits.

**2. Write `projects/<slug>/BUILD.md` before drawing.** First a **From** map — one line per screen: *screen → the
current frame it starts from (file, node) → what changes on it*. A screen whose line says *nothing changes but the
words* needs no region rows. Then one row per region that is **changed or new**:

| Screen · region | Built from | Source | Inherits | Tried first |
| --- | --- | --- | --- | --- |
| D1 · order line | `Statement` row | `components/statement.md` § Anatomy | 48 dp row · label BodyLg · description BodyMd secondary · signed Amount M trailing · space between rows, one Divider before the total | — |
| A2 · pouch row | `ListItem` `selection` + `current` | `components/list-item.md` | — | — |
| C1 · split bar | *none — Mobbin* | `references/mobbin-…` | `ProgressBar S` track and radius | `ProgressBar` (one segment only) · `Statement` band (no split) |

- **Built from** names a component and its kind, or the shipped screen. *Composition* is allowed only when every part inside it is named.
- **Source** is a file in this repository. Mobbin appears in this column only when the three system sources are exhausted **and** *Tried first* says which components were tried and why each failed.
- **Inherits** is the partial-reuse column, and it is the one this rule exists for. **When no whole component fits, the region still takes the nearest component's anatomy** — row height, type roles, spacing, the amount format, the divider rule — and names it here. A new row that ignores `Statement`'s 48 dp and `BodyLg`/`BodyMd` pairing because it "isn't a statement" is the failure this column prevents.
- **Tried first** is empty only when *Built from* is a system component.

**3. Only then draw — import, check, change.** Bring each source frame into Paper as it is, put its Figma screenshot
beside your import and fix every difference, and only then make the change the *From* line names. The plan is the
checklist for the review: a screen with no *From* line, a changed region with no row, or a row whose source is Mobbin
with an empty *Tried first*, is rejected as Tier 0 regardless of how it looks. Draw the pictures, shapes and numbers
first and the words last.

**4. Then take words away.** Before a screen is shown to anyone, run P1's delete-a-line check: remove each line of
text in turn, and any line whose loss costs her nothing — because the picture, the Timer, the icon or the number
already says it, or because she already knows it — stays removed. More than one instruction line, or a numbered list
of instructions, means the screen is really several screens. A first draft that is "too explanatory" has failed this
step, not the persona.

**5. Then check, before anyone sees it.** Run the `screen-check` skill on the page: the screen lint
(`python3 tools/screen_lint/screen_lint.py page "<page>"`), then a fresh reviewer who sees only the screens, their
source frames and `principles/CRAFT.md`. Fix every lint ERROR; fix or answer every reviewer finding. Show the screens
with what the check found, what you fixed and what stands. The design lead is never the first to find a system font,
a middle dot or a third paragraph. A screen shown without the check is shown unfinished; if a half could not run
(Paper closed, a Figma-only build), say which.

**Why the step and not the instinct.** The Beauty setup-photo screen (2026-09-28,
`references/setup-photo-text-vs-visual-2026-09-28/`) was drawn with a title, a heading, two numbered instruction
lines, a caption rule, a customer card, a Kavach banner and nine product rows on one scroll — every line was true and
the persona was understood, and it still read like explaining to a child. The shipped flow says the same with a setup
scene, a Timer ring, one line and one Button per screen: arrange → camera → saving → started.

**Why the file and not the memory.** The Beauty inventory ledger (September 2026) was drawn with a new tile grid and
a new two-segment bar while `patterns/payout.md` already described the ledger as a statement and the app already
shipped the statement card. The designer had read those files once. A plan row saying *Built from: Statement* would
have taken thirty seconds and saved a sprint.

## Designing on Paper

The design lead draws in **Paper** (the desktop app), not in a prototype. The Paper file *Snabbit* (team *Rupam's Team*) carries the full token set exported from `tokens/tokens.json` on 2026-09-10 — 153 tokens named `--color-text-primary`, `--text-body-lg`, `--leading-body-lg`, `--spacing-5`, `--radius-lg`, `--spacing-border-thin`, `--spacing-elevation-floating`, `--container-content`, and so on, each with its DS description. When drawing or editing in Paper:

- **The app's look, not Paper's.** Paper's own guide asks for minimalism, editorial type, a mood palette and few gradients or shadows. None of that applies here: the look is the current Figma screens (*The visual law*, above). Skip Paper's design brief; the brief is the source frame.
- **Start from the library.** The Paper file *Snabbit · Current library* holds the current frames imported exactly (`references/current/README.md` lists them). A project file is a **clone of that file** (`create_file { cloneFileId }`), so it starts with the tokens and the real screens. An artboard begins as a duplicate of the nearest library artboard (`duplicate_nodes`, then `set_text_content`), or — when the library has no such frame — as a fresh import of its source frame at **393 × 852** following `references/current/IMPORT.md`, which is then added to the library. New markup is written only for a region no imported screen has.
- **Tokens by variable, always.** Every colour, size, line height, spacing and radius is `var(--…)` from the file's token set. A value the source frame has and the token set lacks (a gradient, a shadow, 10 px) is copied exactly from the frame and noted as an ask of core; a value you made up is the same violation as in a spec. Illustration accents (`--color-illustration-yellow`) only inside illustration assets.
- **Components as the app draws them.** Draw a control as the current frame draws it; use the spec (`components/<name>.md`) for the states and behaviour the frame does not show. Anything that is neither in a current frame nor a core component is Tier 3 and gets a brief in `briefs/` (`principles/EXTENDING.md`).
- **Flows, not loose screens.** Lay a journey out on a flow board — lanes per case, tap labels on arrows — and put alternatives side by side on their own page (`principles/CRAFT.md` § Showing work).
- **Mobbin, Pinterest, Dribbble, screenshots:** Mobbin first (shipped flows, states); run the six-step reference read in `EXTENDING.md` first and translate — structure, order and interaction may be borrowed; colours, faces, radii, shadows and copy may not. Off-palette colour is not a style choice here: for a low-literacy user colour is a language (P6). A campaign or celebration surface that needs more than the palette proposes a token, it does not paste a hex.
- **Type in Paper** is size + line height + weight, taken from the source frame's text style; the Indic rule (line height × 1.15) is applied by picking the next leading up when a container holds Hindi, Marathi or Kannada. No letter-spacing. Case and weight are the frame's.
- **Keep the token set in sync.** When `tokens.json` changes (a release per `GOVERNANCE.md` § 4), re-export to Paper the same day and note it in `CHANGELOG.md` § Site. The Paper file is a consumer of the tokens, never a source.
- **Copy** on any Paper screen is the source frame's own strings; a new string follows the *Copy* hard rule above — never lorem ipsum, never `OK` / `Submit` / `Continue`.
- Screens that become evidence for a spec are exported as PNG into `references/` with a short `.md`, like any other reference.

Nothing in this repository is a prototype of a design: the live pages under `site/` exist so engineers and reviewers can see behaviour; the visual source of truth for a new screen is the Paper file, and the spec is what makes it buildable. The one exception is a **walkthrough** (`DECISIONS.md` 2026-09-29): a Paper page played on the Android emulator so people can tap through a flow instead of reading screenshots. It is built only from Paper's own code by `tools/walkthrough/` and the `walkthrough` skill, lives in `projects/<slug>/walkthrough/<page>/`, never redraws a screen or invents a state Paper did not draw, is never evidence for a spec, and is not published on claude.ai.

## Publishing

The site deploys to GitHub Pages from `main` via `.github/workflows/pages.yml` (builds `site/` and publishes it). That is the canonical URL. Do **not** publish per-component artifacts on claude.ai — one link per component clutters the gallery; the site is the library.

## Figma

**The Master** (from 2026-12-11): *Expert App (Master)* (`crIpLr3EAN0l6U9s7HerTj`), page *All flows* (`24:2`) — every current screen on one board; indexed in `references/master/README.md`. Look there first.

**Current working files** (the visual law, from 2026-11-13): *Expert (Sahil)* (`KiQaNqLFaH1orma4Uf7hzU`) and *Expert App (Rupam)* (`cIAH24e13VZJu31OmiMWrj`) — where new work is drawn; pages and what has been read are in `references/SCREENS.md` § *Current working files*. Look there for a screen the Master does not have, or a version newer than the Master's.

Design file: *Expert App — Design System 2.O* (`QjXqQZVAqLoRmH1j7foH1I`), Components page `1:3886`. **Screen files** (what actually ships): *Expert App 2.0* (`Q0YzzdKk21ayyKHjvCGPzM`), *Shift – Job Lifecycle DS* (`WEUPV9q19eAqRbkZSBj6OY`) and, for onboarding, *Self-Serve ER/AR* (`HqmnjmxhZvyvZxmIaVMCrB`, supersedes FINAL ONBOARDING) — read only the pages listed in `references/SCREENS.md`, and treat only "Final Designs DS Compatible" sections and numbered FINAL ONBOARDING frames as shipped. Screen files change often; when a new one arrives, register it in `references/SCREENS.md` first and follow its *When the screens change* procedure. Before specifying a component, screenshot its shipped form and record it in the spec's *What changes* table; a departure from the shipped screen must cite a principle. Figma is the visual source; this repository is the spec and reference implementation. Read from Figma freely; do not write to it unless the user asks. Figma variables are currently palette-level (`Pink/color-primary-600`) — map them to the semantic tokens in `tokens.json`, and flag drift when Figma and tokens disagree.

## Working style

- Prefer prose and tables in specs; keep bullets for rules and checklists.
- Every new component gets: spec in `components/<name>.md` (follow `button.md` as the template: what changes from Figma, anatomy, variants, sizes, states, content, placement, accessibility, sound, do/don't, Figma reconciliation, ticked checklist), a live page `site/components/<name>.template.html` rendered from tokens with Phosphor icons inlined, and a status: Proposed → Reconciled (Figma matches) → Stable (package ships it).
- Do not claim a check passed unless you ran it. Say when you didn't.
- When a rule here conflicts with the app repo's own `CLAUDE.md`, this file governs design decisions and that file governs code conventions.
