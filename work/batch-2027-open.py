#!/usr/bin/env python3
import sys
sys.path.insert(0, "work")
from w2023 import run

POSTS = [
{"date": "2027-01-01T00:20:00+08:00", "slug": "europes-fuel-market-opens-its-auction-year",
 "title": "Europe's fuel carbon market opens its auction year",
 "description": "Allowances for buildings and road transport go on sale from January, a year before any supplier must surrender one, at 130 per cent of a cap of 1,036,288,784.",
 "cat": "economy", "body": """Europe's second carbon market enters its auction phase this month, twelve months before a single allowance has to be surrendered. Fuel suppliers rather than drivers or households carry the obligation, and about 11,400 of them have held an emissions permit since January 2025. Selling permits before anyone needs them is the design rather than a slip in the timetable, since the revenue is meant to pay for the transition it prices. The first year tests whether a market can find a price for a fuel that nobody is yet obliged to cover.

The cap for 2027 is 1,036,288,784 allowances, set by Commission Decision (EU) 2024/2951 from the average emissions of fuel combustion between 2016 and 2018. Auction volumes for the year run at 130 per cent of that figure, with the extra 30 per cent borrowed from the auctions scheduled for 2030 to 2032 under Delegated Regulation (EU) 2026/787. Frontloading liquidity this way is meant to stop a thin market from clearing at a silly price in its first months. A cap that falls by 5.1 per cent a year and by 5.38 per cent from 2028 carries the reductions the scheme was built for.

Price is the part the legislator tried to fence, and the fence is a trigger rather than a ceiling. Under Article 30h(2), an average price above 45 euros in 2020 money for two consecutive months releases 20 million allowances from the market stability reserve, and that provision lapses at the end of 2029. The Commission's impact assessment puts a tonne at 48 euros as 13 cents on a litre of diesel, which is the figure a supplier passes to a forecourt. Nobody has yet watched that pass-through happen across a whole continent.

The compliance date slipped a year to the start of 2028 under Regulation (EU) 2026/667, adopted once the 2040 target was written into the climate law, and the auction year stayed where it was. That sequencing follows the money, since the Social Climate Fund draws on auction revenue and is meant to reach households before the invoice does. The fund is sized at 86.7 billion euros for 2026 to 2032, a quarter of it co-financed by member states, and the postponement caps it at 54.6 billion with 4 billion available across 2026 and 2027.

Two limits are worth naming. The reserve release is a valve that opens after a price has already run for two months, so a spike is cushioned rather than prevented. National schemes keep running alongside it, and Germany's fuel trading system holds its own corridor of 55 to 65 euros for 2027 under a law the Bundestag passed in October, which leaves a supplier facing two prices on the same litre. Pass-through reporting begins only in 2029, for the emissions year 2028.

Settled this month are the calendar and the cap, both published and testable. Unsettled is the price, which no impact assessment can supply, and the appetite of a market whose participants must buy without yet having to surrender. A carbon market that nobody is forced to settle is a market in expectation, and expectation is what an auction year exists to price."""},
]

if __name__ == "__main__":
    run(POSTS)
