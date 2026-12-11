#!/usr/bin/env python3
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from batch import run

POSTS = [
{
"date": "2026-01-01T22:00:00+08:00",
"slug": "an-explosion-in-a-crans-montana-bar-kills-forty",
"name": "An explosion in a Crans-Montana bar kills forty",
"title": "An explosion in a Crans-Montana bar kills forty",
"cat": "World",
"description": "An explosion in a bar at the Swiss ski resort of Crans-Montana on New Year's Day killed at least forty people and injured a hundred more, and the canton opened an inquiry into the cause.",
"body": """An explosion in a bar at the Swiss ski resort of Crans-Montana on New Year's Day killed at least forty people and injured about a hundred more, and the canton of Valais opened an inquiry into the cause before the rescue had finished. The blast came in the early hours when the bar was full for the holiday, the roof of the building came down on the ground floor, and the crews from Sion and Sierre reached the village within half an hour.

The building is the part the inquiry will look at first. The bar occupied the basement of a chalet on the main street of the resort, the gas installation served the kitchen and the heating, and the premises had been inspected under the cantonal rules that the communes administer. A basement full of people above a gas line is the arrangement that the fire services have been warning about in the alpine towns.

The resort is the one the season depends on. Crans-Montana sits above the Rhone valley and draws the skiers from Geneva and from the European cities, the season had opened with good snow, and the village was at its fullest for the New Year week. A disaster at the peak of the season is one that the tourism economy of the canton will be counting for years.

The Swiss system is the frame the response ran in. The cantonal police took the command, the air rescue flew the seriously burned to the hospitals in Lausanne and Bern, and the identification of the dead went through the forensic institute over three days. A small country with the regional hospitals is one where the surge capacity is measured in hours rather than days.

The federal file is the one the inquiry will produce. The gas installations fall under the cantonal codes, the pressure vessels under the federal inspectorate, and the insurance for the premises under the private policies that the operators hold. A blast of that size is one where the three regulators will be asked to explain the same building.

What the village faces next is the winter that continues. The street was closed for the investigation, the hotels kept the guests who had booked for the week, and the canton promised the reconstruction fund for the families. A resort that loses forty people on the first day of the year is one whose season will be remembered for the funerals rather than the snow.""",
},
{
"date": "2026-01-01T22:00:00+08:00",
"slug": "bulgaria-joins-the-euro-as-the-twenty-first-member",
"name": "Bulgaria joins the euro as the twenty-first member",
"title": "Bulgaria joins the euro as the twenty-first member",
"cat": "World",
"description": "Bulgaria adopted the euro on 1 January and became the twenty-first member of the currency union, after a convergence programme that the Commission had judged complete in the summer.",
"body": """Bulgaria adopted the euro on 1 January and became the twenty-first member of the currency union, and the lev ceased to be legal tender after a month of dual circulation. The conversion rate was fixed at the level the lev had held since 2020, the banks ran the exchange for the retailers without a fee, and the salaries and the pensions were converted in the December payroll.

The preparation is the part the country has been running for a decade. The lev was pegged to the euro since 1999, the convergence criteria were met in the inflation and the debt, and the Commission's reports in the summer found the legal framework aligned. A state that has pegged its currency for a generation is one where the adoption is the formal step rather than the economic one.

The politics is the part that the adoption has been contested by. The president had been the loudest opponent, the parties of the right argued the prices would rise, and the government that signed the treaty has lost the support since the election. A currency change is the file that the opposition can campaign on whatever the economics say.

The prices are the ones the households will watch. The retailers were required to display the dual prices for a year, the rounding rules were set by the ministry, and the experience of the countries that joined in the 2000s has been the reference. A conversion at a round rate is one where the restaurants round up and the supermarkets round down.

The economy is the constraint the membership arrives with. The country is the poorest in the union by the output per head, the wages have been rising with the labour shortage, and the budget has been the smallest in the bloc relative to the output. A member of the currency union without the fiscal capacity is one where the transfers are the buffer.

What the adoption does to the region is the part the neighbours will read. The euro has been spreading into the western Balkans through the unilateral adoptions and the pegs, the Croatian entry of 2023 was the precedent, and the Bulgarian banks are owned by the euro-area groups. A twenty-first member is one where the currency's frontier has moved to the Black Sea.""",
},
{
"date": "2026-01-01T22:00:00+08:00",
"slug": "mamdani-is-sworn-in-as-mayor-of-new-york",
"name": "Mamdani is sworn in as mayor of New York",
"title": "Mamdani is sworn in as mayor of New York",
"cat": "World",
"description": "Zohran Mamdani was sworn in as mayor of New York on 1 January, the first Muslim and the first mayor of Ugandan-Indian descent to hold the office, and he takes over a city with a budget gap and a rent crisis.",
"body": """Zohran Mamdani was sworn in as mayor of New York on 1 January, and he is the first Muslim and the first mayor of Ugandan-Indian descent to hold the office. The ceremony was held at a public site rather than the private one the last mayors used, the crowd stood in the cold, and the oath was administered on a copy of the constitution that the campaign had carried.

The campaign was the one that the primary produced. The mayor won the nomination against the establishment of his own party, he campaigned on the fare-free buses and the rent freeze, and the coalition that elected him was made of the tenants' groups and the young voters. A mayor who wins on the rents is one whose first budget is written in the housing committee.

The budget is the constraint he inherits. The city's gap has been estimated in the billions, the state has been cutting the aid, and the federal funds that the last administration promised have been delayed. A new mayor who promised the spending is one whose first task is to explain the arithmetic to the council.

The police is the second file. The commissioner was appointed in the transition, the force has been under the consent decree of the federal court, and the campaign promised the diversion of the funds from the overtime to the mental health teams. A city of eight million is one where the police budget is the largest line and the most political one.

The state is the counterweight the office works against. The governor has the control of the transit and the housing programmes, the legislature has been divided, and the mayor's tax proposals need the approval in Albany. A mayor with a mandate and a neighbour in the statehouse is one whose programme will be negotiated before it is announced.

What the election says about the city is the part the country will read. New York has been the laboratory for the national politics since the 1930s, the turnout in the primary was the highest in decades, and the coalition that elected the mayor has been copied by the campaigns elsewhere. A mayor elected on the rents is one that the national party will be studying for the next cycle.""",
},
{
"date": "2026-01-01T22:00:00+08:00",
"slug": "buffett-steps-down-at-berkshire-and-abels-day-begins",
"name": "Buffett steps down at Berkshire and Abel's day begins",
"title": "Buffett steps down at Berkshire and Abel's day begins",
"cat": "World",
"description": "Warren Buffett stepped down as chairman and chief executive of Berkshire Hathaway on 1 January after sixty years, and Greg Abel took over a conglomerate whose cash pile has been the market's puzzle.",
"body": """Warren Buffett stepped down as chairman and chief executive of Berkshire Hathaway on 1 January, and Greg Abel, the executive who has run the non-insurance businesses since 2018, took over both roles. The succession had been announced two years earlier, the annual letter was the last the founder wrote, and the shareholders' meeting in the spring will be the first without him at the microphone.

The company is the one the founder built as a portfolio rather than a firm. Berkshire owns the railways, the utilities and the insurers, it holds the stakes in the listed companies, and it has been sitting on a cash reserve that has been above three hundred billion dollars. A conglomerate of that shape is one where the capital allocation is the whole job.

The successor is the one the board chose from inside. Abel ran the energy and the industrial units, he was the candidate the founder named in 2021, and the vice chairman who has run the insurance will stay in the role. An inside succession is one that the market was told about early enough to price.

The cash is the question the new chief inherits. The reserve has been earning the interest at the short rates, the buybacks have been slowed, and the acquisitions have been the ones the founder refused to overpay for. A seat at the top of a company with three hundred billion in cash is one where the pressure is to deploy rather than to hold.

The market is the part the transition will be tested by. The shares have been trading at the premium to the book that the founder's reputation supported, the analysts have been writing about the discount that follows the founders elsewhere, and the shareholders have been promised the dividend that has not been paid. A company that has never paid a dividend is one where the new chief inherits the argument.

What the departure marks is the end of an era in the American finance. The founder has been the investor the public could name, the letters have been the text that the schools taught, and the conglomerate model he defended has been out of fashion for twenty years. A retirement after sixty years is one where the model is being asked to prove itself without the man.""",
},
{
"date": "2026-01-03T22:00:00+08:00",
"slug": "american-forces-take-maduro-in-caracas",
"name": "American forces take Maduro in Caracas",
"title": "American forces take Maduro in Caracas",
"cat": "World",
"description": "American forces struck Caracas on 3 January and captured President Nicolás Maduro and his wife, and the captured leader was flown to New York to face the drug trafficking charges filed in 2020.",
"body": """American forces struck the Venezuelan capital on 3 January and captured President Nicolás Maduro and his wife, and the captured leader was flown to New York to face the charges the federal prosecutors filed in 2020. The operation was announced by the president in the evening, the defence ministry in Caracas described the city as a testing ground for new weapons, and the vice president took the oath two days later.

The indictment is the legal frame the case will run in. The charges of the drug trafficking and the narco-terrorism were filed against the president and the men around him, the reward had been posted for the information leading to the arrest, and the trial will be held in the court in Manhattan. A capture under an indictment is one that the administration will present as the enforcement rather than the war.

The method is the part the lawyers will argue. The forces struck the capital, the sovereignty of a state that the charter protects was breached, and the operation was justified under the right of the self-defence that the administration has been citing. A case built on a capture is one where the court will be asked about the means.

The government that remains is the one the transition depends on. The vice president who took the oath has been the negotiator with the opposition, the parties have been demanding a new election, and the armed forces have declared the loyalty to the constitution. A state whose leader is in a foreign court is one where the government's legitimacy is the contested question.

The oil is the part the market responded to. Venezuela holds the largest reserves in the world, the production has been a fraction of the 1990s level, and the licences that the treasury granted to the foreign companies have been the lever the sanctions used. A change of power in Caracas is one that the refiners on the Gulf coast will be reading in the contracts.

What the operation does to the hemisphere is the closing question. The neighbours have condemned the strike and the organisation of the American states has been divided, the Russian and the Cuban governments have called it an aggression, and the Chinese loans have been the reconstruction finance that the next government will need. A capture in the capital of a state is one that the region will be arguing about for a generation.""",
},
]

if __name__ == "__main__":
    run(POSTS)
