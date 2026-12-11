# Craft — what review rejects, and what passes

`PRINCIPLES.md` says what a screen must do for the expert. This file says what the design lead has sent back, and what replaced it, between September and November 2026. Each rule was learned at least once the hard way; the date is when. Read it before showing a screen. It is short on purpose: add a rule only when a review produces one.

Where this file and a spec disagree, this file wins — it is newer and it is what the work is judged against (`CLAUDE.md` § The visual law).

---

## 1. Start from the app

1. **Every first drawing is an import of a current frame.** Bring the nearest current Figma frame into Paper exactly — its sizes, colours, type, assets — check it against the Figma screenshot, then make only the project's change. Screens drawn from the specs in a new layout were rejected whole, twice (2026-10-13, 2026-11-04).
2. **Duplicate before you write.** If the Paper file already holds an imported screen close to the one you need, duplicate it and change the words. New markup is for a region no imported screen has, and is kept to that region (2026-10-12).
3. **Reuse a layout she already reads.** A total with its parts is the Earnings group: a header with the total and a caret, a nested panel of 48 dp rows. A new device — month tiles, a tint on one row, a *+10 more* fold, row arrows — is a new thing for her to learn and was removed each time (2026-11-03).
4. **When tech bandwidth is low, change order and words, not layout.** "Stick with the old UI" means the live library components, reordered and relabelled. A new layout competes for a sprint (2026-11-04).
5. **Change only what was named.** Feedback about one element changes that element. Do not repaint the screen around it, and do not move a state (a glow, a tint) to screens where it does not belong (2026-11-12).
6. **The lead's own objects keep their form.** A card or visual the lead designed is not resized or restyled to fit an idea; move, tilt, stack or swap its content, and propose before building. Only an explicit "you may change these" lifts this (2026-10-14).

## 2. Hierarchy

7. **One hero per sheet.** One large figure — the thing she decides on. Everything else at body size and one weight. One accent at most. The old state as one quiet line. One button. Tags on every row, tinted columns, fact tiles and a second heading read as "no hierarchy" (2026-10-12).
8. **Three type levels on a screen, never two headings competing.** Take each role from the source frame, not from memory (2026-09-30).
9. **Calm by default, ambitious where asked.** Money, in-job and settings screens are sparse and quiet. Voice, celebration and onboarding moments are where the lead asks for more — atmosphere, depth, motion — and a plain grey layout there was rejected as much as clutter is elsewhere (2026-10-14). If unsure which kind a screen is, ask before drawing.

## 3. Words

10. **Words are the last medium.** One instruction line per task screen; a sequence is a sequence of screens. Run the delete-a-line check in P1 before showing (2026-09-28).
11. **A relation between two things is shown by order and marks, not a sentence.** A ✓ on the paid row and a ✕ on the unpaid one, paid row on top, beat *Paid instead of Min G* (2026-10-30).
12. **Keep the words that are on the screen.** A label from a current frame stays as it is, in its own case — *Remaining Payout*, *Total Earnings*, *Cash Collected*. Renamed labels were reverted on ten screens (2026-10-23).
13. **New strings are plain and simple, not casual.** Words she already uses — EMI, refund, bonus, payout, present. Short full phrases with the number first. Accepted: *Payout sent* · *Processing at bank* · *Credited to bank* · *Expected by 3 August* · *Payout failed* · *Attempt 2 of 3* · *Incorrect bank details* · *Understood*. Rejected: internal names (*Winback bonus*, *reactivated*, *₹1,000/day*), invented nouns (*Extra kept*), and chat register (*We sent it*, *On its way*, *Got it*, *3 tries*, contractions, *we*) (2026-10-21, 2026-10-26).
14. **No middle dot in her copy.** Join two facts with a comma, a full stop or a new line (2026-10-23).
15. **Never draw a button to teach her which button to press.** A ringed button with a finger reads as *tap here*, and she taps the picture. Show a person doing it, let the voice carry the instruction, and keep the only tappable buttons ours. A guidance step is a journey that plays, not a choice with *Allow* and *Not now* (2026-11-05).

## 4. Showing work

16. **Flows, not loose screens.** A journey goes on a flow board: a lane per case, screens in tap order, a label on every arrow. Overlapping, unlabelled screens were sent back (2026-10-26).
17. **Alternatives side by side, on their own page.** When the lead is exploring, show V1…V5 in a row with one line each, on a new page. Never overwrite a flow that has been reviewed, and never offer to replace it; sync only when asked (2026-10-06, 2026-11-05).
18. **The data must hold from screen to screen.** A screen that repeats her words quotes them exactly; a list obeys its own filters; end time is start plus hours; pay follows hours; counts match what is shown; no two rows say the same thing. Check this by walking the flow, not by matching names (2026-11-04).
19. **A walkthrough is the app.** She can type, pick, close three ways and go back; state carries over; no tap hints, no hotspots (2026-10-01).
20. **Look before you guess a pattern.** When a pattern is new to the app, search Mobbin for three shipped versions before drawing the first one (2026-11-05).

## 5. Before you show anything

Run the `screen-check` skill: `tools/screen_lint/screen_lint.py` checks the rows a machine can check (font, middle dots, labels, frame, button colour, sentence count), and a fresh reviewer who did not draw the screens checks the rest against this list.

- [ ] Each screen sits beside its source frame, and every difference is one the project asked for.
- [ ] Every text node is in Outfit; nothing renders in the system face except the status-bar clock.
- [ ] One hero, at most three type levels, one accent, one primary action.
- [ ] Each line of text survived the delete-a-line check.
- [ ] Labels that exist in the app are unchanged; new strings pass rule 13; no middle dots.
- [ ] The data holds across the flow.
- [ ] Screens are laid out as a flow, with alternatives on their own page.

## 6. In Figma

21. **Auto layout always.** Screens, sheets, cards and rows are auto layout; only backgrounds, scrims and the mascot are absolute. Hand-placed frames and groups were sent back (2026-10-28).
22. **The library's own variables and styles, by their own names.** Bind to `Gray/color-gray-400`, `Pink/color-primary-600 P`, `Body-M/16-Semibold`, `radius-12`. A parallel set of semantic names in the working file confused the lead and was deleted (2026-10-08).
23. **The lead edits live.** Re-read a page before every write; never overwrite spacing the lead has tuned — copy it to the other frames instead (2026-10-18, 2026-11-04).
