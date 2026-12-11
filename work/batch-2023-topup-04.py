#!/usr/bin/env python3
import sys
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
from batch import run

POSTS = [
{
 "date": "2023-10-04T19:45:00+08:00",
 "slug": "a-nobel-for-the-dots-that-colour-screens-and-label-cells",
 "title": "A Nobel for the quantum dots that colour screens and label cells",
 "cat": "science",
 "description": "Moungi Bawendi, Louis Brus and Alexei Ekimov shared the chemistry prize for crystals a few nanometres wide whose colour depends on their size.",
 "body": """The Royal Swedish Academy of Sciences awarded the Nobel Prize in Chemistry on 4 October to Moungi Bawendi of the Massachusetts Institute of Technology, Louis Brus of Columbia University and Alexei Ekimov of Nanocrystals Technology, for the discovery and synthesis of quantum dots. The prize was eleven million Swedish kronor, and the citation said the three had given the world colour at the nanoscale.

A quantum dot is a crystal of semiconductor a few nanometres across. When it is smaller than the wavelength of the electron inside it, the electron stops behaving like a free particle and starts behaving like a particle in a box, and its energy levels become discrete. The smaller the box, the higher the energy of the light the dot absorbs and emits. A dot of cadmium selenide five nanometres wide glows red, and the same material at two nanometres glows blue.

Ekimov found the effect by accident. In 1981, working at the Ioffe Institute in Leningrad, he made copper chloride crystals in glass and saw that the colour of the glass changed with the size of the crystals and not with their composition. Brus, at Bell Labs in New Jersey, worked out the theory in 1983 and then made colloidal dots that floated in a liquid, which made them easy to handle. Bawendi, in 1993, found the method that made them useful.

That method is called hot injection. A solvent is heated to 300 degrees, the precursors are injected into it, and the crystals nucleate in a burst and then grow at a controlled rate, which produces dots that are all the same size and therefore all the same colour. The paper describing it has been cited tens of thousands of times, and it is the reason quantum dots left the laboratory and went into products.

Those products are on the screens in most living rooms. A quantum dot television uses the dots as a colour converter, a blue light behind the panel excites dots that emit pure red and green, and the result is a wider gamut than a white backlight can produce. The dots also label cells in fluorescence microscopy, they are being tested in solar cells and in infrared detectors, and they are in the running for a generation of displays that needs no backlight at all.

Bawendi was asleep when the call came at about half past two in the morning, and he said afterwards that he had not believed it. He described the prize as a recognition of a field that had been unfashionable when he entered it, and he said his group had spent the 1990s trying to make dots that were good enough to be useful. Brus said he had been working on the theory for forty years and had never expected the call. Ekimov, who is 78, said he had given up on it long ago.

The dots have a problem that the prize does not solve. The best of them contain cadmium, which is toxic, and the European Union has been moving to restrict it, which is why the industry has spent a decade looking for indium phosphide and perovskite alternatives. The physics that the three men uncovered is settled. The chemistry that would make it harmless is the work of the next thirty years."""
},
{
 "date": "2023-10-06T18:20:00+08:00",
 "slug": "a-nobel-for-a-woman-held-in-evin-prison",
 "title": "A Nobel for a woman held in Evin prison",
 "cat": "world",
 "description": "Narges Mohammadi, serving a sentence in Tehran, won the peace prize for her reporting on women in Iranian prisons and for a movement that the state calls a foreign plot.",
 "body": """The Norwegian Nobel Committee awarded the peace prize on 6 October to Narges Mohammadi, a 51 year old Iranian human rights activist who was at that moment in Evin prison in Tehran, for her fight against the oppression of women in Iran and for the promotion of human rights and freedom for all. The committee said the prize was also a recognition of the movement that took the slogan woman, life, freedom onto the streets after the death of Mahsa Amini.

Mohammadi has been arrested thirteen times and convicted five, and the sentences add up to 31 years in prison and 154 lashes. She trained as a physicist and worked as a journalist, and she was employed by the Defenders of Human Rights Center, the organisation founded by Shirin Ebadi, the laureate of 2003. Her offences have included spreading propaganda, acting against national security and, in the most recent case, publishing a book.

Berit Reiss-Andersen, the chair of the committee, said the prize was meant to support her and the thousands of people who demonstrated after Amini died in custody in September 2022. The committee has awarded the prize to a prisoner before. Aung San Suu Kyi received it in 1991 while under house arrest, and Carl von Ossietzky received it in 1936 in a German camp. In each case the prize was a statement about the jailer as much as about the prisoner.

Her family lives in exile. Her husband, Taghi Rahmani, a journalist, left Iran in 2012 and lives in Paris with their twins, Ali and Kiana, who were born in 2007. She has refused to leave, and she has said in interviews conducted from prison that leaving would mean abandoning the women she writes about. Her book, White Torture, is a collection of testimony from women in Iranian prisons, and it was published in Germany in 2022.

Iran's foreign ministry called the award a political act and said the committee had been used by the enemies of the Iranian nation. The state news agency did not report the prize for several hours, and the broadcasters that would once have covered her have been closed or taken over. The journalists who would have written about her are, in several cases, in the same wing of Evin.

The prize is worth about one million dollars, and the committee said the money would go to her work. It also puts a name to a movement that the Iranian state has tried to describe as a foreign plot. The demonstrations after Amini died were led by schoolgirls and by women who took off their headscarves in the street, and the answer of the state was a campaign of arrests, of executions and of a law that tightened the dress code.

The ceremony in Oslo in December will take place without her, as the ceremony for Suu Kyi did, and her children will accept the medal. The committee said it had spoken to her through intermediaries and that she had asked for the prize to be dedicated to the protesters. The last line of her statement, read out by her family, was a sentence about the women of Iran and about the men who would have to learn to stand beside them."""
},
]
run(POSTS)
