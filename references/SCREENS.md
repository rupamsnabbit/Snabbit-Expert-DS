# Screen files — what ships, and how to read them

The Figma files that hold the **real screens** of the Expert app. **From 2026-11-13 the current working files below decide how a screen looks** — `tokens/` and the specs follow them, not the other way round; `principles/` still decide behaviour. The older files under *Files* remain the evidence the specs cite. Where a spec departs from a current screen, the departure is a proposal and is not drawn unless the design lead asks.

## The Master — look here first (from 2026-12-11)

**Expert App (Master)** `crIpLr3EAN0l6U9s7HerTj` → page *All flows* `24:2`. Every current screen of the app on one board: 29 rows from *App tabs* and *Signup* to *Seva and Snabbit store*, 201 screens, in order, with arrows. The design lead built it for the founder and calls it the reference for the whole app (`DECISIONS.md` 2026-12-11).

- **It says which screens exist and which version of each is current.** Find the screen there before opening any other file. **`references/master/README.md` lists every row and screen with its node id**, and its known gaps.
- The two working files below are where new work is drawn. If one has a newer version of a screen than the Master, say so in one line and ask the design lead; never pick silently.
- Read state: **read 2026-12-11** (all rows, from the layer tree and one picture per row). Pages *Intro* `0:1` and *Go live* `167:19792` listed; page *Sources (Not to refer)* `69:58375` is not to be read.

## Current working files — the visual law (from 2026-11-13)

These two files are where the team designs now. **They decide how a screen looks** (`CLAUDE.md` § The visual law,
`DECISIONS.md` 2026-11-13) and they outrank every file in the table under *Files* below, and every spec, on look.
Before drawing anything, screenshot the nearest frame here. Frames are **393 × 852** with a 20 margin on full screens.

**Fifteen frames from these files are imported exactly into the Paper file *Snabbit · Current library*** — the list, with each frame's node and what was flattened, is `references/current/README.md`; start there before opening Figma.

Read state is honest: *read* means a section render was looked at on the date given; *listed* means only the page name
is known. Read a page before relying on it, and move it to *read* here in the same change.

### Expert (Sahil) — `KiQaNqLFaH1orma4Uf7hzU`

| Page | Node | State |
| --- | --- | --- |
| Red Card - Enhancements | `12387:71517` | **read 2026-11-13** — sections *Red Card - Landing Page* `12608:91314` (page A `12608:94006` and the five *why* sheets) and *When Expert gets the red card* `12608:98888` (new job, the red card moment, the after-sheets). Listed only: *How it works?* `12474:77068` · *Recent Red Card + Not Accepted/Rejected Summary* `12608:97607` · *Job Rejected* `12921:39364` · *Job Not Accepted* `12921:42585` |
| House Rules - Job Acceptance | `12742:24269` | **read 2026-11-13** — *Before 12 AM* `12781:36518` (Job In Progress with the house-rules tiles) and the tile set `12757:35709` |
| Rewards, referral, notifications | section `8510:23259` | read 2026-09-24 → `references/expert-sahil-rewards-2026-09-24/` |
| Ready for Dev | `506:12138` | listed |
| Overtime - Enhancements | `0:1` | listed |
| Refferal | `4523:18248` | listed |
| Notification Centre | `45:1452` | listed |
| Shakti Bonus | `7998:27001` | listed |
| Red Card Revamp - V0 | `7349:84212` | listed — older than *Red Card - Enhancements* |
| Multi Day / Shift Attendence | `9444:22134` | **read 2026-11-16** — all six sections: *Entry Point* `9992:144098` · *Mark Attendance — Happy Flow* `9992:139941` (H1–H10 + Home card) · *Change Attendance — Flows* `9992:140605` (S1–S3, red-card sheet + swipe) · *Smart Shift — Happy Flow* `10076:1097` · *Smart Shift — Change* `10076:2102` · *Home Screen States* `10113:13176` → `projects/two-day-attendance-v2/reads/figma-sahil-multi-day-v1/` (v1 of attendance; v2 in that project) |
| Smart Shift | `8785:61901` | listed |
| Info Graphics | `10199:122` | listed |
| Beauty | `6847:54776` | listed |
| Ganesh Chaturthi · Diwali · Play Store / App Store Assets | `21:1450` · `5969:6137` · `10877:2` · `9732:27468` | listed — campaign and store art, not app screens |

### Expert App (Rupam) — `cIAH24e13VZJu31OmiMWrj`

| Page | Node | State |
| --- | --- | --- |
| Offline and Location | `1540:47353` | **read 2026-11-13** — *Flow A - Switched off* `1559:30905` (data off `1559:32915`, location off `1559:33373`, permission off `1559:33609`, the red card moment `1560:3108`, Home `1587:7930`, *Past Week* `1603:11208` — a red-cards week page, not earnings; *RC4* `1560:2385` is the Early Logout red card moment over Home, not a red cards list) and *Flow C - Check In exits* `1550:423` (Check In `1595:8297` / `1559:31874`, the deny sheet, *Early Logout* sheet `1559:32070`, the map check-in) |
| Saathi final | `1603:14052` | listed |
| New phone number | `1814:45168` | listed |
| PAN & Aadhar linking | `1764:26670` | built 2026-10-28 (`projects/aadhaar-pan-linking`) — not re-read |
| Payment revamp | `1082:28082` | built Oct 2026 (`projects/payouts-revamp`) — not re-read |
| Payouts ledger - linear flows (dev) | `870:265` | built 2026-10-18 (`projects/emi-recovery`) — not re-read |
| Hood & shift · Voice final | `26:291` | built Oct–Nov 2026 (`projects/hood-shift-change`) — not re-read |
| Earnings v2 — critique build · Structure v3 — simplified | `0:1` · `5:2` | listed — early builds |
| Archives | `365:7635` | listed — not current |

### What these files show that the specs do not

Recorded on the first read, 2026-11-13. Each row is a difference the specs lose (`CLAUDE.md` § The visual law has the ruling).

- Full-screen states sit on a **gradient hero**: green for *Job In Progress*, pink for Home; cards carry a soft shadow.
- Header actions are **filled glyphs in white discs with a pill label under them** (*Help*, *SOS*, *Saathi*, the coin and red-card counts); the title is centred with a leading filled icon (*Job In Progress*, *Check In*, *New Job*).
- Actions are **Title Case** (*Complete Job*, *Turn On Data*, *Allow Location*, *Check In*, *Deny Job*); small labels are **caps** (*TIME LEFT*, *MOBILE DATA OFF*, *IF DATA IS OFF THEN*, *CHECK IN BY 7:45 PM*).
- The **timer** is a ring-pill with a caps label over large coloured digits — green in a job, amber on a warning sheet.
- A **warning sheet** is: illustration on a pink stage → caps tag → one bold line → ring-pill timer → a dashed red consequence band (*3 Red Cards + Auto Logout*) → one pink button.
- A **red card** is a 3D asset with its −50; the moment it lands is a red glow over the screen behind, on purpose. *Why* sheets explain it with a two-time comparison or a small timeline, then a green *Next time* line and one button.
- *Deny Job* is a white button with a red label directly under the primary; *Accept Job* is green; *Swipe to logout* is a red slide control.
- Words on screen: *Snabbit Kavach* · *Login* / *Logout* · *Your Hotspot* · *Red Cards* · *Auto Logout* · *Present*.

## Files — older evidence

| File | Key | Read these pages only | Skip |
| --- | --- | --- | --- |
| **The live app** (Android screenshots, added 2026-09-22) | — | `references/shipped-app-2026-09-22/` — Tier, Base Pay sheet, Coins, three Trackers, Earnings statement, Rate card, each mapped region by region to the component it *is* · `references/shipped-app-2026-10-01-shift-option-card/` — the shift option card, single and split day (design lead, 2026-10-01) → `selection-card.md` § `rich` · shift option | — · **Outranks every Figma file as evidence**: it is what tech has built. Read it first |
| **Expert App 2.0** (master) | `Q0YzzdKk21ayyKHjvCGPzM` | `FINAL ONBOARDING` (14537:42610) · `📝 Onboarding (ER - training)` (0:1) · `📍 Training` (110:3666) · `🏁 Go live` (1067:4218) · `🍔 Lunch Selection` (28714:63473) · `WIP - Payout I` (3406:12122) | Everything else (Archive, V2, UAT, Page 30/33, Design System page — the DS lives in `QjXqQZVAqLoRmH1j7foH1I`) |
| **Shift – Job Lifecycle DS** | `WEUPV9q19eAqRbkZSBj6OY` | `Job Lifecycle` (0:1) · `Shift Lifecycle` (28:18373) | UAT, BRANDING |
| **Beauty Expert Master** (added 2026-09-16) | `MBl1qmM0jgAJn49V8oBxLO` | **Beauty linear job flow** `686:12720` — 27 frames, the stakeholder's own Beauty job cycle, read 2026-09-23 → `projects/beauty-job-cycle/reads/figma-linear-flow/` (**the build target for the Beauty job cycle from 2026-09-23**; the top earnings card on it belongs to Payout) · `Job lifecycle` (34:41693): section **Final Designs DS Compatible** `152:78592` — 62 screens · `Shift lifecycle` (1:9251) · `Onboarding` (0:1): section **Go Live Flow** `97:55482` — 19 frames, read 2026-09-22 → `references/beauty-expert-master-go-live/` | The second, **empty** `Final Designs DS Compatible` section `152:93447` (0 children) · **Supersedes `WEUPV9q19eAqRbkZSBj6OY` as the job-lifecycle build target.** Its job lifecycle is currently **Cook** content, not Beauty — see the note below |
| **Expert App 2.0 → PLEASE REFER – DESIGN UPDATE → EARNINGS** (added 2026-10-23) | `Q0YzzdKk21ayyKHjvCGPzM` | page `PLEASE REFER- DESIGN UPDATE - 27/04` (`6123:21478`), section **EARNINGS** `6705:133339` — **live** (confirmed by the payouts stakeholder 2026-10-22): month statement in 7 states, payout schedule row states, Vishwaas bonus bar, Payout Issue menu, tax sheets, Shakti; read 2026-10-23 → `projects/payouts-revamp/reads/figma-live-earnings/` | **Outranks every other earnings section as evidence.** Early payout screens are not in this file — see `projects/payouts-revamp/reads/early-payout-live/` |
| **Expert Tier – Snabbit Coins → Early payout** (added 2026-10-23) | `e3zridA0BkXzq6yLZtVWvm` | page `👀 Review - Tiers all screens` (`2776:27377`), section **Benefits** `2870:72377`, row *Early payout* — five frames, **live** per the design lead: home `2870:72381` · amount empty `2870:73298` · amount ₹5,000 `2870:73235` · sent `2870:73361` · after, *Recent withdrawals* `2870:73161`; read 2026-10-23 → `projects/payouts-revamp/reads/early-payout-live/` | The rest of the file (Tiers, coins, other benefits) — not read for payouts. The page metadata is ~9 M characters: read one frame at a time |
| **Expert App 2.0 → the selfie** (added 2026-11-17) | `Q0YzzdKk21ayyKHjvCGPzM` | **Live** per the design lead (camera selfies not redesigned since). Shift login: page `⏳ WIP - Shift Lifecycle` (`754:5316`) → section **Final Review II** `25471:106421`, rows LOGIN and FIRST LOGIN: guide sheet `25471:83780` (✓ + six ✗, *OK*) · camera `25471:83550` · checking `83588`–`83737` · *Login successful* `83758` · fail sheet `83833` / `83876` (her ✗ + correct ✓, *Retake Selfie*). Go-live ID photo: `FINAL ONBOARDING` → *Go live WIP* `14575:66919` →. Training: `🏋️‍♀️TC Less training` `29585:62912`, `62970`, `30510:78869`. Read 2026-11-17 → `projects/selfie-guided-retakes/reads/expert-app-2-selfie-2026-11-17/` | *Final Review* `25013:180084` and *Page 30* `25931:24821` are copies of the same login frames. The DS file's *Camera Preview* `1594:6484` is the camera card alone |
| **Expert App 2.0 → TC Less training** (added 2026-11-24) | `Q0YzzdKk21ayyKHjvCGPzM` | page `🏋️‍♀️TC Less training` (`29584:61907`), section **TRAINING - PRE GOLIVE (v2)** `32725:192015` — **current** per the design lead: 19 labelled rows, about 110 frames — first time, knowledge check, final assessment, watching video, the two abandon cases, assessment templates, module completion, assessment failed, right / wrong answer, FAB, locked videos, mascot, read-aloud order, intro colours; read 2026-11-24 → `projects/tc-less-revamp/reads/expert-app-2-tc-less-v2-2026-11-24/` | Section **KNOWLEDGE CHECK** `33618:81404` — the question format per the design lead; four frames read 2026-11-24 → `projects/tc-less-revamp/reads/expert-app-2-knowledge-check-2026-11-24/`. The same page's *POST TRAINING - APP*, *NEW QUESTIONS*, *Open…*, *Updated C…* sections and the nested *Assessment* — listed, **not read**. *Archive (Dont refer)* — skip. Supersedes `📍 Training` (`110:3666`) as training evidence |
| **Expert App 2.0 → EARNINGS** (added 2026-10-22, older copy) | `Q0YzzdKk21ayyKHjvCGPzM` | section **EARNINGS** `6582:24617` — ✅ *Monthly Earnings* `6582:38245` (7 states) · *Daily Earnings* `6582:25063` (✅ month-of-days `6582:25648` + 14 attendance cases) · *Shift in Progress* `6582:31463` · *Gold Coins / Red Cards* `6582:25714` · *Karma bonus* `6638:68811` · *Bonuses* `6638:69953` · *Govt taxes* (loose frames `6583:64229…64453`) · *Tips* `6668:104124` · ✅ *Adjustments Case* `6668:104403`; read 2026-10-22 → `projects/payouts-revamp/reads/figma-master-earnings/` | **Supersedes `WIP - Payout I` (`3406:12122`) as earnings evidence** — the same ✅ statements plus the cases that page lacked. Only ✅ sub-sections are shipped; the rest is the latest proposal |
| **Beauty Expert Master → payouts** (added 2026-10-22) | `MBl1qmM0jgAJn49V8oBxLO` | section **Beauty payouts** `1375:86881` (month, weeks, day by tier and shift, rate card) · section **Househelp Payouts** `994:81098` (same layout, Househelp); read 2026-10-22 → `projects/payouts-revamp/reads/figma-beauty-payouts/` · `…/figma-househelp-payouts/` | No ✅ marks — proposed, not shipped. Newer than the master file's EARNINGS: split shifts, weekly tier tint, Tips, Shakti; no Gold coins |
| **Self-Serve ER/AR** (onboarding, latest — added 2026-09-08) | `HqmnjmxhZvyvZxmIaVMCrB` | `Final` (0:1): sections *TC Less house help* · *TC house help* · *TC Less house cook* · *Bank/UPI* · *Post Onboarding* | — · **Supersedes** `FINAL ONBOARDING` in the master file for onboarding evidence; the master file's onboarding pages are now older iterations |
| **Expert (Sahil)** (added 2026-09-24) | `KiQaNqLFaH1orma4Uf7hzU` | section `8510:23259` — rewards, referral and notifications: a bonus hero, the Shakti tiers row, a peer-earnings strip, referral banners and cards, contest cards, day-detail cards, the Notification Centre and a story viewer (~70 frames), read 2026-09-24 → `references/expert-sahil-rewards-2026-09-24/` | everything else until registered · **Proposed, not shipped** — nothing in this file is evidence of what ships; it is a design ask, read for structure and translated (PromoCard, Chip `reaction`, BottomSheet day detail, HeroCard `facts`, HowToClip `player · story`, `patterns/notification-centre.md`) |

## Beauty Expert Master — first read, 2026-09-16

The file name says Beauty. **The `Job lifecycle` page does not contain a single Beauty string.** Its 62 screens are
the **Cook** job lifecycle: *Customer preferences · Spice level · Oil level · View Recipes · Your cooking space ·
Add photos of dishes you cooked*, and the home cards read *COOOOKS* and *Dosa*. So this file is the **master shell**
— the category-agnostic job lifecycle with Cook filled in — and Beauty content has not been drawn into it yet.

That makes it the right structure to inherit and the wrong content to copy. Read it for anatomy, order and states;
take none of its category strings.

**It is built on this repository's token values.** Sampled fills include `#F70F79` (`--color-brand`), `#FBC9DF`
(`--color-brand-200`, the disabled primary), `#111827` (`--color-text-primary`), and emerald/red tint pairs for the
in-progress gradient. Palette drift is not the problem here; **semantic drift is** — see the colour row below.

| What the file does | What the system currently says | Status |
| --- | --- | --- |
| **Accept Job** is a **green** button; every other primary (*Check In*, *Complete Job*, *Okay*) is brand pink | `button.md`: primary is brand | **open** — is green-for-accept a deliberate semantic, or drift? |
| Timer digits are green throughout, red when low (`03:23`) | `timer.md` escalation | consistent |
| **Deny** is a white button with red label, directly under Accept | P3: decline is adjacent to accept | consistent |
| Job In Progress uses a **ring-pill** timer over a green gradient header | `timer.md` `L` ring-pill | consistent |
| **No map canvas anywhere in the job lifecycle.** Check-in gives Map / Call / Chat / Street view as four action tiles | — | the job cycle is **not** map-first; only Home is |
| *What tasks did you do?* is a bottom sheet whose **body is an empty magenta dashed placeholder** | — | the slot is reserved and undesigned |
| Block cap is **5** (*5/5 People blocked*, *Unblock someone to block Radhika S*) | — | the number is 5, not 3 |

**Copy that cannot ship as-is** (same list as the Househelp read, confirmed present here): emoji as icons —
*📞 Call SOS Team*, *😊 I am safe, end SOS*, *😰 I am in danger*, *Summer Bonus ☀️*; and *No storage available.*

## Telling shipped from proposed

- In the Lifecycle file, each page has a section named **"Final Designs DS Compatible"** — that is the shipped/latest state. "FOR ANY SCREEN REFERENCE", "Section 2" and dated sections (*Not moving towards the job_May 20*) are working copies and older iterations.
- In the master file, `FINAL ONBOARDING` holds a numbered flow `1Login … 20Finished` — treat the numbered frames as the latest; unnumbered `Frame` copies and *WIP* sections are iterations.
- Frames are **393 × 852** (iPhone 15 canvas). The system's grid is 360 × 800; measure spacing, not absolute widths.
- Older screens are recognisable by a solid pink header with a hamburger, Help/SOS text pills and a dark navy palette; these are superseded.

## What the screens showed on first read (2026-09-08)

Confirmed by the screens:

- Four-tab bar Home · Earnings · Refer · Profile with the pink pill indicator and the ₹4000 promo on Refer — matches `bottom-tab-bar.md`.
- Timer digits sit **above** the primary Button with a small caps label (*ACCEPT IN · 1:23*) — matches `timer.md`; the ring-pill form (*TIME LEFT 48:23*) is used for the in-job countdown — matches Timer `L`.
- Earnings breakdown accordion with a tinted *Check in by 7:45 PM* row — matches `accordion.md` (`conditional` row).
- Per-item **speaker** (*Listen*) on the customer address; a **voice bar** (play ▸, progress, speaker) at the top of every onboarding screen — this is the Voice prompt, not yet specified; it is the next P0.
- Loading = Button with spinner and lightened fill — matches `button.md` loading state.
- Stepper list on *Training confirmed* (Steps 1–5, *Completed* / *Step n*) — matches `stepper.md` `list`, **except** the copy says *Complete them in any order*, while the spec assumes strict order. Resolved: Stepper now has an `unordered` mode.
- Nudge strip on Home: *Login by 6:40 AM → 3 coins* — matches the Nudge shape in the DS file; to be specified with the job-alert pattern.
- Action trio Map / Call / Share as stacked icon + label tiles — same shape as `HeaderAction`; consider naming it once (`ActionTile`) and using it in both places.

Conflicts found on first read — **decided 2026-09-08** (see `DECISIONS.md`): bell restored at left, SOS rightmost as a deliberate P7 change, Help (call) and Saathi (chat) are two actions, HeaderNav `state` variant added, Stepper `unordered` mode added. The `1Login` screen is still to be confirmed as shipped or older.

| Where | Shipped screen | Current spec | Options |
| --- | --- | --- | --- |
| Home header | Bell with badge **left**; right cluster **SOS · Saathi · coins (30)**; no red cards; no greeting; no wordmark | Wordmark left; cluster **coins · red cards · Saathi · SOS** (SOS rightmost) | Keep P7 rule (SOS rightmost everywhere) as a deliberate change, or follow shipped order; restore the bell |
| In-job header | **Help** (headset) + **SOS**, top right; SOS rightmost | SOS only; Help removed as a duplicate of Saathi | Help and Saathi may be two things (call trainer vs chat). Define both, or merge |
| In-job title | **Centred** with a leading icon (*✓ Check In*, *🧴 New Job*, *⏱ Job In Progress*), no back | Left-aligned beside back | Allow a centred `state` variant for full-screen job states only |
| Onboarding `1Login` | Navy palette, non-Outfit type, native keypad | Tokens: pink brand, Outfit | Likely an older or OS-level screen — confirm before treating as shipped |
| Stepper | *Complete them in any order* | Strict order | Add `ordered: false` (no locked state, every row tappable) |

## When the screens change

They will — every quarter, sometimes every sprint. The system is built so that this is normal rather than a crisis:

1. **Screens are evidence, not source.** A spec cites the shipped screen in its *What changes* table and departs from it with a principle. When a new screen file arrives, the citation is updated (file key, frame id, date); the *rule* in the spec changes only if the new screen shows something the principle did not anticipate. Most screen changes are re-arrangements of the same parts and change nothing in the system.
2. **Register the file here first.** Add the row above (key, pages/sections, what it supersedes), note the date, then re-read only the specs and patterns whose evidence it replaces. Old files stay listed as *superseded* so a citation in an older spec still resolves.
3. **Three outcomes per component**, recorded in `DECISIONS.md` when it is a decision: *confirmed* (the new screen matches the spec — move the component towards **Reconciled**), *spec updated* (the screen taught the system something — change the rule and say why), *screen flagged* (the screen departs from a principle — the spec stays and the departure goes to the Figma reconciliation list for the designer).
4. **Patterns absorb flow changes; components absorb look changes.** A new onboarding order edits `patterns/onboarding.md`; a new button shape edits `button.md` and every pattern inherits it. Nothing is edited in two places.
5. **Nothing is Stable until it ships from the package.** While screens keep moving, statuses stay *Proposed* / *Reconciled*; the changelog (`ROADMAP.md`, and a `CHANGELOG.md` once governance is set up) records each re-read with the file key and date.

## How to use these files in a spec

1. Before writing a spec, find the component on the Master board (`references/master/README.md`) and screenshot it; for the older evidence a spec already cites, a **Final Designs DS Compatible** section or numbered FINAL ONBOARDING frame.
2. Add a *Shipped today* column to the *What changes* table when shipped and DS-file differ.
3. If the spec departs from the shipped screen, say why in one sentence and cite the principle.
4. Never copy raw values from a screen; map them to tokens and flag drift.
