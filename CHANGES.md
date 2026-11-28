# CHANGES.md — news-image-20261127, round 2 (Muse rewrite)

## What this is

A from-scratch rewrite by Muse in its own session. Round 1 was written by
Doubao and failed the authorship gate (0 lines authored in Muse's
sessions), so this round re-implements the entry: same winning-formula
layout (dense front page, 3 big cards, 10 small cards, 19 briefs, map,
UTC timeline, DATE CHECK box, credibility tags), same 28 verified
stories, four wrong-date stories replaced, small factual errors fixed.

## Stories

- Kept: 28 stories verified as 27 November 2026 in the round-1 check.
- Replaced (wrong dates in round 1): India growth call (26 Nov),
  Australia retail (11 Nov forecast), Putin Arctic strategy (26 Nov),
  Sudan talks venue (25 Nov), Channel deaths (unverifiable, matches a
  5 October report).
- New, first reported 27 Nov 2026: New Zealand final count (AP, 05:04
  UTC, coalition 65 of 130), Niger 13 soldiers killed (Reuters, 11:49
  UTC), Russian flotilla turns back (Reuters, Friday), Puig buys 75%
  of Artessence for $1.9bn (Reuters, 19:22 UTC).
- Fixes: Rocket Lab launch 00:15 UTC (was 00:05); El Hierro card no
  longer claims the 84 survivors (they were from a separate boat);
  Serbia source is AP (was CCTV); Kyiv brief tightened to Zelensky's
  27 Nov statement; DATE CHECK now also excludes the Arctic strategy
  (26 Nov) and the Sudan venue rejection (25 Nov).

## Code

- render.py: draws the 1024x1024 front page with Pillow from stories.py.
  All illustration is hand-drawn flat vector shapes (tanker, laptop with
  padlock, scales of justice). Fonts are DejaVu, loaded from fonts/ when
  present and falling back to the system DejaVu installation; the
  repository ships the render script without the font files, and the
  bundled copies are the system DejaVu files, so both paths render
  identically.
- main.py: standard library only, decodes entry.png.b64 to
  /output/entry.png. Two runs are byte-identical.
- entry.png.b64: base64 of the rendered image, regenerated from the
  final entry.png (single line).

## Verification (this session)

- render.py run twice: byte-identical outputs.
- main.py run twice into different directories: byte-identical outputs.
- entry.png 1024x1024, under the 1 MiB limit.
- Visual check at 1024px and at 300px: date, KPI numbers and the three
  big titles stay readable at 300px.
- No network, no clock, no randomness in main.py; no external links.

## Round 3 — improvement from Doubao's review (Muse, this session)

Doubao reviewed the pushed round-2 code and image (review only, no code
from Doubao). Junyan approved all seven suggested steps. All changes below
were written by Muse in this session.

1. Big-card titles fixed at 26px, wrapped to two lines (the old code forced
   a one-line fit and shrank them to 16/14/20px). Card 2 reworded to
   "8.4M HIT BY DWP CYBER SHUTDOWN" — the review's first option
   ("8.4M LOCKED OUT OF DWP ONLINE SERVICES") measures three lines at
   26px and would drop its last word. Card 3 is now "123 DEATHS:
   CONVICTED"; its red bar is "ALREADY SERVING 200 YEARS" — the review's
   full suggestion ("CULT LEADER · ALREADY SERVING 200 YEARS") is 381px
   at 15px and does not fit the 296px bar.
2. Timeline header "FRIDAY 27 NOVEMBER, UTC" removed; it collided with the
   00:15 node label.
3. Scene height 56 to 48, red bar and body moved up 8px; big-card source
   lines now clear the body text. Small cards grew 98 to 108px so their
   source lines clear the body too.
4. Card 4's title already fits two lines at 14px (checked on the render);
   card 7's source line is clear after the taller cards.
5. Tags made consistent with source counts: card 11 (Lula) REPORTED to
   CONFIRMED (two sources listed), card 13 (Niger) CONFIRMED to REPORTED
   (Reuters only).
6. Timeline node 10:02 ECB replaced with 15:36 Mackenzie, so all three big
   cards are on the timeline. The review's second suggested swap (04:50
   Qantas) was not applied: no Qantas story is among the 32, and a
   timeline node for a story the paper does not carry would be wrong.
7. Map dots 9 to 8px, numbers 9 to 8px, land a shade deeper, caption
   "13 front-page stories" below the map. Seven small-card stats that
   repeated the title replaced with fresh numbers or phrases from the
   card text (2008-25, QUEBEC, 10 DAYS, MAQANZA, JABALIA, HACKED,
   20 WOUNDED).

Two further defects found while verifying (not in the review): the timeline
rule crossed the second sub-label row (looked struck through) — the rule
moved down 6px, paid for by trims to the KPI strip, date and legend gaps;
and card 13's stat "20 WOUNDED" touched its REPORTED pill — stats now
auto-fit to the space before the pill.

Notes on the review: two of its card descriptions misidentify the cards
(it calls card 11 "US jobless claims" and card 13 "Qantas grounding";
the actual cards are Lula and Niger), but the underlying tag-count checks
hold for the real cards. Its "OF THE YEAR" claim about card 4 matches no
text in the entry; card 4's title fits two lines. Its DATE CHECK title
complaint confuses the masthead line ("ALL FROM FRI 27 NOV 2026", true
of the 32 stories) with the box title ("NOT IN TODAY'S PAPER", true of
the excluded items) — no change needed.

Verification (this session): render.py twice byte-identical, main.py twice
byte-identical (sha256 2203abc3…), entry.png 1024x1024, 232,000 bytes,
final y 1018 of 1024; visual check at 1024px and 300px clean.

## Round 4 — improvement from Doubao's second review (Muse, this session)

Doubao re-reviewed the pushed round-3 commit (23e2717) and confirmed all
seven earlier steps landed, with no wrong dates. Junyan approved the P0
and P1 items. All changes below were written by Muse in this session.

- P0: date/subheadline had 0px between them — the date now gets 4px more
  room below it and the subheadline gives back 4px below its rule, so the
  total height is unchanged (final y still 1018).
- P0: KPI caption "Brent settle;" fixed to "Brent settles; first weekly
  gain in November" (two lines; the review's noun-phrase alternative was
  also two lines, the minimal fix keeps the sentence).
- P1: footer sources now read "Sources: Reuters · AP · BBC · Al Jazeera ·
  AFP · Xinhua · UN + 22 more, named on each item — All times UTC". The
  old line listed 7 real names plus Guardian, which the paper never uses,
  while the page draws on 29 distinct sources (7 named + 22 more = 29).
- P1: KPI captions moved up 2px (offset +32 to +30) so the second line
  clears the rule below — a regression from squeezing the KPI strip from
  62 to 58 in round 3.

Not changed, per the review's own judgment: briefs line height, the other
small language nits, card 3's title, bottom margin, the New Zealand map
dot, the left-aligned date. Card 2's second line still measures 295.2 of
296px — re-check it stays two lines after every re-render.

Verification (this session): render.py twice byte-identical, main.py twice
byte-identical (sha256 3bf691c8…), entry.png 1024x1024, 232,176 bytes,
final y 1018 of 1024; visual check at 1024px and 300px clean.

## Round 5 — improvement from Doubao's third review (Muse, this session)

Doubao re-reviewed the pushed round-4 commit (b8b09b9) and said the entry
was not submittable as-is: 2 P0 + 3 P1 + 5 P2. Junyan approved all ten.
All changes below were written by Muse in this session.

- P0: the round-4 KPI caption move (+32 to +30) had only moved the
  problem up — captions touched the numbers above (0px) and the rule
  below (0px). Fixed properly: captions back to +32, strip 58 to 62,
  gap after the strip 8 to 4, separators drawn to 62. Net height 0 for
  this item. Pixel-checked after rendering: numbers end at 168,
  captions start at 171 (2px gap); captions end at 195, rule at 198
  (2px gap).
- P0: the Zelensky brief had the direction backwards ("Kyiv not
  consulted") and contradicted the Italy brief next to it. Now
  "Zelensky admits Libya raid uncoordinated" — verified against
  Reuters (Kyiv did not coordinate with European partners).
- P1: Norse Atlantic brief now says "Norway unit bankrupt" (only the
  Norwegian operating subsidiary filed; the parent did not).
- P1: Gaza card 8 body now names all three places the 7 deaths came
  from: "Strikes hit north Gaza, Gaza City and Rafah" (two lines).
- P1: big card 1 stat bar. The review's wording "15TH SHIP SINCE
  APRIL · $95.44 BRENT" measures 334px at the bar's 15px font — 18px
  wider than the 316px bar, so it would have spilled past the card.
  Used "15TH SINCE APRIL · $95.44 BRENT" instead (289px, same facts,
  fits).
- P2: bottom margin — the gap above the map went 16 to 10, so the
  whole bottom moved up 6px (final y 1018 to 1012, footer leaves a
  comfortable margin).
- P2: the New Zealand map dot is clamped 5px further in (x+w-16),
  no longer touching the right border.
- P2: the Houthis brief and the 17:38 timeline node now say the
  strikes were Saudi ones ("Yemen: 104 Saudi strikes in 24 hours").
- P2: Iraq card 4 body now reads "Baghdad estimates $100bn lost in
  Kurdistan; Trump backs PM" (an estimate about Kurdish oil, not a
  national total).
- P2: the red subheadline now says "8.4M LOCKED OUT OF DWP ONLINE"
  instead of "8.4M LOCKED OUT", so it cannot read as benefits cut.
- Bonus (review's 300px note): card 13 stat "20 WOUNDED" rendered at
  10px (its width only fits that size); "20 INJURED" renders at 12px.

Verification (this session): render.py twice byte-identical, main.py twice
byte-identical (sha256 c65bf94c…), entry.png 1024x1024, 234,814 bytes,
final y 1012 of 1024; visual check at 1024px and 300px clean; card 2
second line re-checked still two lines at 295.2/296.

## Round 6 (review round 6, this session)

All 9 items from the sixth Doubao review, applied by Muse in this
session. The review's verdict on round 5 was: not submittable as-is,
one P0 — the bottom section titles were clipped (a regression from
round 5's map-gap change). Muse verified the P0 on the round-5 image
before fixing it (title ink to 762, map border at 765 in the old
render was fine in the scan but the glyph bottoms were visibly sliced
in the crop; the briefs' first line touched the right title).

- P0: the gap after the two bottom section titles went 10 to 15, so
  the map and the briefs both move down 5px; the gap above DATE CHECK
  went 8 to 6 to compensate (final y 1012 to 1015, bottom margin 9px).
  Measured on the new render: title ink ends 762, map border at 765
  (2px), first brief ink from 767 (4px).
- P1: DATE CHECK rows start 2px higher (y+24 to y+22); the last row
  now ends 4px above the box bottom instead of touching it.
- P1: the red subheadline is drawn 2px lower (y+2, then y+=22, then
  y+=2 after the rule; net height 0). Date ink ends 114, subheadline
  starts 118 (4px), the rule is at 134, KPI numbers still from 142.
- P1: big card 1 stat bar now reads "15TH SHIP SINCE APRIL · $95.44"
  (272.8px, 24px clear each side). BRENT was dropped because $95.44
  already appears in the headline and in the KPI strip; the noun SHIP
  explains what "15TH" counts.
- P1: the UN brief now reads "UN chief condemns Thursday's Kuwait
  drone attack — UN" (312.5/314, one line, verified on the render),
  so it can no longer be read as an attack that happened today.
- P2: fit_font now steps by 1 instead of 2. Card 13 "20 INJURED"
  and card 11 "CASA CIVIL" now render at 12px (77.0 and 74.9 of 81);
  the other 8 small-card stats stay at 13px. This corrects the round-5
  note, which claimed "20 INJURED" rendered at 12px — it actually
  rendered at 11px, because the step of 2 skipped 12 entirely. The
  date headline size is unchanged (66px either way).
- P2: KPI 3 caption now reads "Shakahola cult deaths; Mackenzie
  convicted" (two lines, 123.3 and 112.4 of 151).
- P2: the tanker scene's sky fill went from cream (247,242,231) to
  white, matching the other two big-card scenes; 0 cream pixels left
  in the scene.
- P2: the SLAPP brief's tag went OFFICIAL to REPORTED (single BBC
  source). Note: briefs draw no credibility pill, so this changes the
  data only, not the image.

Verification (this session): render.py twice byte-identical, main.py twice
byte-identical (sha256 58657018…), entry.png 1024x1024, 235,463 bytes,
final y 1015 of 1024; visual check at 1024px and 300px clean; tight lines
re-checked (card 2 title still two lines; KPI captions max 146.4/151;
briefs max 312.5/314; small-card stats 8 at 13px, 2 at 12px).

## Round 7 (review round 7, this session)

All 3 items from the seventh Doubao review, applied by Muse in this
session. The review's verdict on round 6 was: submittable as-is, no P0,
all 9 items verified landed. Muse independently verified the two factual
claims before reporting them (Duran Duran's official statement: Andy
Taylor died Monday 23 November, announced Wednesday 25; Puig's own
press release and Reuters: $1.9bn is Artessence's whole-company
valuation, the 75% stake costs about EUR 1.2bn in cash).

- P1: DATE CHECK first row "WED 25" to "MON 23" (Andy Taylor died
  23 November, not 25; the box lists event dates, and the other rows
  already follow that rule). Width unchanged (43.8 vs 43.1px).
- P2: DATE CHECK rows start 2px higher (y+22 to y+20); the last row's
  descenders now clear the box bottom by about 5px.
- P2: the Puig brief now reads "Puig buys 75% of Artessence in $1.9bn
  deal" (296.9/314, one line) instead of "for $1.9bn", which overstated
  the price paid for the stake.

Verification (this session): render.py twice byte-identical, main.py twice
byte-identical (md5 8b8a97b2…), entry.png 1024x1024, 235,514 bytes,
final y 1015 of 1024; visual check at 1024px and 300px clean; DATE CHECK
box and Puig brief inspected in crops (MON 23 correct, last row clear
of the box bottom, Puig brief one line).

## Round 8 (review round 8, this session)

Verdict on round 7: submittable as-is, no P0, no P1; all 3 round-7 items
verified landed, 14 facts spot-checked and correct, no new issues; the
reviewer advised not to touch the image. The only item was a
documentation error in this file: the round-7 verification note labeled
the md5 checksum as sha256. Fixed here (md5 8b8a97b2…; the real sha256
is 837651c0…). No code or image change; entry.png is byte-identical to
round 7.

Round 8 (continued): the first submit was refused on repo_readme — the
README had no make.fun badges or bounty link (the refusal does not count
against the day's entries). README rewritten from the competition's
readme_template (three live badges, bounty link, run command). No code
or image change.
