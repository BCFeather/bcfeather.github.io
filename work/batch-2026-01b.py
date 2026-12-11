#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-01-05T20:00:00+08:00",
"slug": "a-bluefin-sells-for-five-hundred-and-ten-million-yen",
"name": "A bluefin sells for 510 million yen",
"title": "A bluefin sells for 510 million yen",
"cat": "World",
"description": "A 243-kilogram bluefin tuna sold for 510 million yen at the first auction of the year at Toyosu, the second highest price on record for the market's New Year sale.",
"body": """A 243-kilogram bluefin tuna caught off the coast of Oma in Aomori sold for 510 million yen at the first auction of the year at the Toyosu market, the second highest price recorded for the New Year sale. The bidding took twenty minutes, the buyer was the operator of a sushi chain, and the fish was cut and served at the flagship restaurant in Ginza the same afternoon.

The price is the one the industry reads as a signal. The New Year auction has been a ceremonial sale since the Tsukiji days, the record stands at 333 million yen in 2019, and the sums are paid for the publicity as much as for the meat. A single fish at half a billion yen is one that the chain will recoup in the coverage.

The stock is the part the price hides. The bluefin has been recovering under the quotas set by the regional fisheries body, the catch of the adult fish has been rising for six years, and the Japanese fleet has been allotted about half of the western stock. A record price is one that the scientists read against the landing data.

The market is the institution the trade runs through. Toyosu opened in 2018 on the reclaimed ground in Koto, it handles 1,600 tonnes of seafood a day, and the auction starts at five in the morning with the hand signals that the buyers have used for a century. A market of that size is one where the ceremonial sale is a small part of the volume and a large part of the meaning.

The catch is the one the boats have been making in a harder season. The fuel has been costing more, the crews have been shrinking, and the coastal towns have been losing the young men to the cities. A boat that lands a fish of that size is one whose captain will be in the newspapers for a week.

What the auction shows is the appetite that has not faded. The sushi has been the country's export cuisine for forty years, the chains have been opening in the American and the European cities, and the diners pay for the story as much as the slice. A fish sold at that price is one that the trade will be quoting until the next January.""",
},
{
"date": "2026-01-06T20:00:00+08:00",
"slug": "denmark-stops-delivering-letters-after-four-hundred-years",
"name": "Denmark stops delivering letters after 400 years",
"title": "Denmark stops delivering letters after 400 years",
"cat": "World",
"description": "Denmark's national post ended the delivery of letters on 1 January, closing a service that had run since 1624, and left the parcels to the private carriers that have taken most of the volume.",
"body": """Denmark's national post ended the delivery of ordinary letters on 1 January, and the service that had run since 1624 closed with the last collection on New Year's Eve. The mailboxes were removed in the weeks before, the sorting centres in the provinces were wound down, and the company kept only the parcels and the services for the public authorities.

The decline is the one the accounts describe. The letter volume has fallen by nine tenths since 2000, the digital post has replaced the bills and the official notices, and the carrier has been losing money on the delivery for a decade. A service with a tenth of its volume is one where the fixed costs are the whole question.

The politics is the part the closure turned on. The government allowed the change in 2025, the regulator accepted the argument that the universal service could not be funded, and the parties of the left objected that the elderly and the rural districts would be left out. A universal service is one that the state can require only while it pays for it.

The substitutes are the ones the households will use. The parcels go through the private carriers that have been taking the volume, the official letters go through the digital mailbox that every citizen has, and the small towns keep the collection points in the supermarkets. A country without the letter post is one where the post office becomes a counter in a shop.

The staff is the part the closure cost. About 1,500 positions went in the transition, the union negotiated the terms in the spring, and the sorting work moved to the parcel hubs in Copenhagen and Aarhus. A service that ends is one whose workforce is the last line of the balance sheet.

What the Danish case shows is the arithmetic the other posts will face. The German and the French operators have been cutting the deliveries to five days a week, the British service has been told to reduce the letters to alternate days, and the same decline is running everywhere. A country of six million is one where the first closure is the test for the larger ones.""",
},
{
"date": "2026-01-01T20:00:00+08:00",
"slug": "equatorial-guinea-moves-its-capital-inland",
"name": "Equatorial Guinea moves its capital inland",
"title": "Equatorial Guinea moves its capital inland",
"cat": "World",
"description": "Equatorial Guinea began the year with its capital at La Paz on the mainland, a move from the island city of Malabo that the government has been building towards for two decades.",
"body": """Equatorial Guinea began the year with its capital at La Paz in the mainland province of Wele-Nzas, and the move from the island city of Malabo closed a project the government has been building towards since 2004. The ministries relocated over the holidays, the new presidential palace was inaugurated in December, and the diplomatic missions were told to follow within the year.

The geography is the reason the move was made. Malabo sits on the island of Bioko, the mainland holds four fifths of the population, and the capital could be reached only by the flights and the ferries that the state subsidised. A capital on an island of 300,000 people is one that the other 1.3 million citizens reach at a cost.

The city itself is the part the money bought. La Paz has been laid out on the plan of a Chinese contractor, the ministries sit in the blocks along the boulevard, and the airport has been rebuilt for the wide-body aircraft. A capital built from the drawings is one where the state has paid for the symbolism in advance of the population.

The oil is the revenue the project was funded from. The country produces about 100,000 barrels a day, a fraction of the peak of 2004, and the output has been falling as the fields age. A state that built a capital on the oil is one whose budget will be tested by the price.

The politics is the part the move does not change. The president has held office since 1979, the opposition has been in exile, and the revenue has been concentrated in the families around the palace. A new capital is one where the buildings are new and the arrangement is old.

What the neighbours will read is the precedent. The African states have moved the capitals before, the Nigerian move to Abuja in 1991 being the largest, and the reason has usually been the same distance between the coast and the country. A capital inland is one where the state is choosing the interior over the port.""",
},
{
"date": "2026-01-14T20:00:00+08:00",
"slug": "carney-visits-beijing-and-restarts-the-economic-dialogue",
"name": "Carney visits Beijing and restarts the economic dialogue",
"title": "Carney visits Beijing and restarts the economic dialogue",
"cat": "World",
"description": "Prime Minister Mark Carney visited Beijing from 14 to 17 January and signed a joint statement that restarted the economic and financial dialogue and renewed the currency swap for a third term.",
"body": """Prime Minister Mark Carney visited Beijing from 14 to 17 January, and the joint statement issued at the end of the visit restarted the economic and financial strategic dialogue that had been suspended since 2018. The visit included the meeting with the premier, a business forum with the bankers and the energy executives, and the signature of the swap line extension.

The agenda is the one the two sides have been working on for a year. The statement lists the energy dialogue, the financial working group, the agriculture and the fisheries, and the law enforcement cooperation on the transnational crime. A visit that produces a list rather than a treaty is one where the two governments are testing the ground.

The swap is the technical item the markets watched. The line was first signed in 2011, renewed in 2014 and 2018, and the third extension keeps the access to the renminbi for the Canadian banks for five years. A swap line is one that the exporters use to settle the trade without the dollars.

The canola is the file the farmers will read. The tariffs on the Canadian seed were imposed in 2025, the provinces have been pressing for the settlement, and the statement mentions the agriculture without the figures. A trade dispute that runs through a single commodity is one where the politics in the prairies outweigh the volume.

The context is the one the visit ran against. The American tariffs have been the constraint on the Canadian industry, the province of Ontario has been the loudest on the Chinese competition in the car sector, and the federal government has been trying to keep the two files apart. A prime minister who goes to Beijing is one who has decided the trade is worth the alliance's irritation.

What the visit means for the relationship is the open question. The two countries had been close until the arrests of 2018, the exchange has been cold since, and the visit is the first prime ministerial trip in nine years. A joint statement is one that the officials will be measured against in the spring.""",
},
{
"date": "2026-01-19T20:00:00+08:00",
"slug": "takaichi-dissolves-the-lower-house-for-a-february-election",
"name": "Takaichi dissolves the lower house for a February election",
"title": "Takaichi dissolves the lower house for a February election",
"cat": "World",
"description": "Prime Minister Sanae Takaichi dissolved the lower house on 23 January and set the general election for 8 February, the shortest campaign in the postwar record.",
"body": """Prime Minister Sanae Takaichi announced the dissolution of the lower house on 19 January, the chamber was dissolved on the 23rd, and the general election was set for 8 February in the shortest campaign of the postwar period. The cabinet approved the schedule on the Friday, the parties opened the nominations the same week, and the official campaign began with the budget unfinished.

The timing is the one the prime minister chose on the strength of the polls. The support for the cabinet has been at the highest level of the decade, the opposition has been divided among three parties, and the leader who took office in the autumn has been the most popular in the surveys. A dissolution at the peak is one that the opposition calls the calculation and the government calls the mandate.

The candidates are the part the scandal touches. The party has fielded 284 candidates, 37 of them from the faction of the former prime minister that the funding inquiry has been examining, and the leadership has defended the selections as the local decisions. A campaign with the money scandal in the background is one where the districts will decide the cost.

The budget is the casualty of the timing. The draft for the next fiscal year was due in the spring, the dissolution stopped the committee work, and the spending will be run on the provisional budget until the new chamber sits. A caretaker budget is one that the ministries administer at the prior year's rate.

The issues are the ones the campaign will run on. The prices of the rice and the electricity have been the household complaint, the defence spending has been the fiscal argument, and the immigration has been the subject the opposition has tried to own. An election in the winter is one where the turnout in the snow country will set the result.

What the short campaign tests is the party system. The chamber elected in 2024 was the first without a single party majority in thirty years, the coalitions have been unstable, and the prime minister is asking for the clear mandate. A vote eight weeks after the dissolution is one that the analysts will be reading as the consolidation.""",
},
]

if __name__ == "__main__":
    run(POSTS)
