# Roadmap

What is done and what is left, against the 49-component core set in `audit/BENCHMARK.md` (46 + Tooltip, ProgressButton, Popover reinstated 2026-09-10). Updated in the same commit as the work. Status meanings: **Proposed** (spec + live page exist) → **Reconciled** (Figma matches) → **Stable** (package ships it).

---

## Catching up with the current Figma (from 2026-11-13) — first

The visual law (`DECISIONS.md` 2026-11-13, `CLAUDE.md` § The visual law) makes the current Figma screens the source of how the app looks. Until the items below are done, the specs and tokens describe the September proposal, not the app.

| # | Work | State |
| --- | --- | --- |
| 1 | The law in `CLAUDE.md` / `AGENTS.md`; the two files registered in `references/SCREENS.md`; `principles/CRAFT.md` | **Done** 2026-11-13 |
| 2 | **Paper library file** — *Snabbit · Current library*: 15 current frames imported exactly, each checked against its Figma render (`references/current/README.md`; recipe in `references/current/IMPORT.md`); every project file is cloned from it | **Done** 2026-11-13 — still missing: an earnings month and day, a payout sheet, an onboarding form, OTP, a Saathi voice screen |
| 2a | **The Master board registered** — Figma *Expert App (Master)*, every current screen in 29 rows, indexed in `references/master/README.md` and named first in `CLAUDE.md` (`DECISIONS.md` 2026-12-11) | **Done** 2026-12-11 — still open: the gaps in that file's *Known gaps*; importing its most used frames into the Paper library |
| 3 | **Tokens re-derived from the Figma library** — its names, plus gradients, shadows, `Small/10`, Bold, the caps label; Paper re-exported the same day | To do |
| 4 | **Read the rest of the two files** — 12 pages of *Expert (Sahil)* and 2 of *Expert App (Rupam)* are only listed | To do |
| 5 | **Each spec marked against current** — *matches* or *differs*, with the frame it was checked against; a spec that differs is rewritten to the frame or kept as a labelled proposal | To do — 45 specs |
| 6 | *Kavach* applied to `shield-card.md` and `patterns/after-sos.md` | To do |
| 7 | Repository visibility — `main` is public and carries PRDs and unreleased screens | Awaiting the design lead |

---

## Done — 60 pages · 53 of 53 core components + 2 compositions + 12 patterns

| # | Page | Covers | Status |
| --- | --- | --- | --- |
| 1 | Button | Button (incl. hold-to-confirm) | Proposed |
| 2 | IconButton | IconButton, allowed-icon set | Proposed |
| 3 | Tag | Tag | Proposed |
| 4 | TextField | TextField (text, phone, OTP, amount, search) | Proposed |
| 5 | Checkbox · Radio · Switch | three selection controls | Proposed |
| 6 | Amount | Amount (₹, tabular, sizes) | Proposed |
| 7 | Timer | Timer (countdown, deadline) | Proposed |
| 8 | Banner · Toast · Snackbar | Banner (incl. **Offline banner**), Toast, **Snackbar with action** | Proposed |
| 9 | Chip | Chip (filter, input, removable — 2026-10-07) | Proposed |
| 10 | Avatar | Avatar | Proposed |
| 11 | Badge | Badge (dot, count, promo), AchievementBadge | Proposed |
| 12 | Card | Card | Proposed |
| 13 | ListItem | ListItem | Proposed |
| 14 | SelectionCard | SelectionCard | Proposed |
| 15 | BottomSheet | BottomSheet — info, **confirm (Dialog)**, select (**Menu/Select**), form, **permission** | Proposed |
| 16 | HeaderNav | HeaderNav, HeaderAction | Proposed |
| 17 | BottomTabBar | BottomTabBar | Proposed |
| 18 | ProgressBar | ProgressBar; compositions TierProgressCard, WeeklyGoalCard, TierRail | Proposed |
| 19 | Stepper | Stepper (rail, list) | Proposed |
| 20 | Coachmark | Coachmark (replaces Tooltip) | Proposed |
| 21 | SOSControl | SOSControl, active screen, SafetyStrip | Proposed |
| 22 | Accordion | Accordion (faq, breakdown) | Proposed |
| 23 | DatePicker | DatePicker (strip, month, DayCell); time = Select | Proposed |
| 24 | EmptyState | EmptyState (empty, error, offline, waiting; page, section) | Proposed |
| 25 | Skeleton · Spinner | Skeleton shapes + presets; Spinner (Button, inline); 3-second rule | Proposed |
| 26 | VoicePrompt | VoicePrompt (bar, inline); autoplay policy | Proposed |
| 27 | Tabs · Segmented | Segmented (2–3), Tabs (3–5) | Proposed |
| 28 | Nudge | Nudge (gain, loss, list) | Proposed |
| 29 | NumericKeypad | NumericKeypad (phone, otp, number, amount) | Proposed |
| 30 | PageIndicator | PageIndicator (2–5 pages; carousel rules) | Proposed |
| 31 | MediaCapture | MediaCapture (tile, preview; face / document / scene guides) | Proposed |
| 32 | MapMarker · MapSnippet | MapMarker (job, hub, me, hotspot); MapSnippet composition | Proposed |
| 33 | Stat · Rating · Divider | Stat (S/M/L, delta); Rating (faces: input, display); Divider (row, section, labelled) | Proposed |
| 34 | HowToClip | HowToClip (card, player; 10–20 s, loops once, captions) | Proposed |
| 35 | ShieldCard (Kavach) | Composition: ShieldRow (6 states), ShieldConsent, SafetyCheck; SafetyStrip `shield` kind | Proposed |
| 36 | JobAlert | Composition: the reference case as one screen — facts strip, earnings Card, Nudge loss, Timer L, Decline hold, Accept | Proposed |
| 47 | Tooltip | `label` (dark, long-press name) and `status` (tinted, a change at the thing it points at; tone computed from the Timer); arrow above / below; from shipped Tooltips `537:4918` + Colored Tooltip `1491:17618` | Proposed |
| 48 | ProgressButton | `countdown` (time used of a window, where no Timer is on screen) and `progress` (work done); band from the left, label still, count in numerals; from shipped Progress Buttons `1491:13660` (green → brand) | Proposed |
| 49 | Popover | `actions` (2–3 rows) and `detail`; non-modal, anchored to a map marker; whitelist of three sites; no three-dots menus | Proposed |
| 53 | PromoCard | `referral` · `contest` · `campaign`; `full` · `pair` · `carousel`; one surface, one Button tone; from *Expert (Sahil)* `8510:23259` — **build request** | Proposed |
| 51 | Pattern · Referral | `patterns/referral.md` — the Refer tab: PromoCard hero, stories, contest (podium, leaderboard, rank Nudge), peers, joining bonus, the friends Statement, the friend's screen, HowToClip `guide` | Proposed |
| 50 | Pattern · Notifications and stories | `patterns/notification-centre.md` — the bell's screen: story circles, filter chips, the Post composition (Chip `reaction`), the story viewer, five states | Proposed |
| — | FAB | Folded into IconButton: floating = `L` `circle` at `elevation.floating`; shutter and recentre only; no FAB component (`icon-button.md`) | Decided |
| 46 | Pattern · Offline | `patterns/offline.md` — works / queues / waits table, the one Banner, the queue with tap times, truly-nothing state, slow network, data cost | Proposed |
| 45 | Pattern · After SOS | `patterns/after-sos.md` — the minute, hour, day and week after; job stopped for safety, paid in full; the Home safety card; false alarms | Proposed |
| 44 | Pattern · Earnings | `patterns/earnings.md` — Today / Week / Month tab, day view from 14 shipped attendance cases, per-job cards, rate card | Proposed |
| 43 | Pattern · First run | `patterns/first-run.md` — the 12 first-run teachings, the Home tour, gating, reset, never-list | Proposed |
| 42 | Pattern · Asking for permission | `patterns/permissions.md` — the eight permissions, when each is asked, the why-sentence, the fallback, permanently denied | Proposed |
| 41 | Pattern · When something goes wrong | `patterns/error-recovery.md` — failure level → component, recovery ladder, copy rules, never-list | Proposed |
| 40 | Pattern · Onboarding and go-live | `patterns/onboarding.md` — from *Self-Serve ER/AR*: TC-less and TC variants, Bank/UPI, pre-shift Home; presenter video → HowToClip `guide`; Telugu decision | Proposed |
| 39 | Pattern · Payout | `patterns/payout.md` — statement, schedule states, get paid (UPI / PAN), early payout, history, the paid moment; from ✅ Monthly Earnings + Adjustments | Proposed |
| 38 | Pattern · Check in, work, check out | `patterns/check-in-out.md` — four stages from shipped Final Designs, departures cited, edges (late, overtime, extension, offline, no GPS) | Proposed |
| 37 | Pattern · New job arrives | `patterns/new-job-alert.md` — arrive, decide, accept / decline / time's up, edges; PRINCIPLES reference case corrected | Proposed |

Foundations done: tokens (`tokens/`), principles, extending, icons register, assets (two layers), motion (`foundations/motion.md`), type across four scripts (`foundations/type.md`), accessibility (`foundations/accessibility.md`), content (`foundations/content.md`). Research done: Figma audit (204 frames), benchmark.

---

## To do — components

None. The 49-component core set is specified; FAB was folded into IconButton.

Removed from the count (decided): Data table, Drawer, Breadcrumb. **Reinstated 2026-09-10** (`DECISIONS.md`): Tooltip, ProgressButton, Popover — each a separate component with its own spec and page, with coexistence rules against Coachmark and Button hold.

---

## To do — foundations (1 of 8 left) — visual first

Order decided 2026-09-08: the visual foundations first, sound parked.

| # | Foundation | Why it blocks | Status |
| --- | --- | --- | --- |
| 1 | **Motion tokens** | `motion.*` (10 durations, 4 easings) and `timeout.*` (14) added to tokens.json; `foundations/motion.md`; specs reconciled | **done** |
| 2 | **Indic type rules** | `foundations/type.md`: fallback faces, ×1.15 table, expansion budgets, consolidated length table, wrapping, font scale 1.3, test strings; `typography.indic` extended | **done** |
| 3 | **Accessibility standard** | `foundations/accessibility.md`: every token pair measured, targets, focus, screen reader, greyscale, sunlight, the seven-step test pass | **done** — two decisions open |
| 4 | Content guide | `foundations/content.md`: register, grammar, actions, states, formats, spoken copy, the four-language process, vocabulary, banned list (lint W1), copy review checklist | **done** — Kavach / Shield decision open |
| — | Sound & haptics register | Every spec names sounds and haptics that exist nowhere as a list (`sound.sos`, `sound.newJob`, `sound.safetyCheck`, `sound.shutter`, `sound.voiceStart`; `haptic.*`) | **parked** — not visual; the proposals stay in the specs until this is picked up |

---

## To do — patterns (12 of 12 done)

~~New-job alert~~ (done) · ~~Check-in / check-out~~ (done) · ~~Payout~~ (done) · ~~Onboarding & go-live~~ (done) · ~~Error recovery~~ (done) · ~~Permission asking~~ (done) · ~~First run~~ (done) · ~~Earnings breakdown~~ (done) · ~~After SOS~~ (done) · ~~Offline~~ (done) · ~~Notifications and stories~~ (done 2026-09-24) · ~~Referral~~ (done 2026-09-24). All twelve patterns written; each is Proposed until reviewed with experts.

---

## Governance (4 of 4 written)

~~Token/spec lint~~ (`site/lint.py`, run by `build_all.sh`; now also checks status lines) · ~~Status lifecycle~~ · ~~Design-review step~~ · ~~Changelog~~ — all in `GOVERNANCE.md` and `CHANGELOG.md`. What remains is to **use** them: the first ten components in the reconciliation order (Button → HeaderNav → BottomTabBar → Card → ListItem → Amount → Timer → Tag → BottomSheet → SelectionCard) move to Reconciled as Figma is updated; token release 0.20.0 ships the accessibility fixes; CI runs the lint.

---

## Projects

| Project | State | Landed in core |
| --- | --- | --- |
| `beauty-shift-lifecycle` — Shift Lifecycle, Beauty | Tiered · core gaps closed · pattern not yet drafted | MapMarker `area` · Stepper `tracker` · ListItem `quantity` · Amount `charge` · 4 icons (`tote` `package` `truck` `polygon`) · 4 pictograms (`bag` `pouch` `box` `rest-day`) · `briefs/beauty-shift-lifecycle-spot-check.md` |

The Househelp **shift lifecycle** — attendance → login → job(s) → lunch → logout — has no pattern file, though it ships and is drawn in *Shift – Job Lifecycle DS* (`138:38552`). All ten existing patterns are job-, money- or safety-level. Whether to write the shared backbone first and add Beauty as variants, or write the Beauty pattern and backfill, is open (`projects/beauty-shift-lifecycle/SCOPE.md` Q1).

---

## Open items

- `illustration.purple` hex — waiting on a value from the Snabbit Assets file.
- `1Login` question superseded: onboarding evidence now comes from *Self-Serve ER/AR* (`HqmnjmxhZvyvZxmIaVMCrB`); the master file's FINAL ONBOARDING is an older iteration.
- Shield: two product decisions to confirm — auto-start at check-in (vs shipped per-job *Activate*), and the Kavach-blue shield as the one domain-coloured pictogram (`shield-card.md`).
- **Telugu**: the latest onboarding file offers five languages (adds Telugu). If it launches, P9 / `type.md` / `typography.indic` update from four scripts to five in one commit (`patterns/onboarding.md` follow-ups).
- ~~HowToClip `guide` form~~ — landed 2026-09-24 (`how-to-clip.md` § `guide`).
- Content: **Kavach** as the name she sees and hears, *Shield* as the component name (`foundations/content.md` § 8) — needs a yes.
- Accessibility decisions: (1) primary Button label is 4.0:1 at 16 sp SemiBold — recommend ButtonLg 18 / 24 for L Buttons; (2) token release 0.20 with the `text*Strong` steps, `iconSuccess` → green.600, `iconWarning` → yellow.600 and the accumulated proposals (`foundations/accessibility.md` § Open).
- Figma reconciliation: every spec lists its changes; none applied yet. Until Figma matches, designers still draw from old frames.
- Field validation: checklist rows 15–16 (copy heard aloud in four languages; device review with experts) are open on every component.
