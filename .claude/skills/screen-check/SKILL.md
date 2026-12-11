---
name: screen-check
description: Check screens before the design lead sees them. Runs the screen lint on a Paper page (fonts, middle dots, banned labels, frame size, black CTAs, too many sentences or primaries) and then a fresh reviewer who sees only the screens, their source frames and the craft rules. Use before showing any drawn or edited screen, after every round of changes, and when the user says "check the screens", "run the check", "lint the page" or "review before I see it".
---

# Screen check — lint, then a fresh pair of eyes

The design lead should never be the first to find a system font, a middle dot or a third paragraph. This check runs
**before every showing** of a screen drawn or changed in Paper. It has two halves, and neither replaces the other:

- **The lint** finds what a machine can find. It is exact and takes seconds.
- **The reviewer** is a new agent that did not draw the screens and has not heard your reasons. It judges what the
  lint cannot: does it start from the app, is there one hero, does each line earn its place, does the data hold.

You drew the screens, so you are the worst judge of them. Do not skip the reviewer because the lint is clean, and do
not skip the lint because the reviewer will look.

## 1. Lint

```bash
python3 tools/screen_lint/screen_lint.py page "<Paper page name>"
```

Paper must be open. If two files have a page of that name, pass `--file <fileId>`. For a few artboards only:
`boards <fileId> <artboardId> …`. For JSX already on disk (a walkthrough's `paper/` folder): `files <dir>`.

Artboards wider than a phone (flow boards, notes) are skipped and listed as skipped; their labels are not her copy.

- **ERROR**: fix it in Paper, then run the lint again. Do not show a screen with an error.
- **WARN**: look at each one. Fix it, or be able to say in one line why it stands (*two pink buttons: one is on the
  screen behind the sheet*).
- **NOTE**: carry it into the review and into what you tell the lead. A raw value that is not a token is fine when it
  is copied from the source frame; then it belongs in the project's `SCOPE.md` → *Asks of core*.

The lint was calibrated on exact imports of current frames. If it fires on something an exact import has, the lint
is wrong: fix `tools/screen_lint/screen_lint.py` and say so, do not restyle the screen.

## 2. Reviewer

Start **one new agent** (`Agent`, general-purpose, not a fork: a fork carries your reasoning). Give it the brief in
`reviewer-brief.md` in this folder with the four blanks filled:

1. **The screens**: the Paper file id and the artboard ids and names, in flow order.
2. **The source frames**: for each screen, the frame it starts from, as the project's `BUILD.md` *From* map has it
   (Master board node from `references/master/README.md`, or a working-file node). If a screen has no source frame,
   say so plainly; the reviewer will treat that as its first finding.
3. **The ask**: what the project changes, in three lines or fewer, in the lead's words where you have them. Facts
   only. No explanation of your choices, no "I did X because Y".
4. **The lint output**, pasted whole.

More than eight screens: one reviewer per lane of the flow, started together in one message.

Do not tell the reviewer what you think is good or weak. Do not answer its findings in the brief in advance.

## 3. Act on what comes back

A finding is a claim, not a verdict. For each one:

- Look at the screen yourself. If the finding is right, fix it. If it is wrong, say why in one line and keep it in
  the report.
- A finding that needs the lead (a source frame that seems out of date, a rule that two screens cannot both obey)
  is not fixed by you. It goes to the lead as a question.
- After fixing, run the lint again. Start the reviewer again only if you changed layout or words on more than a
  couple of screens.

## 4. Show, with the check

When you show the screens, say in three lines or fewer: what the check found and you fixed, what stands and why,
and what you could not check. Never write "checked" or "passes" for a half that did not run. If Paper was closed
and the lint could not run, say that.

## What this does not cover

- **Figma builds.** The lint reads Paper's code. For screens built in Figma, run the reviewer half with Figma
  screenshots and say the lint did not run.
- **The principles' audio, motion and device checks** (P4, P8). Those need the walkthrough or a phone.
- **Experts.** A screen that passes this check has only passed us.
