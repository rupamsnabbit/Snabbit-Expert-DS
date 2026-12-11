# Expert App (Master) — every current screen, on one board

| | |
| --- | --- |
| File | Figma **Expert App (Master)** `crIpLr3EAN0l6U9s7HerTj` |
| Board | page **All flows** `24:2` → frame *Overview* `24:3` (the rows) and frame *Guide* `81:20373` (contents, one link per row) |
| Made by | the design lead, for the founder: the whole app in one place, the key screens of every stage in order, with arrows |
| Read | **2026-12-11** — every row listed from the layer tree; one picture per row saved in `rows/`. 29 rows, 201 screens (the *Guide* says the same) |
| Standing | **The first place to look** (`CLAUDE.md` § The visual law, `DECISIONS.md` 2026-12-11). It says which screens the app has and which version of each is the current one |

## How to use it

1. **Find the screen here before anywhere else.** Search the tables below by what the screen does. The row picture in
   `rows/` shows it; the node id opens it in Figma (`…/crIpLr3EAN0l6U9s7HerTj/…?node-id=<id with - for :>`).
2. **That frame is the current version** of the screen. Import it (`references/current/IMPORT.md`) or screenshot it,
   and start from it.
3. **If a working file has a newer version** of the same screen (*Expert (Sahil)*, *Expert App (Rupam)* —
   `../SCREENS.md` § *Current working files*), say so in one line and ask the design lead which to use. Do not pick
   silently. When the lead rules, the Master is updated and this index with it.
4. **A screen that is not on the board** is either an error state, a variant or an edge case (the board is the main
   path only), or it is new. Look in the working files next, then follow the usual order of sources.

The board is a map, not a spec. It decides *which* screen and *how it looks*; `principles/` still decide behaviour.

## Pages of the file

| Page | Node | What it is |
| --- | --- | --- |
| Intro | `0:1` | Cover: *Expert App · Live screens in master*, one button to the board |
| **All flows** | `24:2` | The board. Read this one |
| Go live | `167:19792` | A second copy of the Go live row (`167:19793`, 13 screens, same captions). Its 7th screen is a different frame from the board's (*When Selected Smart Shift* `167:22219`). Which copy is current: **not asked yet** |
| Sources (Not to refer) | `69:58375` | The pasted source sections the rows were cloned from. The page name is the rule: do not read from it |

## Reading the tables

- **Row** is the number and heading on the board. Several rows share a number (five rows are *01*).
- **→** between screens is an arrow on the board: a sequence. **·** means no arrow: alternatives or reference screens
  side by side, not steps.
- Each screen is *caption* `node id`. Size is 393 × 852 unless a height is given.
- Layer names in Figma are `Stage NN · heading` and `Slot · NN.n · caption`. Some no longer match the visible number
  (see *Known gaps*). The visible number is used here.

## The rows

### 00 App tabs — `51:49720` · [picture](rows/00-app-tabs.png)

The base page of each tab. No arrows.

Home `52:50289` (*C0 · Home, tomorrow not marked* — the lead: "this is our home") · Earnings `51:50225` (1933 tall) ·
Refer `51:50511` · Notifications `51:50787` (1948 tall) · Profile `51:50998` (1803 tall)

### 01 Signup — `67:66284` · [picture](rows/01a-signup.png)

App opens `67:66656` → Select language `67:66820` → Enter your mobile number `67:67022` → Enter OTP `67:67178` → Get
ready to earn `67:67513` → Name and gender `67:67662` → Name and gender, filled `67:67892` → Select your type of work
`67:68115`

### 01 Signup: House help — `67:68227` · [picture](rows/01b-signup-house-help.png)

Confirm these requirements `67:68599` → Get trained to join us `67:68792` → Pick a training centre `67:68947` →
Training Confirmed `67:69142` (1741 tall) → Keep Aadhaar number ready `67:69803` → Upload Aadhaar images `67:70135` →
Aadhaar verified `67:70345` → Signup done `67:70596` → Reach the training centre `67:70749` (1741 tall)

### 01 Signup: Home cook — `67:71283` · [picture](rows/01c-signup-home-cook.png)

Only the screens that differ from House help.

Confirm these requirements `67:71655` → Get trained to join us `67:72061`

### 01 Signup: Beauty — `67:73040` · [picture](rows/01d-signup-beauty.png)

Work experience `67:73412` → Confirm these requirements `67:73637` → Take our skill test `67:73838` → Pick a centre
`67:73993` → Select start time `67:74188` → Skill Test Confirmed `67:74366` (1741 tall) → Keep Aadhaar number ready
`67:75021` → Aadhaar verified `67:75352` → Add your driving license `67:75795` → Get ready for the skill test
`67:75969` → Share Expert ID and OTP `67:76122` → Skill test in progress `67:76295` → Skill test passed `67:76540` →
Select shift and location `67:76795`

### 01 Signup: bank, PAN and insurance — `67:76941` · [picture](rows/01e-signup-bank-pan-insurance.png)

Bank details missing on Home `67:77313` (1155 tall) → How to receive money `67:77562` → Bank Details `67:77737` →
Confirm this is you `67:77907` → Bank details added `67:78091` → Enter PAN card number `67:78251` → PAN verified
`67:78416` · Insurance `67:78849` → Who should get the money? `67:79026`

### 02 Training at a centre (TC) — `67:97994` · [picture](rows/02a-training-centre.png)

She attends a training centre; the app shows the states.

Training Confirmed `67:98366` (1741 tall) → Day 1 Training Tomorrow `67:99030` (1741 tall) → Reach the training centre
`67:99696` (1741 tall) → Reach before 12 pm `67:100362` → Share Expert ID and OTP `67:100991` → Day 2 Training
Tomorrow `67:101164` (1412 tall) · Missed Day 2 Training `67:101809` · Change training centre `67:102188` · Change
training date `67:102341`

### 02 Training by videos in the app (TC-less) — `67:102382` · [picture](rows/02b-training-videos.png)

Welcome to Snabbit Training `67:102754` → Training home `67:102974` (942 tall) → Training video `67:103331` → Start
knowledge check `67:103475` (936 tall) → A question `67:103779` → Correct answer `67:103952` · Wrong answer
`67:104309` → Assessment Completed `67:104514` → You are now an Expert `67:105002` · Assessment Failed `67:105165`

### 02 App education — `67:105346` · [picture](rows/02c-app-education.png)

Starts from training `67:105718` (936 tall) → Login `67:106072` · Change attendance `67:106204` · Job flow `67:107216`

The three tour screens are dimmed spotlights whose tooltips are loose layers; they read poorly out of context.

### 03 Go live — `24:600` · [picture](rows/03-go-live.png)

Passed training `29:40523` → Pick joining date `29:40556` → Your kit is ready `68:143242` → Select your shift &
location `68:143583` → Select preferred work areas `68:143775` (911 tall) → Select your shift start time `68:144946`
(911 tall) → Pick a shift that suits you `68:144650` (911 tall) → Select your lunch duration `68:145212` → Update your
shift timings `68:145350` → Confirm your shift timings `68:145514` → Hotspot location `29:40722` → Terms and
conditions `68:145735` (965 tall) → Congratulations `29:40782`

### 04 Login — `24:655` · [picture](rows/04-login.png)

Home before login `68:145813` → Login selfie `33:33340` → Selfie not accepted `33:33366` → Login successful `33:33419`

The lead's ruling (2026-11-30): the login selfie is the normal existing one, not the guided selfie.

### 05 Shift — `24:694` · [picture](rows/05a-shift.png)

Waiting for a job `33:33445` → Lunch break `33:33544` → Mark leave days `34:37598` (picture) → Select leave days
`34:37606` (picture) → End shift `33:33752` → After logout, earnings `33:33927` (1479 tall)

### 05 Shift: no show — `74:22278` · [picture](rows/05b-shift-no-show.png)

Login by 6:40 AM `74:22557` → No Show in 25 min `74:22432` → No show countdown `74:22628` → Red cards for no show
`74:22711` → No Show Today `74:22809` · Or, she reaches in time `74:22879` → Searching for jobs `74:22962`

### 06 Job — `24:749` · [picture](rows/06a-job.png)

New job `33:34066` → Reach job location `33:34076` → Check in `33:34086` → Job Started `79:20098` → Customer
preferences `33:34098` (1268 tall) → Job in progress `33:34144` → Ask if you can help `79:20211` → Enter OTP to end
job `79:20186` → What tasks did you do? `79:20236` → Rate the customer `79:20373` → Rating given `79:20386` → Block
the customer? `79:20427` → Unblock someone first `79:20449` → Unblock one `79:20548` → Customer is blocked `79:20406`

### 06 Job: Snabbit Kavach — `81:19995` · [picture](rows/06b-job-kavach.png)

No arrows.

Introducing Snabbit Kavach `79:26921` · Battery is running low `79:27662` · Are you in danger? `33:34178`

### 07 Red cards — `24:812` · [picture](rows/07-red-cards.png)

One story: a job cancelled after accepting.

Red cards breakup `36:29943` → Why she got it `39:30768` → Challenge by voice `39:31600` → Checking the red card
`39:32365` → Red cards stay `39:32385` · Or, red card waived `39:32475` · Penalty structure `36:30650` (1774 tall)

### 08 Earnings and payouts — `24:851` · [picture](rows/08a-earnings-payouts.png)

Monthly earnings `41:30785` (1933 tall) → Payout scheduled `41:32511` → Payout sent `41:32818` → Credited to her bank
`41:33145` · Daily earnings `41:35775` (1174 tall) · Trust and Safety penalty `41:33627` · Payout on hold `41:33941`

### 08 Early payout — `42:34306` · [picture](rows/08b-early-payout.png)

The ₹1,000 path.

Early payout `42:36455` → Enter amount `42:36635` → Confirm `42:36812` → Money sent `42:37207` → Back on Early Payout
`42:37296` → Payout processing `45:50611` → Credited to her bank `45:50746` → Not available yet `45:50880` → No bank
account `45:51017`

The last two arrows are drawn on the board but those two screens are separate cases, not steps.

### 09 Tiers — `24:898` · [picture](rows/09a-tiers.png)

Her tier on Home `45:47351` → No tier yet `43:43698` (1511 tall) → Gold tier `43:44942` (1511 tall) → Pink Diamond
tier `43:45648` (1511 tall) · Moving up `45:47685` · Moving down `45:47708` · A benefit: health insurance `45:48425`
(937 tall) · A benefit: accident insurance `34:234623` (picture) · A benefit: red card waiver `43:46673`

### 09 Coins and streak — `45:43841` · [picture](rows/09b-coins-streak.png)

Snabbit Coins `45:46389` → Coins for one day `45:48909` · Early logins `62:55972` (1591 tall) · Perfect jobs
`62:56313` (1591 tall) · Daily streak `62:56642` (1591 tall) · Streak earned `45:46571`

### 10 Referral — `24:945` · [picture](rows/10a-referral.png)

Invite on Home `47:48179` (992 tall) → Saheli referral page `47:49433` → Referral rules `47:49709` → Choose saheli to
refer `47:49906` → Her referrals `47:49951` → One saheli's progress `47:49975` → Bonus sent to her bank `47:50002`
(1185 tall) · Bumper contest leaderboard `47:50197` (1516 tall)

### 10 Bonuses and notifications — `47:48132` · [picture](rows/10b-bonuses-notifications.png)

Shakti Bonus `48:49457` · Notifications tab on Home `49:49533` → Notification Centre `49:50063` (1948 tall) → A post
opened `49:50274` · Saved posts `49:50334` (936 tall)

The lead's ruling (2026-11-30): no Pragati bonus for now; Shakti only.

### 11 Rate card — `58:50202` · [picture](rows/11-rate-card.png)

My Rate Card `59:235012` (*Updated My Rate Card*, 2922 tall)

### 12 Attendance: marking the next days — `71:18614` · [picture](rows/12a-attendance-marking.png)

Home, tomorrow not marked `71:18986` → Sheet 1: mark tomorrow `71:19196` → Sheet 2: mark Thursday `71:19377` → Home
after marking `71:19700` · Home, tomorrow Present `71:19908` · Home, tomorrow Absent `71:20116` · Home, tomorrow
Weekly Off `71:20324`

### 12 Attendance: changing it from Profile — `71:20405` · [picture](rows/12b-attendance-profile.png)

Profile, Attendance row `71:20777` → Attendance page `71:21078` → Change Wednesday `71:21239` → To Absent, 3 red cards
`71:21375` → Attendance Updated `71:21598` → Wednesday is Absent `71:21733` · Attendance page after cutoff `71:21867`
· Attendance page, Smart Shift `71:22024`

### 13 Emergency logout — `59:255562` · [picture](rows/13-emergency-logout.png)

Two screens, no captions and no arrow on the board. Captions here are from the picture.

The sheet *Emergency logout will lead to* (1 Red Card · Miss Full Shift · Lose ₹250; *Go back* / *Logout*) `68:181155`
· The red card moment over Home, *EMERGENCY LOGOUT* `68:181550`

### 14 Change shift or hood — `58:50728` · [picture](rows/14a-change-shift-hood.png)

The change-hood path by voice. **These frames are 360 × 800, not 393 × 852.**

Choose what to change `61:55544` → Listen to the example `61:56375` → She says the place `61:56405` → Confirm what you
said `61:56456` → Open slots `61:56565` (858 tall) → Confirm your move `61:56753` → Starts in 3 days `61:56879` →
You're moving `61:57022`

### 14 Seva and Snabbit store — `64:55588` · [picture](rows/14b-seva-store.png)

Seva `64:56538` → A Seva place `64:57169` · Snabbit Store `64:57431` → Snabbit Store `59:256701` (picture) → Snabbit
Store `59:256685` (picture) → Snabbit Store `59:256693` (picture)

## Known gaps

Recorded so that nobody treats them as design decisions. Each is a question for the design lead, not something to fix
from here.

- **Seven slots hold pictures, not frames**: 05 *Mark leave days* and *Select leave days*, 09 *A benefit: accident
  insurance*, and three of the four *Snabbit Store* screens. A picture cannot be imported layer by layer; ask for the
  source frame.
- **Row 14 Change shift or hood is 360 × 800.** Every other row is 393 wide.
- **Rows 04–06 may hold older versions** of Check In, Job In Progress and Mark leave days than the working files
  (*Expert App (Rupam)* `1595:8297`, *Expert (Sahil)* `12781:36518`, and the attendance v2 rows in row 12). Noted on
  2026-11-30; not re-checked on 2026-12-11. This is the case rule 3 above is for.
- **Bottom navigation differs between Home screens.** *Home before login* in row 04 shows four tabs (Home, Earnings,
  Refer, Profile); the Home screens given the five-tab nav on 2026-11-30 show Notifications as well.
- **Notification Centre frames carry placeholder text.**
- **Profile's *Rate card* row is a guess**: no Profile in any source file has one; its place and icon are stand-ins.
- **Two things are called Seva**: the nearby-places map (on the board) and an issue-raising flow in *Expert App 2.0*
  (not on the board).
- **Not on the board**: change shift time, manual pick and waitlist cases for hood change; Smart Shift attendance
  flows; no-internet and not-saved cases; the guided selfie; any store catalogue or checkout.
- **Layer names that no longer match the board**: the *Emergency logout* row is named `Stage 12 · Attendance`; *Change
  shift or hood* is named `Stage 13` and reads 14; Go live slots 03.4 and 03.5 are in swapped order; two slots share a
  name in rows 05, 09 and 14.
- **A second Go live** sits on its own page (above).

## Keeping this file true

The board changes whenever the lead pastes or moves a row. This index is a reading of it on the date at the top.

- Before relying on a node id from here, open it. If it does not resolve, re-read the row.
- To re-read: list `24:3`'s children (rows), and in each row the frames named `Slot · …` (first non-text child is the
  screen, the text child is the caption). Take one screenshot per row into `rows/`. Update the date, the counts, the
  tables and *Known gaps* in one change, and add a line to `CHANGELOG.md`.
- `rows/*.png` are **not committed** while the repository is public (`.gitignore`); they stay on the machine that read
  the board. The tables are the committed record.
- How the board was built, row by row, is in `HANDOFF-expert-master-figma.md` at the repository root (local working
  notes from 2026-11-30, not committed; this file replaces its tables).
