# Decisions

Design decisions that constrain everything downstream. One entry each, dated, with the consequence spelled out. Reverse a decision by adding a new entry, not by editing the old one.

## 2026-09-07 — Outfit is the only type family

**Decision.** Compose/KMP uses Outfit for all text. No companion or second family is added, including for Indic scripts.

**Consequence.** Outfit covers Latin and numerals only. Hindi, Marathi (Devanagari) and Kannada glyphs render in the platform's system fallback face, which differs by device. To keep layouts safe: any container that may hold those scripts uses the type scale's line height × 1.15, text wraps and never truncates, and every text component is reviewed in all four languages at large font size (P9). Numerals stay Latin (₹1,250) so amounts always render in Outfit.

**Revisit if.** Field feedback shows Indic text clipping or looking inconsistent enough to hurt trust; or the design-system package adds a bundled Indic face.

## 2026-09-07 — Phosphor Icons only

**Decision.** All icons come from Phosphor Icons. No other set, no custom glyphs, no emoji used as icons.

**Weights.** `regular` is the default. `fill` marks selected/active state (tab bar, selection cards, toggled controls) so state is carried by shape as well as colour (P1). `bold` only for deliberate emphasis. `thin`, `light` and `duotone` are not used.

**Consequence.** The iconography foundation reduces to a meaning register: one Phosphor icon name → one meaning in the Expert app, in `foundations/icons.md`. An icon not in the register is not used until it is added. The Figma library's icon frames (Icons Group, Icons_Karma Bonus, Pay Summary – Icons, Lock, Smileys, SNABBIT COIN) are reviewed against Phosphor; anything that is not a Phosphor glyph becomes an illustration asset or is replaced.

**Revisit if.** A required meaning has no Phosphor glyph after a real search; then propose an illustration, not a custom icon.

## 2026-09-07 — Assets: two layers, continuing the existing illustration system

**Decision.** Assets follow the system built by Snabbit's previous visual designer (*Snabbit Assets* Figma file). Two layers: **illustration** — flat vector with soft gradient shading, pink stage, pink/purple/yellow palette — for scenes, status pictograms, characters and faces; **reward** — metallic 3D hexagons, discs and cards — only for badges, tiers, bonuses, coins and penalty cards. *Supersedes the earlier same-day note that everything should be soft 3D, which was made before the assets file was reviewed.*

**Consequence.** "If it shines, it's earned" is a rule the expert learns without text: nothing informational is glossy, nothing earned is flat. Assets are registered like icons in `foundations/assets.md` by class (scene, picto, character, reward, face, state), made from a six-asset reference sheet with per-class style prompts, and checked against the layer's style lock. The gold coin and red card marked "old" are deprecated in favour of the pink Snabbit coin. All assets move to an Assets page in the design-system file.

**Revisit if.** A new asset class appears that fits neither layer; then add a layer here, do not blur the two.

## 2026-09-07 — Light mode only, for now

**Decision.** Tokens define light mode. No dark values are invented.

**Consequence.** Semantic names are mode-ready; a dark mapping is a later token task, not a per-screen decision.

## 2026-09-07 — Navigation: keep the shipped four-tab bar and the labelled home actions

**Decision.** The bottom tab bar stays **Home · Earnings · Refer · Profile**, as the live app ships it, with the pink pill indicator; icons become Phosphor (`spray-bottle`, `currency-inr`, `users`, `user-circle`). Rewards and Saathi are **not** tabs. The Home header keeps the shipped *disc + label pill* item (now the `HeaderAction` sub-component) with a fixed set and order — coins · red cards · Saathi · SOS — and drops Help, bell and ≡. The greeting moves from the header into the content. *Supersedes the first HeaderNav / BottomTabBar drafts, which proposed a five-tab bar (with Rewards and Saathi) and unlabelled chips + bell in the header — written before the shipped bar had been reviewed.*

**Consequence.** Experts relearn nothing: the map they know is the map. The system gains one small component (`HeaderAction`), one governed badge kind (`promo`, Refer only, live bonus only), and a rule that SOS is always the rightmost labelled action on Home and every in-job screen.

**Revisit if.** Rewards outgrows the header (tier, coins, streaks, contests in one place) — then it becomes the only permitted fifth tab.

## 2026-09-08 — No FAB component

**Decision.** The system has no floating action button. A floating control is an IconButton `L` `circle` at `elevation.floating`, and exactly two exist: the camera shutter (MediaCapture) and recentre on the taller arrival map. No extended FAB, no `+` / *New* action, at most one per screen.

**Consequence.** Benchmark row *Floating action button* is closed against IconButton; `elevation.floating` stays the only control shadow. The expert never creates content, so the M3 FAB's purpose does not exist in this app; a labelled floating action is a Button in the bottom action bar (P2).

**Revisit if.** A pannable map with more than one control ships (zoom, layers) — then a `MapControls` composition, still built from IconButtons.

## 2026-09-08 — Read the shipped screens; four header/stepper corrections

**Decision.** The two screen files (*Expert App 2.0*, *Shift – Job Lifecycle DS*; pages listed in `references/SCREENS.md`) are the evidence for "what ships today" in every spec. Read against them: the Home header keeps the shipped **bell at left**; the action cluster is coins · (red cards) · Saathi · **SOS rightmost** — the one deliberate change from shipped (P7: SOS in the same place on Home and in-job). **Help** (headset) and **Saathi** (chat) are two different actions: Help is a call and appears on job screens beside SOS; Saathi is the chat and appears on Home. HeaderNav gains a **`state`** variant — centred icon + title, no back — for full-screen job states only. Stepper gains an **`unordered`** mode for independent steps (*complete them in any order*), matching the shipped Training screen.

**Consequence.** Every future spec starts from a screenshot of the shipped form and records it in its *What changes* table; a departure from shipped must cite a principle. `references/SCREENS.md` says which pages and sections count as shipped.

**Revisit if.** The shipped app moves SOS to the right on Home — then the P7 rule is simply met and the note above can go.

## 2026-09-10 — Tooltip, ProgressButton and Popover are components again

**Decision.** Three things earlier removed from the core count are reinstated as **separate components**, each with its own spec and live page. *Tooltip* (`tooltip.md`) is the small anchored bubble: `label` names an icon-only control on long-press; `status` announces a change at the thing it points at (the Timer gained fifteen minutes) in a tone computed from that thing, for `timeout.toast`. It is not the Coachmark, which keeps first-use lessons (scrim, voice, one way out). *ProgressButton* (`progress-button.md`) is a Button whose band the **clock or the server** moves (`countdown` · `progress`); the hold Button's band is moved by **her finger** — two authors of motion, two components, so a fill never means two things. *Popover* (`popover.md`) is a non-modal surface with two or three actions about a tapped map marker, limited to a whitelist of three sites; three-dots overflow menus still do not exist. *Supersedes* the 2026-09-08 notes in `coachmark.md` ("Colored Tooltip deleted", "Tooltips → Coachmark") and `button.md` ("Progress Buttons → hold behaviour"), and the ROADMAP line "Removed from the count".

**Consequence.** Core count 46 → 49. The shipped Colored Tooltip on the Timer and the shipped Progress Buttons have a home in the system instead of being explained away; the shipped green *Accept Job* becomes brand (no success Button tone), the red *15 mins remaining* becomes warning (the Timer's `attention` tone). Tooltip `status` is a second consumer of the 0.20.0 `text*Strong` tokens. BENCHMARK P2 Popover is closed.

**Revisit if.** A year in, no screen has used a Popover — then deprecate it per `GOVERNANCE.md` § 1 rather than keep an unused core component. Or if experts in device review (checklist row 16) do not discover long-press labels at all — then `label` is dropped and only `status` remains.


## 2026-09-22 — Reuse before you invent; the live app is the first reference

**Decision.** Tech feedback: low bandwidth, reuse existing components, build new only where nothing existing serves.
The Beauty inventory ledger was designed as new surfaces (a ProductTile grid, a two-segment bar) when the shipped
**Earnings statement** already had the shape — and `patterns/payout.md` § 1 already said so. Seven screenshots of
the live app are now registered in `references/shipped-app-2026-09-22/`, each region mapped to the component it
*is*, and three rules follow. (1) **The first reference read is our own app**, before Mobbin and before the tier
tree (`EXTENDING.md` § Reuse before you invent; `CLAUDE.md` hard rule). (2) Every spec's status line carries an
**In app** mark when the app ships it; a Proposed spec without one is a **build request** and must say so and name
the reuse it rejected (`GOVERNANCE.md` § 1). (3) A new component or variant must name the shipped component it
tried. Landed from the read: **RateTable** and **BenefitTile** (genuinely missing, both In app); Card `hero`,
Stepper `progression`, Accordion `week` with tier tint, HowToClip `story`, DatePicker month pager, ListItem
*current* (variants of things that ship). Four shipped departures from principles are **recorded and kept as
shipped** — hero and tile fills by colour (P6), Amount + Tag in one trailing slot, the tier tint — because reusing
them costs nothing and changing them costs a sprint; the design lead decides, not the spec.

**Consequence.** Two of this month's core proposals are re-marked: **QuantityStepper** is a genuine build request
(no increment control ships); **ProductTile** is an *avoidable* one — every use can be a ListItem with an image
leading, the shipped breakup row — and defaults to that. **Button `accept`** (2026-09-16) is recorded as superseding
the 2026-09-10 *no success Button tone* decision, which was not consulted at the time. The Beauty ledger rework to
the payout shape is project work, logged in that project. Core count 49 → 51.

**Revisit if.** The package ships and the "In app" mark stops being the cheaper path — then the mark retires and
**Stable** does its job.


## 2026-09-22 — Statement, HeroCard, WeekStrip from the live app; ProductTile and QuantityStepper withdrawn from core

**Decision.** Six more live-app crops (both earnings cards, the coins week view, the three tracker heroes) become
three components drawn **exactly as shipped**: **Statement** (band · rows with breakup, asset count and caret ·
total · schedule with a date tile · footer), **HeroCard** (filled two-part card with a Stat `L`, four tones), and
**WeekStrip** (`band` for streaks, `dots` for independent days, reward markers). `patterns/payout.md`'s re-shape of
the statement is withdrawn; the built card is the spec. Card `hero` (added the same morning) points at HeroCard.
**ProductTile** and **QuantityStepper** — invented 2026-09-15/18 from Mobbin, not from any Snabbit screen — leave
`components/` for `briefs/` as Tier 3, templates and nav entries removed; they return only by the rule of three.

**Consequence.** Core 51 → 52 (−2 +3). Five shipped departures are recorded in the specs and **kept**: the
statement band's green as a heading colour, the total shown twice, *Summer Bonus ☀️*, three hero hues, red Sunday.
The Beauty inventory ledger's rework — a Statement per order, a week pager above it — is project work and waits.

**Revisit if.** A browsing surface genuinely needs pictures over rows, and a third feature asks for the same tile —
then ProductTile comes back through the rule of three, with the shipped ListItem named as the thing it tried.

## 2026-09-23 — Beauty job cycle: add-ons are told, not asked; *Complete job* any time

**Decision.** For the Beauty job cycle (`projects/beauty-job-cycle`, stakeholder answers 2026-09-23): (1) a customer's
**add-on is a service** with its own time and items, it can arrive **only while the job is in progress**, and the
expert **cannot refuse it** — so it arrives as a `BottomSheet info` with one action and a way to call help, never a
Banner with Accept / Decline; (2) **Complete job is available at any point during the job**, with no reason line.

**Departs from.** `patterns/check-in-out.md` § 3 (*Complete job* enables 10 min before the end; early completion is
a support decision) and its *Customer extends the job* edge (Accept by tap / Decline by hold). The Figma linear flow
(`686:12720`) enables *Complete job* at 15 min left.

**Why it is safe.** Finishing needs the customer's end code (NumericKeypad `otp`), so she cannot end a job the
customer has not agreed to end — the code is the second gesture P3 asks for. An add-on she cannot refuse must never
arrive silently (P5): sound, spoken line, the sheet, a `Tooltip status` on the Timer, and the *Job timing* and
*Duration* rows all change in the same moment (`components/timer.md` § Behaviour, landed the same day).

**Consequence.** The Househelp flow is unchanged; the pattern gains a Beauty variant section when the project writes
its pattern (Step 5). Open, and asked of the stakeholder: what happens when an add-on needs an item she does not carry
(`SCOPE.md` Q23), and whether completing early changes earnings (Q26, Payout).

**Revisit if.** Experts report finishing early by mistake, or customers dispute early completions.

## 2026-09-24 — Beauty job cycle: no setup buffer; a photo of the setup starts the job

**Decision.** For the Beauty job cycle (`projects/beauty-job-cycle`, stakeholder 2026-09-24) the setup buffer is
**not built**. Experts take 2–3 minutes to set up, so a 10-minute countdown only adds a wait. After the start code
she is told to set up properly and take **one photo of her setup**; the app says **Job started** only after the
photo, and the service clock runs from there. The start code now *checks her in* (its button reads *Check in*, not
*Start job*), because it no longer starts anything.

**Departs from.** PRD § 4 *Buffer time* (*"a fixed buffer window opens before the service timer starts"*). The PRD
stays verbatim; this entry is the record. Also leaves `components/timer.md` `buffer` mode, landed for this project on
2026-09-15, with no consumer.

**Why it is safe.** Nothing new is invented: the setup screen is the old buffer screen without the Timer, the camera
is `MediaCapture preview` with the `scene` guide (camera-only, SOS in the header, Retake on a failed shot), and
*Job started* is the shipped sheet from `patterns/check-in-out.md` § 2. The job starts when the photo is **taken**,
not when it has uploaded, so a weak signal never holds her at the door. The photo asks her to keep the customer out
of it.

**Consequence.** Setup time is no longer protected by a clock — she sets up on her own pace, then starts. Open, and
asked of the stakeholder (`SCOPE.md` Q27–Q30): who reviews the photo and whether it can lead to a penalty (if so she
must be told before she takes it, P6); what a correct setup must show; whether the clock starts at the photo or the
code; and what happens when she cannot take a photo at all.

**Revisit if.** Setup times in the field grow past a few minutes, or photos turn out to be unused — then either the
buffer returns (the Timer mode is still specified) or the photo step goes.

## 2026-09-24 — Promotions have one shape; reactions are Chips; a day's detail is a sheet

**Decision.** The *Expert (Sahil)* sheet (`KiQaNqLFaH1orma4Uf7hzU` → `8510:23259`, ~70 frames, read in
`references/expert-sahil-rewards-2026-09-24/`) is registered as a **proposed, not shipped** file and translated, not
transplanted. (1) Its twenty-two referral, contest and festival cards — six fills, six border colours, six button
colours — become **one PromoCard** (`components/promo-card.md`, Tier 1, build request): `bgPrimary`, `borderDefault`,
a `bgBrandSubtle` media ground, one Button tone, identity carried by the asset and an eyebrow Tag. Colour that means
only *a different prize* is decorative colour, and for an expert who reads slowly colour is a language (P6). (2) Emoji
reactions become **Chip `reaction`** — the Chip already has the two slots (icon, count); `fire` is not offered because
it means *streak*. (3) The seven centred day cards become **BottomSheet `info`** with a day-detail recipe: attendance
as a Tag, wins as reward assets, *Got it* as the one action — the sheet is the app's only modal surface and *Okay!* is
banned copy. (4) Stories reuse the shipped HowToClip `story` circle and the clip player gains a `story` mode with a
time Caption and the reactions row, still without a scrubber knob (P3). (5) A bonus wallet is a HeroCard `reward` with
a `facts` bottom. Nothing on the sheet needed a second new component.

**Consequence.** Core 52 → 53; patterns 10 → 11 (`patterns/notification-centre.md`). Six icon meanings and two assets
registered; `whatsapp-logo` is the one third-party mark allowed as an icon. Copy masters are English (*Invite on
WhatsApp* · *See contest* · *Claim bonus* · *Got it*); the sheet's romanised Hindi is not one of the four scripts and
is not a master. Growth supplies prize photos as campaign content, never as registered assets.

**Open, for the design lead.** Festival and religious imagery (the Ganesh idol) — proposal: a generic festive scene
and a diya-motif reward disc, the festival named in text. Whether *Utsav Bonus* is a brand word or a bonus name. Which
surface opens the day-detail sheets (a month calendar with markers is implied but not drawn). Whether the Hub accepts
*a friend* for *Saheli* in English copy.

**Revisit if.** Growth ships a campaign that cannot be said in one title line and one Button — then PromoCard gains a
slot, not a colour. Or the Rewards home is drawn and the day sheets turn out to open from a Statement, not a calendar.

## 2026-09-24 — The Refer tab is a Statement and a leaderboard, not new components

**Decision.** The proposed Refer screen (`references/refer-tab-2026-09-24/`) is translated with **no new component**.
Its friend cards — placeholder avatar, name, *Day 7 completed*, a green **Claim Bonus** Button, phone and WhatsApp
icons in the row, an orange *Processing* strip, a *Claimed 🤑* pill — are the shipped **Statement** with an Avatar
leading each row: ready to claim is Amount `brand` with a caret, in progress is Amount `locked` with its condition,
claimed is Amount `positive`, and a bonus on its way is a `schedule` row with a date tile. Claim, call and message
move to the friend's own screen, because a Button in a list row and two IconButtons in one row are the two things
`list-item.md` forbids. The contest is a Card: prizes on a metallic podium asset, ListItem rows with a new **`rank`**
leading (medal assets for 1–3), her row `current` with a **You** Tag (in a list of people the marker is the word),
a Nudge whose consequence is a rank. The inline video becomes **HowToClip `guide`**, the form the roadmap had open
since 2026-09-08, without the drawn scrubber knob. The purple and pink sections become Cards on the page; the
confetti hero becomes the PromoCard `referral` specified the same morning.

**Consequence.** Patterns 11 → 12 (`patterns/referral.md`); ROADMAP's *HowToClip `guide`* item closes. Four reward
assets (`rank-1/2/3`, `podium`) and one icon (`corners-out`) registered; `whatsapp-logo` now also means *message a
friend she referred*. Growth supplies podium prize photos as campaign content.

**Open.** What the leaderboard ranks (drawn as referral earnings); whether the per-screen language toggle belongs on
the share sheet instead of the header; the *Saheli* wordmark; what *day 7* counts.

**Revisit if.** Experts in device review do not find the claim on the friend's screen — then the ready-to-claim row
gets the one allowed IconButton (`hand-coins`) as an `actionable` row, still never a labelled Button in a list.

## 2026-09-28 — Words are the last medium; a step is a screen

**Decision.** P1 gains six rules and three checks that turn *show first, then say* from an intention into a method:
**text is the last medium** (picture → shape → icon → number → word); **an instruction a picture can show is a
picture**, and a rule about what to avoid goes into the picture or the voice line, not a caption; **a step is a
screen, not a numbered line**; **one instruction line per task screen**, with the *why* behind one tap; **related is
not needed** — context she already has is not repeated on a step screen (SOS and Help stay); **a missing picture is
not a reason for text**. The persona gains *She knows her job better than the app does*: explain only what is new to
her or what she could get wrong. `content.md`, `assets.md` and `CLAUDE.md` carry the same rule in their own terms, and
the build plan gains step 4, *then take words away*.

**Evidence.** The design lead's review of a *Get ready* screen drawn for the Beauty job cycle against the shipped
setup-photo flow (`references/setup-photo-text-vs-visual-2026-09-28/`): every line on the drawn screen was true and
the persona had been read, and it still "explained like to a kid". The existing rules already said *one idea per
line* and *text confirms*, but nothing said *how few* lines, or that a sequence belongs in screens rather than in a
list — so a careful reader of the persona produced more text, not less. Field evidence from experts is not yet
recorded; the shipped flow is the only in-use evidence.

**Consequence.** A screen review now fails a task screen with two instruction lines, a numbered list of instructions,
a caption that restates the picture, or a context card the step does not need. Placeholder illustrations are briefed
by what they must show. The 16-row component checklist is unchanged — this is a screen rule, checked by P1's checks
and `content.md` § 10. Governance asks a founder to confirm a principle change: **pending**.

**Revisit if.** Device review shows experts missing a step because its reason was behind a tap — then that step's
*why* moves onto the screen as its one line, and the rule stays.

## 2026-09-29 — Beauty setup: a 5-minute window returns; the job starts at the photo or at zero

**Decision.** After the start code, the Beauty expert gets a **5-minute setup window**, shown as Timer `buffer`
(*Job starts in 4:23*, calm to zero) in a sheet over the job screen. **Take photo** ends it early and the service
clock starts at the photo; if the window runs out, **the job starts on its own** and the sheet keeps asking for the
photo. This partly reverses 2026-09-24 (*no setup buffer*): the photo still starts the job, but there is again a
countdown and an automatic start. The length is a config value (PRD § 4).

**Why.** The design lead's redraw of 2.04 under P1 (2026-09-28) — the shipped setup sheet carries a ring (P5: time
as a shape), and an open-ended wait with a customer watching gives her no sense of how long she has. The
stakeholder's 2–3 minutes fits inside 5 with room to spare.

**Consequence.** `timer.md` `buffer` has its consumer back and is not withdrawn. SCOPE Q29 is answered. Still open:
what the sheet shows at zero (2.04a, specified in `BUILD.md`, not yet drawn), and whether a non-dismissible `info`
sheet is an allowed variant (ask 10). Needs the stakeholder's confirmation, since it changes their 2026-09-24 call.

**Revisit if.** Experts routinely run past zero (the window is too short), or the automatic start leaves photos
missing (then the photo becomes a gate, Q30).

## 2026-09-29 — Walkthroughs: a Paper page, tapped through on a phone

**Decision.** A flow drawn in Paper may be shown as a **walkthrough** — the page's screens played on the Android
emulator, tapping from screen to screen with the drawn controls working (expandable cards, countdowns, code entry
with the keypad, steppers, chips, sheets rising and falling). It is built from Paper's own code by
`tools/walkthrough/`, run by the `walkthrough` skill, and kept per project in
`projects/<slug>/walkthrough/<page>/` (`flow.json` holds the taps). This narrows the rule in `CLAUDE.md` that
nothing in the repository is a prototype: a walkthrough is a way to *show* a design, not to make one.

**Why.** Stakeholders and experts understand a flow by moving through it; a row of screenshots hides the order, the
sheets, the timers and what a tap does (P5). The design lead draws in Paper, and Paper's code is already the design,
so the walkthrough can be built without redrawing anything.

**Consequence.** Screens are never redrawn to make them work and a state Paper does not draw is never invented — a
missing state (a card's open state, a filled field) is reported to the designer and appears on the next refresh.
Artboards are named `N.NN · title`, variants `N.NNa`, dropped screens start with `✕`; anything without a number is
not a screen. A walkthrough is not evidence for a spec and is not published on claude.ai; it runs on this Mac and the
emulator only. The first one is Beauty's *Job lifecycle · linear* (28 screens).

**Revisit if.** Walkthroughs start being used to decide a design instead of showing one, or the team needs them on
real phones outside this Mac — then hosting and a review step are decided here first.


## 2026-10-01 — Hood and shift change: hours not types, the shipped shift card, no Saathi, hood + area

From `projects/hood-shift-change` (design lead and PM, 2026-10-01).

**Decision.**
- **Hours, not shift types.** The expert never sees *Full time*, *Part time* or *Smart Shift*. Timings are offered as hours a day, anchored on the hours she works now (never asked). Lists open on a `Chip filter` row of the hours open in that hood, with **her hours pre-selected**. Hours a hood does not offer are not shown. A split day is drawn as block · break · block. The confirm says *2 hrs more a day* or *2 hrs less a day* only when the hours change.
- **The shipped shift option card is the card for every timings list.** Pay sits top right as *Earn up to* · ₹ · *a month*, then the hood, area · km and `map-pin`, a divider, and the day. Kept departures from the shipped card: pay neutral, not green (P6); *up to* spelt correctly; `content.md` time format; hours that add up plus the break's length (P9).
- **No Talk to Saathi in this flow.** Change hood, change shift time and start late never offer Talk to Saathi, including locked and closed states and searches that find nothing. Help stays in Profile → Help. *This overrides the 2026-09-30 project rule that "the way out is Talk to Saathi".* (Design lead: "don't let me talk unnecessarily".)
- **Hood + area.** *Hood* is where she works, named by its landmark and sector (*Kudlu Gate*, *Near Forum Mall · 6th Sector*). *Area* is the bigger place (*Koramangala*, *Bommanahalli*), used only as a list heading and a card's second line. List headings are area names, never *Near your home*, because we know only where she is now. The top row reads *Your hood now · Kudlu Gate · 12 km*. *Supersedes the 2026-09-30 project choice "Area = cluster; hoods by name, no word".*

**Consequence.** `components/selection-card.md` § rich is reconciled to the shipped card (pay trailing, divider, a day rail of up to three lines). `components/chip.md` § filter allows a default other than *All* (her current value). `foundations/icons.md` gains `coffee` = break. *Hood* and *Area* enter the vocabulary in `principles/PRINCIPLES.md` and `foundations/content.md`. Each lands as its own change, with CHANGELOG, site and lint.

**Revisit if.** Research shows experts need the type word to understand a split or shorter day, or that without Talk to Saathi they stall on a locked state rather than wait for the date.

## 2026-10-07 — A trailing checkbox beside a meaning icon; a choice-list title may be SemiBold

From `projects/hood-shift-change` (G4 · *Pick instead*: she picks up to 3 work areas from a list). Approved by the design lead, 2026-10-07.

**Decision.**
- **Trailing checkbox.** `components/selection-controls.md` puts the Checkbox at the start of the row. In a **multi-select** row whose leading slot already holds a **meaning icon or pictogram that must stay** (`map-pin` for a place), the Checkbox moves **trailing**: the icon keeps saying *what*, the box says *picked*. The whole row stays the ≥ 48 dp target; the box is the same 24 dp with the `interactiveDefault` fill and white `check`; a picked row is tinted `bgBrandSubtle`. With a cap, a counter (*2 of 3*) sits by the list heading, and at the cap the unpicked rows go `textDisabled` with no box and the slot kept. Radio never moves, and a row with no meaning icon keeps the box leading. *This is an exception to "Checkbox and Radio sit leading".*
- **SemiBold choice-list title.** `components/list-item.md` sets the title Regular. In a **choice list** (rows the expert picks from, single or multi-select) the title may be **SemiBold**, because the title is the thing being chosen. Every row takes the same weight, and the weight never changes on selection. Information lists stay Regular. *This is an exception to "Title `BodyLg` 16 Regular".*

**Consequence.** Both specs carry the exception with its limits, a Figma ask (a `Control position` / `Trailing` = Checkbox property and a capped state; a `Title weight` property allowed only on selection rows), and checklist rows updated. The same change adds Chip `removable` (`components/chip.md`) for the picked-values strip above such a list, and widens `x` in `foundations/icons.md` to *remove this value*. A screen that puts a checkbox and an icon side by side in the leading slot, or bolds an information list's titles, is not using this exception.

**Revisit if.** Experts on device miss the trailing box (tap the icon and expect nothing), or a list with a trailing box and another with a leading box appear on the same flow and confuse her; or SemiBold titles spread to information lists.

## 2026-10-23 — Payout status lives on the shipped schedule row; red only when she must act

From `projects/payouts-revamp` (monthly payout visibility, early payout visibility). Asked by the payouts stakeholder in the 2026-10-22 review; approved by the design lead, 2026-10-23.

**Decision.**
- **One row, its current step.** The monthly payout's whole journey — approaching, sent, paid, retrying, send it yourself, bank details wrong, bank not added, next batch — is shown as a **status of the shipped *Monthly payout* schedule row** in the month statement, not as a timeline, a new card or a Home element. `components/statement.md` gains § *Schedule row status*; `patterns/payout.md` § 2 holds the steps.
- **Red means she must act; amber means we are acting.** A failed attempt that the system will retry is `waiting` (amber, `arrow-clockwise`, *trying again in [X] hours*), because she has nothing to do and the stakeholder's brief was *no anxiety*. Red is reserved for the three steps that need her tap.
- **The action is one tap down.** The Statement holds no Button; the row opens a BottomSheet `info` with the reason and the one action, as the shipped red *Add UPI / bank account ›* row already does.
- **Departure from the shipped tile.** The app fills the date tile solid green / orange / red under white digits; white on `textWarning` is 3.2:1 and on `textSuccess` below 4.5:1. The spec keeps the tile and uses the soft wash + strong text step (`tag.md`'s measured pairing).
- **Withdrawn**: `payout.md`'s 2026-09-22 proposals of a Tag per schedule row with the fix as a Button on the row, the NumericKeypad early-payout picker with a fee row and a confirm sheet, and the Home Snackbar for a failed or blocked payout. The shipped screens carry the states instead.

**Consequence.** The early-payout flow keeps every shipped screen; its *Recent withdrawals* row takes Tags (*On its way* · *Paid* · *Failed*), and a Banner on the home card carries the unresolved failure. Two pictograms are proposed for the failure reasons (`transfer`, `passbook`). Figma: a `Tone` variant on the `DateTile` and a `StatusLine` on the schedule row.

**Revisit if.** Experts read amber *trying again* as *my money is lost*; or the payment partner's real failure reasons do not fit the three placeholders; or a payout needs more than one row's worth of explanation.

## 2026-10-29 — A payout on its way is blue; the date tile gives way to a flat status disc

**Decision.** The Statement schedule row gets a fifth tone, `moving` (blue: `bgInfoSubtle` wash, `textInfoStrong` line and icon, `clock`), for *sent* and *processing*. Amber (`waiting`) now means only *something went wrong and we are fixing it* (retrying, on hold). The leading 48 dp slot holds the **date tile while the money is coming** (`neutral`) and a **flat status disc** once something has happened; the status line then carries the only date. Status discs are flat Phosphor icons, never a metallic 3D asset. Recorded in `components/statement.md` § Schedule row status, `patterns/payout.md` § 2 and § 4, `components/tag.md` (tone meanings), `projects/payouts-revamp`.

**Why.** The design lead (2026-10-29) asked whether *processing* should be yellow since it is good news. Amber was carrying both *fine, on its way* and *failed, we are retrying*, so a normal payout looked like a troubled one — one colour, two meanings (P1). The tile-to-disc rule came from the lead's card C2: after the payout is sent, a tile showing the send date beside a line saying *Expected by 3 August* shows two dates. The 3D clock and tick on the Figma cards read as rewards (`assets.md`: metallic 3D for rewards only).

**Consequence.** Departs from the shipped app, which shows processing in orange (*Payment is under processing…*); engineers follow the spec, not the old orange. Early payout's *On its way* Tag becomes `info`. `bgInfoSubtle` and `textInfoStrong` are still the token-0.20 proposals in `foundations/accessibility.md`; this decision is a reason to land them. In Figma *Payment revamp* → *Monthly Payout*, 1.02 *Sent*, its sheet and 1.12d are blue, and the three 3D images on 1.02 / 1.04 / 1.03 are the flat discs the sheets already used.

**Revisit if.** Field review shows blue read as a link or as "nothing is happening".

## 2026-11-13 — Current Figma is the visual law; the specs are proposals where they differ

**Decision.** How a screen looks is decided by the team's current Figma screens — *Expert (Sahil)* `KiQaNqLFaH1orma4Uf7hzU` and *Expert App (Rupam)* `cIAH24e13VZJu31OmiMWrj`, registered in `references/SCREENS.md` § *Current working files* — not by the component specs. Order of precedence becomes: the design lead's instruction → current Figma (look) → `principles/` (behaviour) → `tokens/` → `CLAUDE.md`. Every first drawing of a screen is an import of the nearest current frame, checked against its screenshot, with only the project's change made on it. *Kavach* is the on-screen name of the safety feature; *Shield* stays as a component name only.

**Why.** An audit on 2026-11-13 found all 45 component specs still *Proposed* and written almost entirely on 7–8 September as a reform of the app, while the design lead reviews work against the current Figma. The two disagree on frame (393 × 852 and a 20 margin, against 360 × 800 and 16), case (Title Case actions and caps labels, against sentence case), type (Bold and 10 px exist), surfaces (gradient heroes and soft shadows, against flat), icons (filled glyphs in discs, against Phosphor `regular`) and words (*Kavach*, *Login*, *Your Hotspot*). Screens drawn from the specs were rejected whole on 2026-10-12, 2026-10-13 and 2026-11-04 as not looking like the app. The rules that did work were held only in one machine's session notes; they are now `principles/CRAFT.md`.

**Consequence.** `CLAUDE.md` gains § *The visual law* and its hard rules on build order, tokens, icons, vocabulary and copy are rewritten; `AGENTS.md` is brought back in line. The build plan starts with a *From* map (screen → current frame → what changes) and lists region rows only for what is changed or new (`projects/_template/BUILD.md`, the `prd` skill). `foundations/content.md` § 2 applies to new strings only. The reading rule changes from *every spec, every time* to *the nearest frame, then the specs the change touches*. A departure in a spec's *What changes* table is a proposal and is not drawn unless the lead asks. This **overrides, without yet rewriting**: the 2026-09-07 *Phosphor Icons only* decision for icons that exist in a current frame; sentence case and the middle dot in `content.md`; the flat-surface rule in `DESIGN_TOKENS.md`; the 360 × 800 drawing baseline (it stays the device check, P8).

**Still to do.** Re-derive `tokens.json` from the Figma library with its names, adding what the screens use and the set lacks (gradients, shadows, `Small/10`, Bold, the caps label). Build a Paper library file of imported current frames that every project file is cloned from. Re-read each spec against the current files and mark it *matches* or *differs*. Apply *Kavach* to `shield-card.md` and `patterns/after-sos.md`.

**Revisit if.** The package ships a component whose look differs from Figma — then the package is what experts see and the lead decides which moves.

## 2026-12-11 — The persona is rewritten from field research; P10 · Nothing she taps can hurt her

**Decision.** `principles/PRINCIPLES.md` § *Who we design for* is rewritten from the design lead's research notes (a usability test of the learning flow, hood visits, training-centre visits; findings F1–F30, kept internally). Three lines the notes prove wrong are corrected in P1, P3 and P4. One principle is added: **P10 · Nothing she taps can hurt her**. Nothing else in the principles changes.

**Why.** The old persona described a more confident and more literate person than the one the research met. It said *she is not illiterate*; some experts cannot read, and many listen to the app with the phone at their ear and never look at it. It said explaining more is talking down to her; that is true of her work and false of the phone, where she is scared, does not explore and waits for a person. It said her screen is small; most phones are large, cracked and have weak speakers. And nothing in the nine principles answered the fear that sits behind most of the findings: fear of the wrong tap, and fear that speaking up brings a penalty.

**What was deliberately not made a rule** (the lead, 2026-12-11: the notes are to be empathised with, not turned into hard rules for the UI). That she looks at the middle of the screen, taps what lights up first, does not see a plain pink button as pressable, cannot tell pick-one from pick-many, and has stopped caring about red cards are in the persona as facts about her. Where an action sits, how soon a pointer appears and how loud a warning is stay judgement, screen by screen. The notes are one usability test and field observation; a law for every screen would over-read them and would fight the current screens.

**Consequence.** `CLAUDE.md`, `AGENTS.md` and `README.md` say ten principles. P1's *why*, P3's *why* and P4's audio rule are corrected: the screen never carries essential meaning with no audio path on any flow, and audio never carries meaning alone because speakers fail. The component acceptance checklist is unchanged. The safety incidents in the notes are not copied into this public repository.

**Revisit if.** A second round of research contradicts a line in the persona, or shows one of the facts left as judgement needs to become a rule.

## 2026-12-11 — The Master board is the first reference for every screen

**Decision.** *Expert App (Master)* `crIpLr3EAN0l6U9s7HerTj`, page *All flows* `24:2`, is where any work on a screen starts. The design lead built it for the founder as the one place that shows every current screen of the app, and said of it: "this is somewhat like the bible". It decides **which screens the app has and which version of each is the current one**. It is indexed row by row in `references/master/README.md` (29 rows, 201 screens, read 2026-12-11).

**Why.** Until now the current app was spread over six Figma files, and finding the current version of a screen meant knowing which file was newest for that stage. The 2026-11-13 decision named two working files as the visual law, but neither holds the whole app: signup, training, go live, tiers, referral and the rate card live elsewhere. The Master is the first file that has all of it in one order.

**Consequence.** `CLAUDE.md` § *The visual law*, § *Read before doing anything*, § *Before you draw a screen* and § *Figma* point at the Master first; `AGENTS.md` matches; `references/SCREENS.md` gains § *The Master*. The order of sources for a screen's look is now: the Master board → the working files (*Expert (Sahil)*, *Expert App (Rupam)*) for a screen the Master lacks or a newer version → the older files. The page *Sources (Not to refer)* is never read.

**Where the Master and a working file disagree.** The agent's reading, not yet the lead's ruling: the working files are where new work is drawn, so they can be ahead of the Master for a screen being redesigned (Check In, Job In Progress and the attendance sheets were, on 2026-11-30). The rule written into `CLAUDE.md` is therefore *say so in one line and ask*, in neither file's favour. If the lead rules that the Master always wins, or that it is updated the day a redesign is approved, change that sentence.

**Still to do.** The gaps listed in `references/master/README.md` § *Known gaps* (seven slots that are pictures, the 360 × 800 hood-change row, the second Go live page, the four-tab and five-tab Home). Import the Master's most used frames into the Paper *Current library*. Re-read the board when rows change.

**Revisit if.** The Master stops being kept up to date; then the working files are the law again and this entry is closed.

## 2026-11-25 — Never stuck: a coach mark at 10 s, then Saathi

**Decision.** Wherever the expert has to act to move on, the app helps the moment she stops. After 10 s with the next
action not taken, the **coach mark** appears at once: the screen dims, the action is lifted and highlighted, it
bounces and a finger taps it (for a yes / no choice both answers bounce and the finger moves between them). After 10 s
more, **Saathi** talks — the *Saathi final* player (`cIAH24e13VZJu31OmiMWrj` › *Saathi final*) ripples while Saathi asks,
aloud, to be tapped, with no words on screen (the lead, same day: *"no need to show text, keep it simple, make it ripple,
because she'll be talking"*); a tap on Saathi says the instruction again and shows the coach mark.
The first time she meets Saathi (TC-less training intro) she is told that a tap on Saathi helps whenever she is stuck,
and the first *Start Training* is coached at once. Recorded in `principles/PRINCIPLES.md` P2 § *Never stuck*.

**Why.** The design lead (2026-11-25): *"if its a next action or a cta, highlight and make the cta bounce and put a
finger, anywhere they are not able to go to the next step, help them … if we see a delay of like 10s … immediately
coach mark … and if there's no action, just encourage them to click on the mascot."* Experts in TC-less training stop
on a screen and wait for someone to show them; there is no trainer in the room.

**Consequence.** Overrides `foundations/motion.md` on two lines (no bounces; no idle animation) for the guidance ladder
only, and supersedes the TC-less project's earlier ladder (ring at 6 s, finger at 12 s, help screen). Asks of core:
`timeout.coachMark` 10000 and `timeout.saathiNudge` 10000 in `tokens.json`; a `motion.bounce` duration and easing; the
finger asset in `foundations/assets.md`; Saathi's fixed seat and *tap me* state in `components/coachmark.md` (or a new
`saathi.md`). Until they land, the TC-less Figma prototype carries the values as drawn.

**Revisit if.** Expert tests show 10 s is too soon (she was still reading or listening) or the bounce is read as an
error.
