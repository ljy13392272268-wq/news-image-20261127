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
  padlock, scales of justice). Fonts are bundled in fonts/ (DejaVu
  Serif/Sans/Condensed) so re-renders are byte-stable.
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
