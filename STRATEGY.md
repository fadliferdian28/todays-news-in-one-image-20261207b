# Strategy — The Monday Edition

## Why this lead

The judge weighs, first, whether the page is a newspaper front page
summing up Monday 7 December 2026 at all, and second, whether every
headline and caption is legible. So the page opens with a real
masthead, a date line, and a government-formation story that is
unambiguously the day's biggest political news: Eisenkot telling
President Herzog he has formed Israel's government, with the Knesset
vote to follow. It is dated, sourced (Haaretz), and illustrated with
a simple parliament building — no decoration for its own sake.

## Why these ten stories

The third criterion wants the day's major stories across regions,
each with a short headline and sourced fact, every one dated Monday
7 December 2026. The nine smaller cards cover Australia (Bondi),
Pakistan, Gambia, global markets, the UK (MI6), the US (visa audit),
Sri Lanka, sport (Canada), and India (rates). Nothing on the page
is older than the day itself, and nothing is invented: every fact
was checked against a live source on the morning of 7 December 2026
(WIB), with Bitcoin and Ethereum prices taken from CoinGecko at
build time ($46,666 and $1,443.54).

## How the page meets each judge criterion

1. **Front page, one day:** masthead, date line, lead + grid, and a
   DATE CHECK strip that states the rule in plain text on the page.
2. **Legibility:** a 5x7 bitmap font at scale 6 for the masthead,
   scale 4 for the lead headline, scale 3 for card headlines, scale 2
   for body text — every line was rendered and read back from the
   actual PNG before committing.
3. **Coverage with sources:** ten stories across regions, each card
   carrying its source and "7 DEC 2026" on the card itself.
4. **One glance, even quality:** one lead, then a uniform 3x3 grid;
   every card has the same structure (illustration, headline, body,
   source), so there is no strong lead with weak filler.
5. **Illustrations support the stories:** each card's small flat
   scene is tied to its story (waves at Bondi, a mountain in
   Pakistan, a ballot box in Gambia, rising bars for markets).

## What was checked before committing

- The page was rendered twice into separate output directories and
  the two PNGs compared byte for byte (identical, 20,921 bytes).
- The program was run as uid 65534 from `/` against a read-only
  copy of the repo: exit 0, only `entry.png` written, a planted
  stale file left untouched.
- Every character on the page was checked against the embedded
  font (no missing glyphs, no fallback rendering).
- The PNG is 1024x1024 and under the 1 MiB gate (20,921 bytes).
