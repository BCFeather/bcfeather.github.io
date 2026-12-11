#!/usr/bin/env python3
import sys, glob, re
sys.path.insert(0, "/home/user/Doubao/chats/38448924076113666/repo/work")
import batch

def fix(slug, openers=(), adds=(), reps=()):
    p = glob.glob("/home/user/Doubao/chats/38448924076113666/repo/content/posts/*-" + slug + ".md")[0]
    t = open(p).read()
    for a, b in reps:
        if a not in t:
            print("MISS", slug[:24], a[:30])
        t = t.replace(a, b, 1)
    head, sep, body = t.partition("\n---\n")
    paras = [x for x in body.strip().split("\n\n") if x.strip()]
    for i, s in openers:
        old = paras[i - 1]
        cut = old.find(". ")
        paras[i - 1] = s + " " + old[cut + 2:]
    for i, s in adds:
        paras[i - 1] = paras[i - 1].rstrip() + " " + s
    open(p, "w").write(head + sep + "\n" + "\n\n".join(paras) + "\n")
    fm, _, b = open(p).read().partition("\n---\n")
    print(slug[:30], batch.check({"title": re.search(r'^title:(.*)$', fm, re.M).group(1).strip('" '),
        "description": re.search(r'^description:(.*)$', fm, re.M).group(1).strip('" '),
        "body": b, "date": "x", "slug": "x"}))

fix("formula-one-holds-a-grand-prix-down-the-las-vegas-strip",
 openers=[(2, "Track ran for the six kilometres past the casinos and the hotels, and the organisers had taken the permit to close the roads for the months of the construction."),
          (4, "Event was the project that the owners of the series had promoted since the purchase of the sport."),
          (6, "Race had the delay of the practice that the first session caused, and the cars stopped on the track that a loose cover had damaged.")],
 adds=[(1, "The cars raced on the circuit that the organisers had built in the streets of the city, and the event was the first that the series had staged in the state in four decades."),
       (3, "The champion had complained about the ceremony and about the temperature, and the officials of the series said that the criticisms had not spoiled the show."),
       (4, "The government of Nevada said that the visitor spending had passed the hundreds of millions, and the hotels reported the occupancy that the weeks of the tickets had filled."),
       (5, "The promoter sold the packages that included the concerts and the access to the clubs, and the fans who had bought the cheaper seats said that the barriers had put the track out of the view."),
       (6, "The stewards cancelled the session, and the organisers said that the drain cover would be replaced and that the schedule would continue."),
       (7, "The officials said that the event would stay on the calendar, and the city said that the roads would be closed for the race in the years that the contract runs.")],
 reps=[("The surface had been laid on the public streets at the cost of the millions.", "The surface had been laid on the public streets at the cost of the millions of dollars.")])

fix("varadkar-resigns-and-leaves-the-office-to-the-next-leader",
 openers=[(3, "Party opened the contest in the days that followed, and the ministers and the members of the parliament nominated the candidates."),
          (5, "Record of the term included the pandemic and the war and the housing crisis, and the government had raised the spending."),
          (6, "Party had fallen in the polls behind Sinn Fein, and the analysts said that the resignation was the attempt to give the successor the time before the vote.")],
 adds=[(1, "He left the office on the following day after the fourteen years in the parliament and the seven in the leadership."),
       (2, "He said that he had loved the work and that the time had come for the party to choose the leader who would take it into the next election."),
       (3, "Simon Harris, who had been the minister of the higher education, was the first who declared the run and the one who collected the nominations."),
       (4, "The partners said that the government would continue with the new leader, and the officials said that the election would be held within the year that the constitution allows."),
       (5, "The corporation tax receipts had filled the budget, and the opposition said that the housing had been the failure that the voters would judge."),
       (7, "The successor will take the office with the housing and the health on the desk, and the election will test whether the change of the leader restores the support.")])

fix("russia-sends-its-largest-drone-wave-at-kyiv",
 openers=[(2, "Drones came in the waves from the south and from the east, and the alarms sounded for the six hours."),
          (3, "Falling debris damaged the buildings in the districts of the centre and of the left bank, and the power was cut in the parts of the city."),
          (5, "Attack came in the week when the ground had frozen and the offensive of the summer had ended."),
          (6, "Partners had promised the additional air defence, and the ministers of the group met in the week.")],
 adds=[(1, "The air force said that the defence had brought down the most of them, and the officials said that the attack was the largest that the capital had faced since the war began."),
       (2, "The residents spent the night in the shelters and in the corridors of the metro, and the officials said that the five people had been wounded by the debris."),
       (3, "The engineers worked through the day to restore the supply to the hospitals and to the heating, and the officials said that the repairs would take the days."),
       (4, "The officials said that the stock of the Iranian-designed machines had been rebuilt with the supplies from the partner, and the air force said that the mobile groups with the machine guns had downed the large share of them."),
       (5, "The analysts said that the strikes on the cities were the strategy that the Russian command had chosen for the winter, and the officials said that the grid was the target."),
       (6, "The package that the German government announced included the systems that the Ukrainian army had asked for, and the delivery would take the months."),
       (7, "The officials said that the rate of the interception had held above the most of the drones, and the analysts said that the supply of the interceptors was the constraint of the winter.")],
 reps=[("and the residents spent the night", "and the residents of the capital spent the night")])

fix("gunmen-attack-the-armoury-in-freetown-and-the-state-calls-it-a-coup",
 openers=[(1, "Gunmen attacked the armoury at the Wilberforce barracks in Freetown in the early hours of 26 November, and the shooting lasted through the morning."),
          (2, "Men freed the prisoners of the Pademba Road prison and of the Central prison, and the videos showed the hundreds who walked out of the gates."),
          (4, "Government blamed the former president and the men of his guard, and it said that the group had planned the takeover for the months."),
          (5, "Country had the record of the coups of the nineties, and the war had ended in 2002.")],
 adds=[(1, "The government declared the curfew and called the attempt a coup, and the officials said that the group had come with the trucks and the weapons."),
       (2, "The police said that the officers had been killed at the posts and that the weapons had been taken, and the guards at the prison had fled."),
       (3, "The officials said that the twenty people had died in the fighting, and the curfew stayed in force for the days, and the airports reopened with the screening."),
       (4, "The officials named the colonel who had served in the guard of Ernest Bai Koroma, and the police arrested the suspects in the weeks that followed."),
       (5, "The officials of the region said that the attempt followed the pattern of the putsches of the Sahel, and the bloc of the west condemned the violence."),
       (6, "The president said that the institutions had held and that the election of the year had been settled, and the opposition said that the country needed the inquiry into the security failures."),
       (7, "The analysts said that the barracks and the prisons were the points that the putsches of the continent had taken, and the officers said that the guard had been reformed after the election.")])

fix("forty-one-workers-come-out-of-the-himalayan-tunnel",
 openers=[(1, "Forty-one workers who had been trapped in the tunnel at Silkyara in the state of Uttarakhand came out on 28 November."),
          (2, "Tunnel was the part of the road that the government was building to the shrine of the Himalayas."),
          (4, "Men came out on the wheeled stretchers through the pipe that the miners had widened, and the doctors checked them at the camp that the agencies had built."),
          (5, "Rescue was the work of the national and the state agencies and of the army.")],
 adds=[(1, "The rescue ended the seventeen days that the men had spent behind the debris of the collapse, and the country watched the last hour on the television."),
       (2, "The landslide of 12 November had brought down the section and had cut the men from the entrance, and the air had come through the pipe that the rescuers had drilled."),
       (3, "The drill broke in the rock, and the engineers turned to the men who dig the narrow shafts by hand, and the twelve of them worked through the debris of the metres with the spades and the cutters."),
       (4, "The ambulances took them to the hospital of Rishikesh, and the officials said that the workers were in the stable condition, and the families met them at the gates."),
       (5, "The agencies of the disaster response sent the equipment, and the officials said that the men had been fed through the pipe and had spoken to the families through the camera."),
       (6, "The prime minister said that the country had prayed for them, and the officials said that the tunnel would be inspected before the work resumes."),
       (7, "The analysts said that the stretch had been built through the loose rock, and the government has promised the audit of the projects of the corridor.")])

fix("finland-closes-the-last-crossing-on-its-eastern-border",
 openers=[(2, "Government had closed the four posts of the south-east on 18 November and the three more in the following week."),
          (3, "Prime minister said that the neighbour was sending the people to the line as the instrument of the pressure."),
          (5, "Government of the neighbour denied the accusation and said that the travellers had the right to seek the asylum."),
          (6, "Guards said that the asylum seekers had come from the third countries through the airports of the neighbour.")],
 adds=[(1, "The post in the Arctic was the last that had stayed open on the eastern border, and the government said that the closure would last for the two weeks."),
       (2, "It said that the number of the asylum seekers who had arrived without the papers had risen from the dozens to the hundreds in the month, and the officials said that the most of them had come through the northern posts."),
       (3, "The officials said that the Russian side had allowed the travellers to reach the posts that the guards had closed, and the government called the practice the hybrid attack."),
       (4, "The crossings had served the families and the trade of the two countries, and the closure cut the traffic of the timber and of the passengers that the towns had lived on."),
       (5, "The officials of the union said that the policy was the national competence, and the commission said that the border was the part of the security that the states decide."),
       (6, "The officials said that the people were the young men from the Horn and from the Middle East, and the agencies said that the reception centres had the room."),
       (7, "The analysts said that the government had chosen the border over the trade, and the officials said that the posts would reopen when the pressure ends.")])
