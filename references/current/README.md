# Current library — the app as it is drawn today

The Paper file **Snabbit · Current library** (`01M7A6B8YGJRP5SDF6G92SYGX0`, team *Rupam's Team*) holds current Figma
frames imported **exactly as drawn**. It is the starting point for every screen drawn in Paper (`CLAUDE.md` § The
visual law): a project file is a **clone of this file**, and a new screen is a duplicate of the nearest artboard here
with only the project's change made on it.

- Start a project file: `create_file { cloneFileId: "01M7A6B8YGJRP5SDF6G92SYGX0", name: "<Project>" }` — it comes
  with the tokens and every frame below. Delete the pages the project does not need.
- Add a frame: follow `IMPORT.md` in this folder, add its row here, and move its Figma page to *read* in
  `../SCREENS.md` in the same change.
- Assets (icons, illustrations, flattened backdrops) live in `assets/<frame>/` on the machine that imported them and
  are **not committed** while the repository is public (`.gitignore`). Paper keeps its own copy of every placed
  asset, so the library file works without them; they are needed again only to re-import a frame.

Imported 2026-11-13. Every artboard was compared with its Figma render side by side; *matches* means blocks sit
within about 1–2 px. Frames are 393 wide.

## Frames

| Paper page | Artboard | Figma file · node | State | Flattened (not live layers) |
| --- | --- | --- | --- | --- |
| Home | Home · logged out | Rupam · `1587:7930` | matches | the Refer promo banner (one image) |
| Home | Home · mobile data off sheet (logout on) | Rupam · `1559:32915` | matches | blurred Home behind the sheet (top 244 px only) · the illustration · the amber timer ring (redrawn as two flat halves; Figma's is a gradient stroke Paper cannot render) |
| Home | Home · red cards received (mobile data off) | Rupam · `1560:3108` | matches; glow centre slightly dimmer | the two −50 cards (Figma's vector) |
| Job | New Job alert · 3 Red Cards if you don't accept | Sahil · `12608:99149` (layer is misnamed *Red Card Waived*) | matches; ₹150 about 4 px wider (Paper's Outfit draws a wider ₹) | — |
| Job | Job In Progress · before 12 AM | Sahil · `12781:36518` | matches | the green timer ring (image) |
| Check in | Check In · job 1.1 km or more | Rupam · `1595:8297` | matches | — |
| Check in | Check In · Deny Job sheet | Rupam · `1595:8939` | matches | the screen behind the scrim (an older Check In, as Figma has it) · the jar pictogram |
| Check in | Check In · Early Logout sheet | Rupam · `1559:32070` | matches | the red-card stack (Figma's vector) |
| Check in | Check In · Map, happy path | Rupam · `3049:2767` | matches, except the Hindi banner line is about 35 px narrower (Figma uses Mangal; Paper falls back to the system Devanagari face) | the map tile |
| Red card moment | Red card sheet · Late login · after animation | Sahil · `12608:99781` | matches | blurred Home behind the scrim |
| Red cards | Red Cards · page (full, Android) | Sahil · `12608:94006` | matches | header red-card asset · the 36 px icon on *Your recent red cards* |
| Red cards | Red cards moment · Early Logout (over Home) | Rupam · `1560:2385` | matches; glow centre slightly dimmer | the three −50 cards (Figma's vector) |
| Red cards | Why sheet · Late login | Sahil · `12608:91436` | matches | the page behind the scrim · the Saathi avatar |
| Red cards | Why sheet · Jobs Rejected (manual deallocation) | Sahil · `12608:93134` | matches | the page behind the scrim · the Saathi avatar |
| Red cards · week | Red cards · past week | Rupam · `1603:11208` (393 × 2082) | matches | header card pair and two small icons (Figma's vectors) |

*Rupam* = *Expert App (Rupam)* `cIAH24e13VZJu31OmiMWrj` · *Sahil* = *Expert (Sahil)* `KiQaNqLFaH1orma4Uf7hzU`.

Copy is kept character for character, including *You will loose ₹400* and *You will recieve 3 red cards* — those are
Figma's spellings and are the design lead's to correct in Figma, not here.

## What the frames give you

Reusable, already-correct parts to duplicate rather than draw: the Android status bar and nav · the tab bar · the
header action discs with their pills (Help, SOS, Saathi, coins, red cards) · the centred state title · the earnings
card (collapsed and expanded with its breakdown rows) · the customer card with Listen and MAP / CALL / CHAT tiles ·
the ring-pill timer in green and amber · the plain timer (*CHECK IN BY* / *ACCEPT IN*) · Primary L button in pink,
green and disabled · the white *Deny Job* button · the *Swipe to logout* slide control · the dashed consequence band
· the warning sheet · the confirm sheet with two buttons · the *why* sheets (two-time comparison, timeline, *Next
time* line) · the Saathi player disc · the red-card chip · reason rows and expandable reason cards · the Kavach band
· house-rule tiles · the attendance card with its nudge · the hotspot card.

## Not in the library yet

No earnings month or day screen, no payout sheet, no onboarding form or OTP, no Saathi voice screen. No training screen either: 23 current TC-less training frames (home, video, questions, results) were imported on 2026-11-24 into the project file *TC less revamp* (`01M864K75YHZJVYBJBWRD9QWYC`), listed in `projects/tc-less-revamp/BUILD.md` § Baseline — bring them into this library when a second project needs them. They are on
pages of the two files that are only *listed* in `../SCREENS.md`; import them before a project needs them.
