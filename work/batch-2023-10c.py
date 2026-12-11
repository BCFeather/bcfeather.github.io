#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

POSTS = [
{
 "date": "2023-10-22T22:00:00+08:00",
 "slug": "venezuelas-opposition-crowns-a-candidate-the-state-has-barred",
 "name": "委内瑞拉初选",
 "title": "Venezuela's opposition crowns a candidate the state has barred",
 "description": "Maria Corina Machado wins the primary by a margin that no rival can question, and the government that disqualified her in June now has to decide whether the election of next year can include her.",
 "cat": "world",
 "body": """Maria Corina Machado won the primary of the Venezuelan opposition on 22 October with about ninety-two per cent of the vote, and the result was the largest mandate that any candidate of the opposition has received since the elections of 2015.

The primary was held in the schools and in the plazas of the cities, and the commission that organised it said that more than six hundred thousand people had voted, and the queues in the neighbourhoods of Caracas lasted into the night.

The government had disqualified Machado in June on the charge of the corruption and of the support of the sanctions, and the comptroller barred her from the office for fifteen years, and the officials said that the primary was the exercise of a party that the law does not recognise.

She campaigned on the promise to end the control of the currency and to rebuild the oil industry and to bring back the migrants, and she spoke in the towns of the interior where the water and the electricity fail for the days, and the crowds followed the tour through the states.

The other candidates conceded the result in the same evening, and the parties that had backed the former governor of the state of Miranda signed the agreement to support the winner, and the commission said that the vote had been held without the violence of the past elections.

The government of President Nicolas Maduro said that the primary was the theatre of the empire and that the candidate was the instrument of the sanctions, and it accused the organisers of the fraud, and the prosecutors opened a case against the commission in the week that followed.

What the primary has done is to put the name of the candidate on the ballot of the election of 2024, and the officials of the government have said that the disqualification stands, and the talks that the Norwegian government had brokered in Barbados produced the agreement on the electoral conditions in the same month.

The agreement that the two sides signed in Barbados promised the observers of the European Union and the international missions, and the government accepted the terms and then said that the sanctions must be lifted before the vote, and the opposition said that the candidate would run whether or not the ban is lifted."""
},
{
 "date": "2023-10-23T22:00:00+08:00",
 "slug": "turkey-sends-swedens-nato-bid-to-the-parliament",
 "name": "土耳其放行瑞典",
 "title": "Turkey sends Sweden's NATO bid to the parliament",
 "description": "Erdogan forwards the protocol that he had held for a year, and the vote in the chamber comes only after the promises on the fighters and on the Kurdish groups, and the delay has already reshaped the alliance.",
 "cat": "world",
 "body": """President Recep Tayyip Erdogan signed the protocol for Sweden's accession to the alliance on 23 October and sent it to the parliament, and the step ended the delay of more than a year that had held the application of the Nordic country since May 2022.

The Turkish government had linked the ratification to the requests of its own, and it asked Sweden to act against the Kurdish groups that it calls the terrorists and to lift the arms embargo that the parliament had imposed after the operation of 2019.

The officials in Ankara also wanted the fighter aircraft that the American government had withheld, and the American administration said that the sale of the F-16 would proceed with the approval of the Congress, and the members of the Senate had said that they would not agree while the protocol stayed in the drawer.

Sweden changed the laws of the counter-terrorism in the autumn and the government said that the pledges of the summit in Vilnius had been met, and the prime minister of the country said that the ratification was the last step and that the alliance would be complete in the winter.

The parliament debated the protocol in the commission of the foreign affairs for the weeks that followed, and the vote came in January, and the president signed the law that the chamber had passed, and Hungary followed with its own ratification in February.

The delay had the cost that the alliance counted. The military planners had written the plans of the north without the Swedish territory and the airfields, and the exercises of the Baltic had proceeded with the forces that the two countries had already integrated, and the officials said that the accession would add the ships and the aircraft and the recruits.

What the process has shown is the leverage that a single member holds in the alliance that decides by consensus, and the Swedish government said that the delay had been the price of the admission, and the Finnish government that joined in April said that the two countries had planned to enter together."""
},
{
 "date": "2023-10-26T22:00:00+08:00",
 "slug": "bankman-fried-tells-the-jury-that-he-made-mistakes",
 "name": "SBF出庭",
 "title": "Bankman-Fried tells the jury that he made mistakes",
 "description": "The founder of the collapsed exchange takes the stand in his own defence and says that he never stole the money, and the prosecutors answer with the documents of the loans and the spending of the customer deposits.",
 "cat": "business",
 "body": """Sam Bankman-Fried took the stand in his own defence on 26 October in the federal court in Manhattan, and the founder of the exchange that collapsed in November 2022 told the jury that he had made the mistakes of the management and that he had not stolen the money of the customers.

The prosecutors had built the case on the testimony of the three executives who had pleaded guilty, and they said that the deposits of the customers had been moved to the trading firm that he owned and had paid for the loans and the investments and the political donations.

Bankman-Fried said that he had believed the funds were the ones that the firm could use and that he had not known the scale of the deficit, and he blamed the lawyers and the lieutenants who had written the documents that the government produced, and he said that he had been the founder who had lost the track of the balance.

The cross-examination was the part that the courtroom waited for, and the prosecutor asked about the messages that he had sent to the colleagues, and the notes that he had written in the autumn of 2022, and the answers were the ones that the judge described as the memory that had changed.

The trial had lasted a month, and the witnesses included the executives of the hedge funds that had lent to the group and the employees who had seen the transfers, and the defence called the character witnesses and the professors who had worked with him.

The jury convicted him on the seven counts on 2 November after five hours of the deliberation, and the judge set the sentencing for the spring, and the lawyers said that the appeal would follow, and the exchange said that it would cooperate with the receivers.

What the trial has shown is the anatomy of the fraud that the bankruptcy examiners described in the report of the spring, and the documents that the prosecutors produced traced the money from the deposits to the loans and to the purchases of the property, and the case has become the test of the custody that the industry promised."""
},
{
 "date": "2023-10-27T22:00:00+08:00",
 "slug": "the-general-assembly-calls-for-a-truce-in-gaza",
 "name": "联大呼吁停火",
 "title": "The General Assembly calls for a truce in Gaza",
 "description": "A Jordanian resolution wins a hundred and twenty votes and the chamber that the veto cannot silence asks for the humanitarian truce, while the amendment that would have named Hamas fails.",
 "cat": "world",
 "body": """The General Assembly adopted the resolution that Jordan had drafted on 27 October, and a hundred and twenty members voted for the text that asks for the immediate humanitarian truce and for the access of the aid to the strip, and fourteen voted against and forty-five abstained.

The text also asks for the release of the hostages and for the protection of the civilians and for the respect of the law of the war, and it does not name the attack of 7 October or the organisation that carried it out, and the Israeli delegation said that the chamber had passed a resolution that did not condemn the murders.

Canada proposed the amendment that would have added the condemnation of the attack, and the amendment failed with eighty-eight votes against fifty-five, and the European members split on the question and the delegations of the south voted for the text of the Arab group.

The assembly met after the council failed twice to agree, and the veto of the American delegation on the eighteenth had left the chamber unable to speak, and the resolution of the assembly carries the political weight and not the force of the law.

The Israeli government said that the truce would be the licence for the organisation to regroup, and it said that the war would continue until the hostages were returned and the threat was removed, and the American delegation voted against the text.

The Arab ministers had travelled to the capitals of the permanent members in the week before the vote, and the ministers of the Gulf said that the resolution was the minimum that the chamber could do, and the aid agencies said that the truce was the condition for the convoys to reach the north.

What the vote has shown is the isolation of the two governments that voted against the text, and the officials of the United Nations said that the assembly had spoken for the majority of the members, and the debate has continued in the weeks that followed."""
},
{
 "date": "2023-10-28T22:00:00+08:00",
 "slug": "matthew-perry-is-found-dead-at-fifty-four",
 "name": "马修·派瑞去世",
 "title": "Matthew Perry is found dead at fifty-four",
 "description": "The actor who played Chandler Bing is found unresponsive in the water at his home in Los Angeles, and the tributes come from the cast and from the people who read his book about the addiction.",
 "cat": "culture",
 "body": """Matthew Perry was found dead at his home in the district of Pacific Palisades in Los Angeles on 28 October, and the actor who had played Chandler Bing in the comedy of the nineties was fifty-four.

The emergency services said that the man had been found unresponsive in the water of the hot tub, and the police said that the death was not the result of a crime, and the coroner opened the examination that would give the cause in the weeks that followed.

The cast of the series that had made him famous published the joint statement, and the five actors said that they were the family that the show had made, and the studios and the networks that broadcast the series changed the schedules of the evening.

Perry had written the memoir in 2022 about the addiction that had run through the years of the series, and he said in the interviews that he had spent the half of the filming in the treatment, and the book sold the millions of the copies.

The tributes came from the comedians who had worked with him and from the people who had followed the story of the recovery, and the fans left the flowers at the gate of the house, and the foundation that he had set up for the people who cannot pay for the treatment received the donations in the following week.

The show had run for the ten seasons from 1994 to 2004, and the reunion of 2021 had brought the cast together, and Perry said then that the years of the series were the happiest and the hardest of his life.

What the death has done is to reopen the argument about the cost of the fame that the comedy carried, and the doctors who treat the addiction said that the case was the one that the book described, and the family asked for the donations to the foundation in the place of the flowers."""
},
{
 "date": "2023-10-31T22:00:00+08:00",
 "slug": "israel-strikes-the-jabalia-camp-and-the-toll-rises",
 "name": "贾巴利亚空袭",
 "title": "Israel strikes the Jabalia camp and the toll rises",
 "description": "A strike on the densest camp of the strip kills a Hamas commander and dozens of the civilians, and the crater becomes the image that the argument about the proportionality of the war turns on.",
 "cat": "world",
 "body": """The Israeli air force struck the camp of Jabalia on 31 October, and the army said that the target was the commander of the brigade of the organisation who had planned the attack of 7 October, and the health ministry of the strip said that more than a hundred people had been killed and that the number was rising.

The camp is the largest of the eight that the agency of the United Nations runs, and it had the population of the refugees who had arrived in 1948 and of the families that had grown in the generations since then, and the buildings were the low blocks that the density had filled.

The army said that the strike had destroyed the tunnels that the commander had used and that the structure above them had collapsed, and the spokesman said that the civilians had been warned and that the organisation was the one that had kept them in the place.

The images of the crater were the ones that the agencies published in the following days, and the rescue workers dug with the hands and with the excavators that the fuel shortage had stopped, and the wounded were carried to the hospital of Kamal Adwan that the strikes had damaged the week before.

The government of Israel said that the strike was the example of the war that the organisation had forced on the city, and the officials of the United Nations said that the camp was the place where the proportionality of the campaign would be judged, and the secretary general said that the civilians were paying the price.

The strike came in the week when the ground operation had entered the north of the strip, and the army had surrounded the city and had opened the corridor for the evacuation to the south, and the families that stayed in the camp said that the road was the one that the strikes had cut.

What the strike has done is to put the question of the proportionality at the centre of the legal argument, and the prosecutors of the international court have said that they are collecting the evidence, and the officials of the aid agencies said that the camp had received the displaced families from the north in the same week."""
},
]
batch.run(POSTS)
