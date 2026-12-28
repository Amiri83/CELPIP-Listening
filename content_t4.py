# Task 4: News Item. One reader, one report of about 1.5 minutes, 5 written sentence completions. All places and people are invented.
# stem | correct | wrong ~ why it is a trap | wrong ~ why | wrong ~ why | evidence | explanation
TASK = 4
def N(id, title, V, text, qs, notes):
    return dict(id=id, title=title, intro="You will hear a news report.", A=V, B=None, an="Reporter", secs=[(text, qs)], notes=notes)
SETS = [
N("n1", "The bridge that sang", "af_sarah", """Residents of Port Halden are finally getting a good night's sleep, after engineers solved the mystery of the city's singing bridge.
The humming began in late September, shortly after new railings were installed along the Tamarack footbridge.
On windy nights, the sound could be heard as far as three kilometres away, and the city received more than four hundred complaints.
At first, officials blamed a nearby water pumping station, which was shut down for two days in October.
The noise continued.
It was a retired music teacher, Lorna Beckett, who pointed engineers in the right direction.
Beckett recognized the sound as a low B flat, and noticed that it rose slightly whenever the wind picked up.
She recorded it on eleven different nights, and sent the recordings to city hall.
City engineer Anil Dutta said the notes convinced his team that the thin metal bars in the railings were acting like the strings of a giant instrument.
Crews have now attached small rubber strips to every second bar, at a cost of nine thousand dollars.
Replacing the railings would have cost more than thirty times that amount.
Dutta said the repair has cut the sound by about ninety percent, although a faint hum may still be heard in a strong storm.
Not everyone is celebrating.
A local band had already recorded a song using the bridge as background music, and Beckett herself admits she will miss it.
The city has invited her to officially reopen the bridge on Sunday, by ringing a bell tuned, of course, to B flat.""",
["The noise began soon after|part of the bridge was replaced.|a pumping station was built nearby. ~ The station was already there. It was only blamed.|the city had several storms. ~ Wind made it louder, but it did not start it.|a band recorded a song there. ~ The band used the sound later.|shortly after new railings were installed|New railings were put on the bridge, and then the hum started.",
 "Shutting down the pumping station|made no difference to the sound.|reduced the noise for two days. ~ It was closed for two days, but the noise went on.|led to four hundred complaints. ~ People complained about the hum.|cost the city nine thousand dollars. ~ That was the price of the rubber strips.|The noise continued|The short sentence \"The noise continued\" tells you the first idea was wrong.",
 "Lorna Beckett helped the engineers by|giving them evidence she had collected.|repairing the railings herself. ~ Crews did the repair.|playing the same note on a bell. ~ She will ring a bell on Sunday, after the repair.|writing a song about the bridge. ~ A local band made the song.|She recorded it on eleven different nights|She sent her recordings to city hall. They were the evidence.",
 "The city decided to use rubber strips because they|were much cheaper than new railings.|would remove the sound completely. ~ A faint hum may stay in a strong storm.|could be attached in a single day. ~ The report does not say how long it took.|were suggested by a music teacher. ~ She named the sound, not the solution.|more than thirty times that amount|New railings would have cost over thirty times more.",
 "Beckett's feelings about the repair are|mixed.|completely positive. ~ She helped, but she will miss the sound.|angry. ~ Nobody in the report is angry about the repair.|unknown to the reporter. ~ The reporter says she will miss it.|Beckett herself admits she will miss it|She helped to stop the noise, but she will miss it."],
"""N What: bridge hums at night
N Where: Port Halden, footbridge
N When: Sept, after new railings #1
N 400+ complaints
N pump station off 2 days ✗ #2
N Beckett, music teacher: 11 recordings → city #3
N Dutta, engineer: bars = strings
N rubber strips $9,000 ★ new = 30x #4
N 90% quieter, not 100%
N Beckett will miss it #5
N reopens Sun"""),
N("n2", "A library without shelves", "am_michael", """The town of Easton Falls has opened what it calls a library of things, and there isn't a single book in it.
Instead, residents can borrow items such as ladders, sewing machines, camping stoves, and even a wedding tent.
The service is run from the basement of the old fire hall, which had been empty for six years.
It was started by two neighbours, Priti Shah and Glenn Ostrow, who discovered that they had each bought the same carpet cleaner in the same week.
Shah said that most people use a power drill for less than fifteen minutes in its entire life.
The town council turned down their first request for money in 2023, so the pair collected donated items in Ostrow's garage for a year to prove that people were interested.
By last spring, they had more than nine hundred members, and the council changed its mind.
Membership costs twenty-five dollars a year, and most items can be kept for a week.
Late items are charged at one dollar a day, but Ostrow said that so far, almost everything has come back on time, and often cleaner than when it left.
The most popular item is not a tool at all, but a machine for making popcorn, which is reserved until February.
Volunteers check and repair every item when it is returned.
Shah says the group now has more volunteers than it can use, but what it badly needs is storage space.
The service is open on Wednesday evenings and Saturday mornings.""",
["The library of things was created after two people|bought identical items.|found an empty building. ~ The fire hall came later.|lost their jobs at a library. ~ The report does not say this.|needed a tent for a wedding. ~ A wedding tent is only one of the items.|bought the same carpet cleaner in the same week|They both bought the same machine and saw that it was a waste.",
 "In 2023, the town council|refused to pay for the project.|gave the group a building. ~ The council helped only after last spring.|asked for a list of members. ~ The group had members later, but nobody asked for a list.|agreed to support the project. ~ It changed its mind later, not in 2023.|turned down their first request|\"Turned down\" means refused.",
 "The project was first run from|a private garage.|the basement of a fire hall. ~ That is where it is now.|the town library. ~ It has no connection with the town library.|a school gym. ~ This is not in the report.|in Ostrow's garage for a year|Now it is in the fire hall, but it started in Ostrow's garage.",
 "According to Ostrow, people who borrow items usually|return them in good condition.|pay the late charge. ~ He says almost everything comes back on time.|keep them for only a day. ~ They can keep them for a week.|ask for help with repairs. ~ Volunteers check the items after they come back.|often cleaner than when it left|Items come back on time, and sometimes cleaner.",
 "What the group needs most is|more room.|more volunteers. ~ It has more volunteers than it can use.|more popcorn machines. ~ The machine is popular, but this is not the main need.|more money from the council. ~ The report does not say this.|what it badly needs is storage space|The word \"but\" shows the real need: storage space."],
"""N What: library of things, no books
N Where: Easton Falls, old fire hall
N Who: Shah + Ostrow, same carpet cleaner #1
N 2023: council says no ✗ #2
N 1 yr in Ostrow's garage #3
N 900 members → council yes
N $25/yr, 1 week, late $1/day
N items back on time, clean #4
N popcorn machine till Feb
N volunteers OK, need SPACE #5
N Wed eve, Sat a.m."""),
N("n3", "The moose in the pool", "af_bella", """Firefighters in the town of Greyling had an unusual call on Monday morning, when a young moose was found standing in the shallow end of the community swimming pool.
The outdoor pool had been closed since Labour Day, but it had not yet been emptied for the winter.
Pool manager Denise Arsenault spotted the animal at about six fifteen, when she arrived to read the water meter.
She said that at first, she thought somebody had thrown a couch into the water.
Wildlife officers believe the moose came down from the hills in search of food, broke through a wooden fence, and slipped on the wet tiles.
Because the sides of the pool are steep, it had no way to climb out.
Officer Marc Tessier said that putting the animal to sleep was considered, but that it might have drowned.
Instead, the crew lowered the water and built a ramp out of gym mats and picnic tables.
Then, everybody backed away and waited.
It took nearly three hours, but at ten past ten, the moose walked calmly up the ramp, stopped to eat a flower bed, and returned to the forest.
It did not appear to be hurt.
The pool was slightly damaged, and the town expects repairs to cost about four thousand dollars.
Arsenault said that the work will be finished long before the pool reopens in May.
In the meantime, she has ordered a stronger fence, and a sign that says, No Diving, No Running, and No Moose.""",
["When the manager first saw the moose, she|mistook it for something else.|called the firefighters at once. ~ The call was made, but the report describes her first thought.|was reading the water meter. ~ She arrived to read it. She saw the moose first.|tried to scare it away. ~ Nobody tried to scare it.|she thought somebody had thrown a couch into the water|She thought it was a couch.",
 "The moose could not leave the pool because of|the shape of the pool.|a broken leg. ~ It was not hurt.|the wooden fence. ~ It had already broken the fence.|the depth of the water. ~ It stood in the shallow end.|the sides of the pool are steep|The sides were too steep to climb.",
 "The officers did not put the moose to sleep because|it could have died in the water.|it was too young. ~ It was young, but this was not the reason.|it was already calm. ~ It walked out calmly later.|they did not have the equipment. ~ The report does not say this.|it might have drowned|A sleeping animal could go under the water.",
 "The moose finally got out by|walking up something the crew had made.|swimming to the shallow end. ~ It was in the shallow end from the start.|climbing over some picnic tables. ~ The tables were part of the ramp.|being lifted by firefighters. ~ Everyone backed away.|walked calmly up the ramp|The crew built a ramp from mats and tables.",
 "The pool will|be repaired before it opens again.|open later than usual. ~ The work will be done long before May.|be emptied and closed for good. ~ It opens in May.|get a new set of tiles. ~ The report says only \"repairs\" and a stronger fence.|finished long before the pool reopens in May|Repairs will be done well before May."],
"""N What: moose in town pool
N Where: Greyling. When: Mon, 6:15
N Arsenault, manager: thought = couch #1
N looking for food, broke fence, slipped
N steep sides → can't get out #2
N Tessier: put to sleep ✗ may drown #3
N less water + ramp (mats, tables) ★ #4
N 3 hrs, out 10:10, not hurt
N repair $4,000, done before May #5
N new fence"""),
N("n4", "Free buses on hold", "am_adam", """Bus riders in the city of Carrow will have to keep paying their fares, at least for now.
City council voted last night to delay a plan that would have made all buses free, starting in January.
The vote was seven to four.
Supporters had argued that free buses would take cars off the road and help families with low incomes.
A trial on two routes last summer brought a forty percent increase in riders.
But a report released on Friday showed that most of those new riders had not left their cars at home.
Instead, they were people who would otherwise have walked or cycled.
The report also found that buses on the two routes were late nearly twice as often, because of the crowds.
Councillor Renata Kowal, who first proposed the plan, called the decision disappointing, but said that the numbers could not be ignored.
She voted for the delay.
Mayor Jim Ferrant said the city should buy more buses first, and talk about fares afterwards.
Eleven new buses have been ordered, but they are not expected until the fall.
In the meantime, council agreed to a smaller step.
From the first of February, anyone under eighteen will ride free, on every route, seven days a week.
Until now, that was only for children under twelve.
Council will look at the larger plan again next November.""",
["Last night, city council decided to|postpone making buses free.|cancel the free bus plan for good. ~ The plan is delayed. Council will look at it again.|make buses free from January. ~ That was the old plan.|raise the cost of a bus ticket. ~ Fares stay the same.|voted last night to delay a plan|\"Delay\" means postpone, not cancel.",
 "The report showed that most new riders on the trial routes|used to walk or cycle.|used to drive their cars. ~ Supporters hoped for this, but it did not happen.|had low incomes. ~ That was an argument, not a result.|were under the age of eighteen. ~ The age rule is a different part of the story.|would otherwise have walked or cycled|They were not drivers, so there were not fewer cars.",
 "During the trial, the buses were|less reliable.|less crowded. ~ They were more crowded.|more expensive to ride. ~ They were free.|used only by children. ~ This is not in the report.|late nearly twice as often|They were late more often because of the crowds.",
 "Councillor Kowal|voted against moving ahead with her own idea now.|tried to stop the delay. ~ She voted for it.|refused to believe the report. ~ She said the numbers could not be ignored.|wants to buy fewer buses. ~ The mayor talked about buses, and he wants more.|She voted for the delay|She proposed the plan, but she voted to delay it.",
 "Starting in February,|teenagers will not pay to ride.|only children under twelve will ride free. ~ That is the rule until now.|eleven new buses will arrive. ~ They are expected in the fall.|two routes will be free for everyone. ~ That was the trial last summer.|anyone under eighteen will ride free|The age goes from under 12 to under 18."],
"""N What: free buses delayed #1
N Where: Carrow. Vote 7–4
N Trial 2 routes: +40% riders
N but were walkers, cyclists, not drivers #2
N buses late 2x (crowds) #3
N Kowal: her plan, but voted delay #4
N Ferrant, mayor: buses first
N 11 new buses, fall
N Feb 1: under 18 free (was 12) #5
N again next Nov"""),
N("n5", "The lost ring", "af_nova", """A wedding ring that disappeared in a potato field more than thirty years ago is back on its owner's finger.
Marjorie Penner lost the ring in the fall of 1992, while helping with the harvest on her family's farm near Dunrobin Lake.
She and her husband searched for it for days, and even borrowed a metal detector, but found nothing except old nails.
Eventually, her husband bought her another one.
The farm was sold in 2010.
Last month, the new owner's daughter, nine-year-old Ruby Chan, was washing potatoes for dinner when she noticed that one of them had an odd shape.
The potato had grown right through the ring, and was wearing it like a belt.
Inside the ring were two sets of initials and a date.
Ruby's father wanted to post a photograph online, but Ruby had a different idea.
She took the ring to the oldest person she knew, the owner of the village post office.
He recognized the initials immediately.
Penner, who is now eighty-one, lives in a seniors' residence just twelve kilometres away.
She said she cried when she saw it, partly because the ring no longer fits.
It now hangs from a chain around her neck, beside the second ring.
Asked what she would like as a reward, Ruby said that she did not want any money.
She asked for Penner's recipe for potato soup.""",
["When the ring was lost, the couple|used special equipment to look for it.|decided not to look for it. ~ They searched for days.|bought a metal detector. ~ They borrowed one.|sold the farm soon after. ~ The farm was sold in 2010.|even borrowed a metal detector|A metal detector is special equipment. It was borrowed, not bought.",
 "Ruby found the ring while she was|preparing food.|helping with the harvest. ~ Penner was doing that in 1992.|digging in the field. ~ The potato was already in the kitchen.|playing with a potato. ~ She was washing potatoes for dinner.|was washing potatoes for dinner|Washing potatoes is preparing food.",
 "The owner of the ring was found with the help of|a post office owner.|a photograph on the internet. ~ That was the father's idea. They did not do it.|a metal detector. ~ That was in 1992.|the date inside the ring. ~ The man knew the initials.|He recognized the initials immediately|Ruby asked the oldest person she knew.",
 "Penner does not wear the ring on her finger because|it is the wrong size now.|it was damaged by the potato. ~ The potato grew through it, but it was not damaged.|she prefers the second ring. ~ She wears both on a chain.|she is afraid of losing it. ~ The report does not say this.|the ring no longer fits|The first sentence says \"back on its owner's finger\", but later we learn it no longer fits.",
 "As a reward, Ruby|asked for cooking instructions.|received some money. ~ She did not want money.|was given the second ring. ~ Penner keeps both rings.|had dinner with Penner. ~ She asked only for a recipe.|She asked for Penner's recipe|A recipe is cooking instructions."],
"""N What: lost ring found
N Penner lost it 1992, potato field
N looked days, borrowed detector ✗ #1
N farm sold 2010
N Ruby Chan, 9, washing potatoes #2
N ring around potato, initials + date
N online ✗ → post office man ★ #3
N Penner 81, lives 12 km away
N ring too small now → chain #4
N Ruby: no $, wants soup recipe #5"""),
N("n6", "Goats on the job", "am_fenrir", """The city of Lakemont has hired eighty new workers to clean up the hills above Highway Nine, and they are being paid in weeds.
The workers are goats.
They arrived on Tuesday from a farm in the Arden Valley, and will spend the next five weeks eating dry grass and bushes that could feed a wildfire.
Fire chief Colleen Marsh said that in past years, the city used crews with machines, but parts of the hillside are too steep, and one worker was injured there last summer.
She added that machines can also start fires, when a metal blade hits a rock.
The goats cost about the same as a human crew, but they do not need fuel, and they work seven days a week.
They are kept inside an electric fence that is moved every three days, and are watched around the clock by a herder, Tomas Rey, who sleeps in a trailer beside them.
Rey says that the goats are not the problem.
The problem is people.
On the first day, visitors fed the goats sandwiches, and two of the animals became ill.
The city is asking residents to watch from the road, and to keep dogs away from the fence.
If the project goes well, Marsh hopes to bring back twice as many goats next spring, before the grass has a chance to dry.
Neighbours seem to be in favour.
One of them said it was the first time that city workers had made her children laugh.""",
["The goats were brought to Lakemont to|lower the risk of fire.|save the city a lot of money. ~ They cost about the same.|entertain the neighbours. ~ Children laugh, but that is not the purpose.|replace grass along the highway. ~ They eat the grass.|that could feed a wildfire|Dry grass burns easily, so the goats eat it.",
 "One problem with using machines was that|some areas were dangerous for workers.|they were much more expensive. ~ The cost is about the same.|they could not work in the summer. ~ The report does not say this.|they damaged the highway. ~ A blade can hit a rock and start a fire.|one worker was injured there last summer|The hill is too steep, and a worker was hurt.",
 "The herder|stays near the goats at night.|moves the goats every day. ~ The fence is moved every three days.|owns a farm in the Arden Valley. ~ The goats come from there. We don't know who owns it.|visits the goats once a week. ~ He watches them around the clock.|sleeps in a trailer beside them|\"Around the clock\" means day and night.",
 "Two goats got sick because they|were given food by the public.|ate too many dry bushes. ~ That is their job.|were frightened by dogs. ~ Dogs should stay away, but this did not make them sick.|touched the electric fence. ~ The report does not say this.|visitors fed the goats sandwiches|People gave them sandwiches.",
 "Next year, the fire chief would like to|use more goats earlier in the year.|use the goats for ten weeks. ~ She wants twice as many goats, not twice the time.|go back to using machines. ~ She wants the goats back.|move the goats to another highway. ~ This is not in the report.|twice as many goats next spring|Two changes: more goats, and in spring."],
"""N What: 80 goats eat dry grass → less fire #1
N Where: Lakemont, Hwy 9 hills. 5 wks
N Marsh, fire chief: machines ✗ steep, 1 hurt #2
N machines can start fire
N same cost, 7 days/wk
N fence moves every 3 days
N Rey, herder, sleeps there #3
N people gave sandwiches → 2 sick #4
N watch from road, no dogs
N next spring 2x goats ★ #5"""),
N("n7", "A cooler for medicine", "af_aoede", """Three students at Wexley College have won a national prize for an invention that could keep medicine cold in places without electricity.
The device looks like an ordinary clay flowerpot.
It is actually two pots, one inside the other, with wet sand packed between them.
As the water in the sand dries, it pulls heat out of the inner pot, and keeps it at about eight degrees.
The basic idea is thousands of years old, and has long been used to store vegetables.
What the students added was a small sensor, powered by a battery the size of a coin, which sends a text message when the sand needs more water.
Team leader Hannah Osei said that the idea came from her grandmother, a nurse, who once had to throw away a month's supply of insulin after a power failure.
Each unit costs about nineteen dollars to make.
The judges praised the team for keeping the design simple.
Professor Ian Lund, who supervised the project, admitted that he had tried to talk the students into adding a solar panel.
They refused, and he now says that they were right, because every extra part is something that can break.
The prize is worth forty thousand dollars.
The students plan to spend it on testing two hundred of the coolers in northern communities this summer.
They have already turned down an offer from a company that wanted to buy the design.""",
["The students' device is based on|a very old method.|a new kind of battery. ~ The battery is small, but it is not the main idea.|a solar panel. ~ They refused to add one.|a type of refrigerator. ~ It does not use electricity to cool.|The basic idea is thousands of years old|The pot method is ancient. The sensor is new.",
 "The sensor tells people when to|add water.|change the battery. ~ The message is about the sand.|throw away the medicine. ~ That happened to the grandmother.|move the pot indoors. ~ This is not in the report.|when the sand needs more water|It sends a text when the sand gets dry.",
 "Hannah Osei was inspired by|something that happened to a relative.|her work as a nurse. ~ Her grandmother was the nurse.|a professor at her college. ~ The professor wanted a different design.|a visit to a northern community. ~ They will test it there this summer.|the idea came from her grandmother|Her grandmother lost medicine in a power failure.",
 "Professor Lund now believes that|the students made a good decision.|the design should have a solar panel. ~ That was his first opinion.|the device has too many parts. ~ He says extra parts can break, so simple is good.|the students should accept the offer. ~ The offer came from a company.|he now says that they were right|He changed his mind.",
 "The prize money will be used to|try out the invention.|start a company. ~ This is not in the report.|buy insulin for northern communities. ~ They will test coolers there.|pay for the students' studies. ~ This sounds normal, but it is not what they plan.|testing two hundred of the coolers|\"Try out\" means test."],
"""N What: clay pot keeps medicine cold
N Who: 3 students, Wexley College, prize
N 2 pots + wet sand, 8°
N idea = very old #1
N new: sensor → text "add water" #2
N Osei: grandmother nurse, lost insulin #3
N $19 each
N Lund, prof: wanted solar ✗ now agrees #4
N $40,000 → test 200 in north #5
N company offer ✗"""),
N("n8", "The town that moved its clock", "am_onyx", """For the past two weeks, people in the village of Sorrel Creek have been arriving late for everything, and it is not their fault.
The village clock, which stands on top of the old bank, was taken down on the third of the month to be cleaned.
In its place, workers put up a painted wooden copy, so that the tower would not look empty in tourists' photographs.
The hands on the copy were painted at ten past ten.
What nobody expected was how many people still depended on the real one.
The bakery opened late twice, a bus driver missed his break, and a visiting couple sat in the square for an hour, waiting for a restaurant to open.
Shop owner Agnes Doyle said that she has a phone and a watch, but that after forty years, her eyes simply go to the tower.
The village had planned to leave the clock off for three months.
After a crowded meeting on Thursday, it agreed to have the work done in stages, so that at least one of the four faces will be running at all times.
The first will go back up on Saturday.
The change will add about six thousand dollars to the cost, and most of that has already been raised by the bakery, which has been selling cookies shaped like clocks.
As for the wooden copy, it will not go to waste.
The village school has asked for it, to teach children to tell the time.""",
["The wooden clock was put up to|improve the look of the tower.|show the correct time. ~ The hands were only painted.|teach children to tell the time. ~ The school will use it later.|warn people about the repairs. ~ This is not in the report.|so that the tower would not look empty|It was for tourists' photographs.",
 "The wooden clock caused problems because it|always showed the same time.|was ten minutes slow. ~ It showed ten past ten. It was not slow.|was too small to read. ~ This is not in the report.|fell down twice. ~ The bakery opened late twice.|The hands on the copy were painted at ten past ten|Painted hands do not move.",
 "Agnes Doyle looks at the tower|out of habit.|because she has no watch. ~ She has a phone and a watch.|to see if her bus is coming. ~ The bus driver is another person.|when tourists ask her the time. ~ This is not in the report.|after forty years, her eyes simply go to the tower|She does it without thinking.",
 "After the meeting, the village decided to|repair one part of the clock at a time.|leave the clock off for three months. ~ That was the first plan.|cancel the cleaning. ~ The work will continue.|buy a new clock. ~ The old one is being cleaned.|have the work done in stages|\"In stages\" means step by step.",
 "Most of the extra cost will be covered by|the sale of cookies.|the village school. ~ The school gets the wooden copy.|the old bank. ~ The clock stands on the bank building.|a group of tourists. ~ Tourists only take photographs.|most of that has already been raised by the bakery|The bakery sold clock-shaped cookies."],
"""N What: village clock off, people late
N Where: Sorrel Creek, on old bank
N down on 3rd to clean
N wooden copy for photos #1
N painted 10:10, doesn't move #2
N bakery, bus driver late
N Doyle: has watch, but habit 40 yrs #3
N plan 3 months ✗ → in stages ★ #4
N 1 of 4 faces always on, Sat
N +$6,000, bakery cookies pay #5
N copy → school"""),
N("n9", "Night market returns", "af_kore", """After a two-year break, the Harbour Night Market will return to the city of Pell Bay this May, but not to the harbour.
Organizers announced yesterday that the popular event will move to the parking lot of the former Westgate Mall, about four kilometres from the water.
The market closed in 2024, after nearby residents complained about traffic, and a storm damaged the pier.
The pier has since been repaired, but the city decided to keep it for fishing boats.
Market director Oscar Lim said he was sad to lose the view, but that the new site has room for a hundred and sixty stalls, almost double the old number.
It also has two thousand parking spaces, and its own train station.
Food will still be the main attraction, but for the first time, a quarter of the stalls will be set aside for people selling things they have made themselves.
To keep prices low, no dish can cost more than twelve dollars.
Lim said that vendors were nervous about that rule until he offered to cut their rent.
The market will be open Fridays to Sundays, from five until eleven.
Entry used to be five dollars, but this year, it will be free before seven, in the hope of spreading out the crowds.
Applications for stalls open on Monday.
Lim advises people not to wait.
The last time, every space was gone in under an hour.""",
["The market will not return to the harbour because|the space is being used for something else.|the pier is still damaged. ~ It has been repaired.|the residents asked for a new mall. ~ Residents complained about traffic.|the director prefers a quieter place. ~ He was sad to lose the view.|the city decided to keep it for fishing boats|The pier is fixed, but it is for boats now.",
 "Compared with the old site, the new one|is much larger.|is closer to the water. ~ It is four kilometres away.|has a better view. ~ He is sad to lose the view.|is harder to reach by train. ~ It has its own station.|almost double the old number|There is room for 160 stalls.",
 "Something new this year is that|some stalls will sell handmade goods.|the market will sell food. ~ Food was always the main attraction.|all entry will be free. ~ It is free only before seven.|vendors will pay higher rent. ~ Their rent was cut.|for the first time, a quarter of the stalls|\"Things they have made themselves\" means handmade goods.",
 "The vendors accepted the price limit after|their costs were reduced.|the limit was raised to twelve dollars. ~ Twelve dollars is the limit. It was not raised.|the crowds became bigger. ~ The market has not opened yet.|they were given free parking. ~ Parking is for visitors.|until he offered to cut their rent|Lower rent made the rule acceptable.",
 "Lim suggests that people who want a stall should|apply quickly.|apply before seven o'clock. ~ Entry is free before seven.|wait until Monday to decide. ~ Applications open Monday, but he says do not wait.|visit the site first. ~ This is not in the report.|every space was gone in under an hour|Last time the stalls were taken very fast."],
"""N What: night market back in May
N Where: Pell Bay, old Westgate Mall ★ harbour ✗
N closed 2024: traffic, storm
N pier fixed, but for boats #1
N Lim: 160 stalls = 2x #2
N 2,000 parking, train
N new: 1/4 handmade #3
N max $12/dish, rent cut → OK #4
N Fri–Sun 5–11
N free before 7
N stalls: Mon, go fast (1 hr) #5"""),
N("n10", "The wrong statue", "am_eric", """For ninety-four years, a bronze statue in the centre of Aldergate has honoured the town's founder, Captain Edmund Rowe.
This week, the town learned that it shows somebody else.
The discovery was made by Sofia Marchetti, a history student who was writing a paper about old uniforms.
She noticed that the man in the statue is wearing the buttons of a railway company, not the navy.
After six weeks of searching through letters, she found the answer.
The artist, who lived in another country, had been sent the wrong photograph.
The man in the statue is Harold Pim, a train conductor, who never set foot in Aldergate.
A letter shows that the mistake was noticed in 1931, only days after the statue arrived.
But the town had already spent its money, and the mayor of the time asked everyone to say nothing.
The current mayor, Beatrice Yung, said that she laughed for ten minutes when she heard.
Some residents would like the statue removed, but Yung does not agree.
She says that Pim has watched over the town for longer than Rowe ever did.
The statue will stay where it is, and a new sign will tell the whole story.
The town has also tracked down Pim's great-granddaughter, who lives in Scotland.
She has been invited to unveil the sign in June.
She told Mayor Yung that her family always said Harold would end up somewhere important.""",
["Sofia Marchetti became suspicious because of|a detail on the clothing.|a letter from the artist. ~ She read letters later.|a photograph of the captain. ~ The photograph was the cause of the mistake.|a paper about the town's founder. ~ Her paper was about old uniforms.|wearing the buttons of a railway company|The buttons were wrong for a navy captain.",
 "The mistake happened because|the artist received the wrong picture.|the artist disliked the captain. ~ This is not in the report.|the letters were lost for years. ~ The letters helped to find the answer.|two men had the same name. ~ Their names are Rowe and Pim.|had been sent the wrong photograph|The artist worked from a photo of another man.",
 "In 1931, the town's leaders|kept the error a secret.|did not know about the error. ~ They saw it days after the statue arrived.|asked the artist for a new statue. ~ They had no money left.|told the residents the truth. ~ The mayor asked people to say nothing.|asked everyone to say nothing|They knew, but they hid it.",
 "Mayor Yung believes that the statue should|remain in the town centre.|be sent to Scotland. ~ Pim's relative lives there.|be replaced with one of Rowe. ~ She does not agree with removing it.|be moved to a railway station. ~ This is not in the report.|The statue will stay where it is|A new sign will explain the story.",
 "In June, a relative of Harold Pim will|take part in a ceremony.|move to Aldergate. ~ She is invited for the event.|write a book about him. ~ This is not in the report.|pay for a new sign. ~ She will unveil it, not pay for it.|invited to unveil the sign|To unveil a sign is to show it for the first time, at a ceremony."],
"""N What: statue shows wrong man
N Where: Aldergate, 94 yrs
N should be Capt. Rowe, is Pim (train)
N Marchetti, student: railway buttons #1
N artist got wrong photo #2
N 1931: town knew, mayor said keep quiet #3
N Mayor Yung: laughed, keep it ★ #4
N new sign, whole story
N Pim's great-granddaughter, June, unveils #5"""),
N("n11", "Lunch by drone", "af_heart", """Students at Pine Ridge Secondary School may be the first in the country to have their lunch delivered by air.
Since the start of the month, a small drone has been carrying meals across the Nechako Inlet to the school, which sits on an island with only two hundred residents.
Until now, the food came by ferry.
But the ferry is cancelled about thirty days a year because of rough water, and on those days, the school had nothing to offer but crackers and soup.
The drone can fly in stronger winds, and makes the trip in six minutes.
It carries up to twelve meals at a time, so on a normal day, it makes four flights.
The project is led by Yvette Lamarche, a former pilot, who said the hardest part was not the wind, but the seagulls.
During the first week, birds attacked the drone twice, and one lunch was lost.
Her team solved the problem by painting a pair of large eyes on top.
Principal Dan Whitford said that the kitchen staff on the mainland were worried about losing their jobs, but that more students are now eating school lunches, and a new cook has been hired.
The trial will run until the end of June, and is being paid for by a phone company.
After that, the school will have to find its own money.
If it does, Lamarche says that the next step will not be food at all, but medicine for the island's clinic.""",
["The school started using a drone because|the ferry was not always able to run.|the ferry was too expensive. ~ The cost of the ferry is not mentioned.|the ferry had been sold. ~ It still runs, except on bad days.|the food arrived cold. ~ This is not in the report.|the ferry is cancelled about thirty days a year|Rough water stops the ferry.",
 "According to Lamarche, the greatest difficulty was|attacks by birds.|strong wind. ~ She says \"not the wind\".|the weight of the meals. ~ It carries twelve meals with no problem.|teaching students to fly. ~ She is the pilot. Students do not fly it.|not the wind, but the seagulls|\"Not A, but B\": the answer is B.",
 "The team solved this problem by|changing the drone's appearance.|flying at a different time. ~ This is not in the report.|using a faster drone. ~ Six minutes is the normal time.|carrying fewer meals. ~ It still carries up to twelve.|painting a pair of large eyes on top|Painted eyes scare the birds.",
 "The kitchen on the mainland|now has more staff.|has lost several workers. ~ They were worried, but it did not happen.|will close in June. ~ The trial ends in June.|has moved to the island. ~ The food still crosses the water.|a new cook has been hired|More students eat lunch, so they needed another cook.",
 "If the project continues, the drone will|be used to carry medicine.|be paid for by a phone company. ~ The company pays only until June.|carry more than twelve meals. ~ This is not in the report.|bring food to the clinic. ~ \"Not food at all, but medicine.\"|medicine for the island's clinic|The next step is medicine."],
"""N What: drone brings school lunch
N Where: Pine Ridge school, island
N ferry stops 30 days/yr #1
N drone 6 min, 12 meals, 4x/day
N Lamarche, ex-pilot: birds = problem #2
N painted eyes ★ #3
N Whitford, principal: more eat, new cook #4
N till end June, phone co. pays
N then: medicine for clinic #5"""),
N("n12", "Coins in the wall", "am_liam", """A plumber working in a century-old house in Brackley got more than he expected on Wednesday, when he opened a wall and a stream of silver coins poured onto the floor.
Luis Arroyo had been called to fix a leaking pipe.
He counted more than eleven hundred coins, most of them from the 1920s, packed into cloth bags that had rotted away.
Arroyo called the homeowner, Janet Pruitt, right away, although he was alone in the house at the time.
Pruitt, a retired nurse, said that she had hired him only because her usual plumber was on vacation.
The coins are thought to have belonged to the first owner, a shopkeeper named Silas Crane.
Local historian May Tran said that Crane lost his savings when a bank failed, and never trusted banks again.
An expert from the city museum has valued the coins at about sixty-five thousand dollars.
By law, they belong to Pruitt.
She has decided to give a third of the money to Arroyo, and to use the rest to repair the roof.
She has also donated twenty of the coins to the museum.
Arroyo, who has two children in college, said that he almost turned the job down because it was so small.
He has not sent her a bill for the pipe.
Pruitt says that she now looks at every wall in the house differently, but she has promised her daughter not to touch them until spring.""",
["Arroyo was in the house to|do a small repair.|look for hidden coins. ~ He found them by surprise.|paint an old wall. ~ He opened the wall to reach a pipe.|repair the roof. ~ Pruitt will fix the roof with the money.|called to fix a leaking pipe|A leaking pipe is a small job.",
 "The report suggests that Arroyo|behaved honestly.|kept some of the coins. ~ He called the owner right away.|knew the first owner. ~ The first owner lived a century ago.|was Pruitt's usual plumber. ~ The usual plumber was on vacation.|although he was alone in the house at the time|Nobody was watching, but he called her at once.",
 "Silas Crane probably hid the coins because he|did not trust banks.|had stolen them from a shop. ~ He was a shopkeeper.|wanted to avoid paying tax. ~ This is not in the report.|was afraid of a fire. ~ This is not in the report.|never trusted banks again|He lost his savings when a bank failed.",
 "Pruitt plans to spend most of the money on|her house.|the city museum. ~ The museum gets twenty coins.|her daughter's education. ~ Arroyo has children in college.|a long vacation. ~ The other plumber was on vacation.|use the rest to repair the roof|One third goes to Arroyo. Two thirds go to the roof.",
 "For the next few months, Pruitt will|leave the walls alone.|open the other walls. ~ She promised not to.|look for a new plumber. ~ This is not in the report.|live with her daughter. ~ She only made her a promise.|not to touch them until spring|She wants to look, but she promised to wait."],
"""N What: 1,100 silver coins in wall
N Where: Brackley, old house, Wed
N Arroyo, plumber: small pipe job #1
N alone, but called owner at once #2
N owner Pruitt, retired nurse
N Crane, 1st owner: bank failed → no banks #3
N worth $65,000
N 1/3 Arroyo, rest → roof #4
N 20 coins → museum
N no walls till spring #5"""),
N("n13", "The quiet hour", "af_jessica", """Supermarkets across the province are turning down the lights, and turning off the music, for one hour a week.
The so-called quiet hour began at a single store in Harrow Point, where manager Keith Ballard noticed that one family always came in ten minutes before closing.
He learned that their son, who has autism, found the noise and bright lights painful.
Ballard decided to try something different on Tuesday evenings.
During the hour, the music is off, there are no announcements, and staff stop filling the shelves.
Even the beeping of the cash registers is turned down.
He expected perhaps a dozen families.
Instead, sales on Tuesday evenings have risen by almost a fifth.
Ballard said that many of the customers are older people, nurses coming off a long shift, or simply people with a headache.
Head office, which had not been told about the experiment, found out from a newspaper.
Rather than ending it, the company has now asked all sixty-three of its stores to take part, beginning on the first of March.
Not everything has gone smoothly.
Some customers complained that it was hard to read price tags in the low light, so the lights are now dimmed by half, rather than two-thirds.
Professor Alice Renn, who studies public spaces, says that the idea works because it costs nothing, and nobody has to explain why they are there.
Two banks and a cinema have already asked Ballard for advice.""",
["Ballard got the idea from|a family who shopped at his store.|a newspaper article. ~ Head office read about it in a newspaper.|a professor who studies public spaces. ~ She commented on it later.|a store in another province. ~ It began at his own store.|one family always came in ten minutes before closing|He asked himself why they came so late.",
 "The number of people who use the quiet hour is|higher than expected.|limited to a dozen families. ~ That is what he expected.|falling every week. ~ Sales have gone up.|highest among children. ~ Many are older people and nurses.|He expected perhaps a dozen families|\"Instead\" shows the result was a surprise.",
 "When the company's head office learned about the project, it|expanded it.|stopped it. ~ \"Rather than ending it\" means it did not stop it.|complained to a newspaper. ~ It found out from a newspaper.|asked Ballard to leave. ~ This is not in the report.|asked all sixty-three of its stores to take part|One store became sixty-three.",
 "Because of complaints, the stores now|keep the lights a little brighter.|play soft music. ~ The music is still off.|use larger price tags. ~ The tags were hard to read, but the light was changed.|make the hour shorter. ~ It is still one hour.|dimmed by half, rather than two-thirds|Half is less dark than two-thirds.",
 "Professor Renn thinks the idea is successful partly because it is|free.|new. ~ She does not say this.|well advertised. ~ She does not say this.|supported by banks. ~ Two banks only asked for advice.|it costs nothing|She gives two reasons: no cost, and no need to explain."],
"""N What: quiet hour in stores, 1x/wk
N Where: began Harrow Point, Tue eve
N Ballard, manager: family, son w/ autism #1
N no music, no calls, low light
N expected 12 families → sales +20% #2
N older people, nurses
N head office didn't know → all 63 stores ★ #3
N from Mar 1
N light: 2/3 → 1/2 darker (price tags) #4
N Prof. Renn: free, no need to explain #5"""),
N("n14", "Ice road closes early", "am_puck", """The winter road to the community of Fallow Lake closed yesterday, almost four weeks earlier than usual, leaving families there with a difficult choice.
The road, which is built on the ice each December, is the only way to bring in heavy goods such as fuel, building materials, and vehicles.
For the rest of the year, everything has to come by plane, at about five times the cost.
Road manager Theresa Beaver said that the ice measured sixty-one centimetres on Tuesday, but that it must be at least seventy to carry a loaded truck.
Two trucks were turned back that afternoon.
The biggest concern is the community's new health centre.
The walls and roof arrived in January, but the windows and the heating system are still in a warehouse, three hundred kilometres to the south.
Chief Alan Moore said that flying them in would use up the money that was meant for equipment.
The community could also wait until next winter, but it has already been waiting for eleven years.
Fuel, at least, is not a worry.
Because last winter was also short, the community had its tanks filled early, in the first two weeks of the season.
The government has promised an answer about extra money by the end of the month.
In the long run, Moore says, there is only one solution, and that is a road that does not melt.
A study of an all-season road was finished in 2022, but construction has not been approved.""",
["The winter road is important because it|allows large items to be delivered cheaply.|is open for most of the year. ~ It is open only in winter.|is the only way to leave the community. ~ Planes also go there.|leads to a health centre in the south. ~ The health centre is in the community.|the only way to bring in heavy goods|By plane, it costs about five times more.",
 "The road was closed because the ice was|not thick enough.|covered with water. ~ This is not in the report.|damaged by two trucks. ~ Two trucks were turned back.|sixty-one kilometres long. ~ Sixty-one is the thickness in centimetres.|it must be at least seventy|It was 61 cm. It needs 70 cm.",
 "The new health centre|is missing important parts.|has no walls or roof. ~ Those arrived in January.|will open at the end of the month. ~ That is when the government will answer.|was completed in January. ~ It is not finished.|the windows and the heating system are still in a warehouse|Windows and heating have not arrived.",
 "The community has enough fuel because|it planned ahead this year.|the government sent extra. ~ The government has only promised an answer.|it was brought by plane. ~ It came early by road.|last winter was very long. ~ Last winter was short.|had its tanks filled early|They learned from last year's short winter.",
 "Chief Moore believes the best solution is|a permanent road.|a larger airport. ~ This is not in the report.|waiting until next winter. ~ They have waited eleven years.|a new study. ~ A study was finished in 2022.|a road that does not melt|An all-season road does not melt."],
"""N What: ice road closed 4 wks early
N Where: Fallow Lake
N only way for heavy goods; plane 5x $ #1
N Beaver: ice 61 cm, need 70 #2
N health centre: no windows, no heat #3
N Chief Moore: fly = uses equipment $
N or wait (already 11 yrs)
N fuel OK, filled early #4
N gov't answer by end of month
N best: all-season road ★ not approved #5"""),
N("n15", "The marathon mix-up", "af_jessica", """Organizers of the Brentwood Half Marathon have apologized, after more than three hundred runners were sent the wrong way on Sunday, and ended up running six kilometres too far.
The race started on time, at eight, in cool and sunny weather.
The trouble began at the ninth kilometre, where the course turns left at a small park.
According to race director Paul Henning, the volunteer who was supposed to stand there had been moved to a water station, and an arrow on the road had been covered by a delivery van.
The leaders went straight ahead, and everybody behind them followed.
The first person to realize the mistake was not a runner, but a dog walker, who recognized her brother and asked him why he was going to the airport.
By the time a police officer turned the group around, some had covered twenty-seven kilometres, instead of twenty-one.
Runners at the back of the race, who were slower to reach the park, were sent the right way.
As a result, the winner was Gail Forsyth, a fifty-eight-year-old dentist who was running her first race.
She said that she had never been so surprised, and offered to give the medal back.
Henning said that she would keep it.
All of the runners who went off course will get free entry next year, and a certificate for the longest half marathon in the country.
Next time, he added, there will be two volunteers at every turn.""",
["The runners went the wrong way partly because|a vehicle was hiding a sign.|the weather was poor. ~ It was cool and sunny.|the race started late. ~ It started on time.|the park was closed. ~ The course turns at the park.|an arrow on the road had been covered by a delivery van|There were two reasons: no volunteer, and a hidden arrow.",
 "The mistake was first noticed by|a person who was not in the race.|a police officer. ~ The officer turned them around later.|the race director. ~ He explained it afterwards.|the leader of the race. ~ The leaders made the mistake.|not a runner, but a dog walker|She saw her brother going to the airport.",
 "The slower runners|followed the correct course.|ran twenty-seven kilometres. ~ The faster ones did.|did not finish the race. ~ One of them won.|stopped at a water station. ~ This is not in the report.|were sent the right way|They got to the park later, after the problem was fixed.",
 "Gail Forsyth won because|faster runners had gone off course.|she had trained for many years. ~ It was her first race.|she knew the way to the park. ~ This is not in the report.|the first winner gave the medal back. ~ She offered to give it back.|As a result, the winner was Gail Forsyth|The fast runners lost time on the wrong road.",
 "The runners who ran too far will|not have to pay for next year's race.|get their money back. ~ They get free entry, not a refund.|be given medals. ~ They get a certificate.|volunteer at the next race. ~ There will be more volunteers, but not these runners.|will get free entry next year|Free entry means they do not pay."],
"""N What: 300 runners went wrong way
N Where: Brentwood, Sun, 8:00
N km 9, left at park
N no volunteer, van on arrow #1
N Henning, director
N dog walker saw brother → knew #2
N 27 km, not 21
N slow runners: right way #3
N winner Forsyth, 58, dentist, 1st race #4
N she keeps medal
N lost runners: free next yr + certificate #5
N 2 volunteers each turn"""),
N("n16", "A school for grandparents", "am_michael", """On Thursday afternoons, the students in room twelve at Millbrook Elementary are older than their teachers by about sixty years.
The school has started a computer class for seniors, and the teachers are ten years old.
Each senior is paired with a child in grade five, who teaches one skill a week, such as sending a photograph, or spotting a fake email.
Teacher Carol Nakamura came up with the idea after her father lost nine hundred dollars to somebody pretending to be from his bank.
She had tried to teach him herself, but, she says, neither of them had the patience.
The children do.
They were given two rules.
They may not touch the keyboard, and they may not say that something is easy.
Nakamura thought that the seniors would be the ones to benefit.
But she has seen a change in the students as well.
Some who rarely speak in class have become confident, and reading scores have gone up, because the children prepare written instructions each week.
Friendships have formed, too.
Walter Groves, who is eighty-three, now comes on Mondays as well, to teach his young teacher how to play chess.
There are twenty-four places, and a waiting list of more than seventy.
The school would like to add a second class, but it does not have enough computers.
A local company has offered to give it some used ones.
Nakamura says that the children have already agreed to check them first.""",
["The class was started because Nakamura's father|was tricked out of some money.|wanted to become a teacher. ~ The children are the teachers.|had bought a new computer. ~ This is not in the report.|worked at a bank. ~ A person pretended to be from his bank.|lost nine hundred dollars to somebody pretending|He was the victim of a scam.",
 "Nakamura did not teach her father because|they both became frustrated.|she did not have the time. ~ The report talks about patience, not time.|she did not know enough about computers. ~ This is not in the report.|he preferred to learn from a child. ~ This is a guess. She does not say it.|neither of them had the patience|No patience means they got frustrated.",
 "The children are not allowed to|use the computer for the seniors.|write anything down. ~ They prepare written instructions.|teach more than one senior. ~ This is not one of the two rules.|speak during the lesson. ~ They only may not say \"it's easy\".|They may not touch the keyboard|The seniors must do it themselves.",
 "One surprising result of the class is that|the children's reading has improved.|the seniors' reading has improved. ~ It is the children who improved.|the children speak less in class. ~ Some speak more now.|the seniors now teach the class. ~ One of them teaches chess on Mondays.|reading scores have gone up|They write instructions each week, so they read and write more.",
 "A second class has not started because the school needs|more computers.|more students. ~ Seventy people are waiting.|more teachers. ~ This is not in the report.|a larger room. ~ This is not in the report.|it does not have enough computers|A company has offered used ones."],
"""N What: kids (10) teach seniors computers
N Where: Millbrook Elem., Thu p.m.
N Nakamura: father lost $900, fake bank #1
N she tried: no patience ✗ #2
N rules: don't touch keys, don't say "easy" #3
N kids: confident, reading ↑ #4
N Groves, 83, teaches chess Mon
N 24 places, 70 waiting
N 2nd class? need computers #5
N company gives used ones"""),
N("n17", "The smell on Cedar Street", "af_sarah", """The fire department in Oakhurst has solved the case of a strange smell that forced sixty people out of their homes on Friday night.
The first call came in at nine twenty, from a woman on Cedar Street who said that she could smell gas.
Within half an hour, there had been fourteen more.
Crews closed three blocks, turned off the gas, and moved residents to the community centre.
But their equipment found nothing.
Captain Leah Strand said that her team checked every basement twice.
It was a firefighter from Malaysia who finally recognized the smell.
He followed it to an apartment on the second floor, where he found a durian, a large tropical fruit that is famous for its taste, and even more famous for its smell.
The owner, who had bought it for a birthday party, had left it on a warm heater and gone to work a night shift.
When he came home at six in the morning, he found four firefighters standing around his kitchen table.
Residents were allowed to return at about one thirty.
Strand said that nobody should feel foolish for calling.
A real gas leak can smell very much the same to someone who is not used to it, and she would rather come out for a fruit than be too late for a fire.
There will be no fine.
The owner has written a letter to all of his neighbours, and has promised that the next party will have a chocolate cake.""",
["Residents left their homes because|there might have been a gas leak.|there was a fire on the second floor. ~ There was no fire.|the heating had been turned off. ~ The gas was turned off for safety.|they were going to a birthday party. ~ The fruit was for a party.|she could smell gas|People smelled something like gas.",
 "The cause of the smell was identified by|someone who already knew it.|special equipment. ~ The equipment found nothing.|the woman who called first. ~ She thought it was gas.|the owner of the apartment. ~ He was at work.|It was a firefighter from Malaysia who finally recognized|He knew the fruit from his home country.",
 "The smell became strong because the fruit had been|left in a warm place.|kept for too long. ~ The report does not say it was old.|cooked for a party. ~ It was bought for a party, not cooked.|cut into pieces. ~ This is not in the report.|left it on a warm heater|Heat made the smell stronger.",
 "The owner of the fruit|was not at home at the time.|went to the community centre. ~ The other residents went there.|called the fire department. ~ His neighbours called.|was asleep in his apartment. ~ He was working at night.|gone to work a night shift|He came home at six and found firefighters.",
 "Captain Strand's opinion is that people should|call even if they are not certain.|learn to recognize the smell of gas. ~ She says it is hard to tell them apart.|pay a fine for calling by mistake. ~ There will be no fine.|avoid buying strong-smelling fruit. ~ She does not say this.|nobody should feel foolish for calling|She prefers a false alarm to a fire."],
"""N What: strange smell, 60 people out #1
N Where: Oakhurst, Cedar St, Fri 9:20 p.m.
N 15 calls, 3 blocks closed, gas off
N equipment: nothing
N firefighter from Malaysia knew it #2
N durian (fruit), 2nd floor
N left on heater #3
N owner at night shift, back 6 a.m. #4
N people home 1:30
N Capt. Strand: always call ★ no fine #5"""),
N("n18", "Paint for a warmer planet", "am_adam", """Three streets in the city of Verano Heights have been painted pale grey, in an experiment that has already changed the temperature of the neighbourhood.
Ordinary roads are nearly black, and soak up heat all day.
On a sunny afternoon last July, the pavement on Garnet Avenue reached sixty-three degrees.
After it was coated with a special paint, it measured fifty-one.
The air above the street was about two degrees cooler as well, and it stayed cooler after dark, which doctors say is when the body most needs to recover.
Project leader Nadia Haddad said that the neighbourhood was chosen because it has very few trees, and more calls for ambulances during hot weather than any other part of the city.
Not everyone was pleased at first.
Some drivers said that the light surface was hard on their eyes, and the first version of the paint became slippery in the rain.
The city stopped work for a month, and mixed sand into the paint.
Since then, there have been no accidents.
The coating costs about the same as normal road repairs, and lasts around seven years.
Haddad is careful not to promise too much.
She says that paint is not a replacement for trees, which would cool the area far more.
But a tree takes twenty years to grow, and a street can be painted in a day.
The city plans to do both.""",
["The purpose of painting the streets is to|make the area cooler.|make the roads safer at night. ~ Night is mentioned for heat, not safety.|repair damaged pavement. ~ The cost is compared to repairs.|help drivers see better. ~ Some drivers said it was hard on their eyes.|soak up heat all day|Dark roads get hot. Pale roads stay cooler.",
 "After it was painted, the surface of Garnet Avenue was|twelve degrees cooler.|two degrees cooler. ~ That was the air, not the road.|fifty-one degrees cooler. ~ Fifty-one was the new temperature.|sixty-three degrees. ~ That was before the paint.|After it was coated with a special paint, it measured fifty-one|63 minus 51 is 12.",
 "This neighbourhood was chosen because|its residents suffer more in the heat.|its streets needed repairs. ~ This is not the reason given.|it has the most trees in the city. ~ It has very few trees.|it is close to a hospital. ~ It has many ambulance calls.|more calls for ambulances during hot weather|More ambulance calls means more people get sick from heat.",
 "Work was stopped for a month because|the paint was unsafe when wet.|several accidents had happened. ~ It says there have been none since. It does not report any before.|the city ran out of money. ~ This is not in the report.|drivers refused to use the streets. ~ They only complained.|became slippery in the rain|Sand was added to fix it.",
 "Haddad thinks that trees|work better but take a long time.|are not worth planting. ~ The city plans to do both.|cost less than paint. ~ She does not compare the cost.|should be replaced by paint. ~ She says paint is not a replacement.|a tree takes twenty years to grow|Trees cool more, but they are slow."],
"""N What: streets painted pale → cooler #1
N Where: Verano Heights, 3 streets
N Garnet Ave: 63° → 51° #2
N air -2°, cooler at night too
N Haddad: few trees, most ambulance calls #3
N drivers: bright
N slippery in rain → stop 1 month, + sand #4
N cost = normal repair, 7 yrs
N trees better, 20 yrs; do both ★ #5"""),
N("n19", "The last video store", "af_bella", """The last video rental store in the region was supposed to close its doors on Saturday.
Instead, it has just signed a lease for five more years.
Rewind Video, in the town of Colbourne, has been run since 1996 by Frank Delgado, who announced in October that he would retire.
He had tried to sell the business for two years, without a single offer.
When customers heard the news, they began lining up to say goodbye, and to buy the films from the shelves.
But one group of regulars had another plan.
Led by Tasha Nguyen, who runs the café next door, forty people each put in five hundred dollars, and bought the store together.
Nguyen said that streaming services have thousands of films, but that nobody there will tell you that you'd hate this one.
Under the new owners, the store will become a non-profit club.
Members will pay eight dollars a month, and can take out as many films as they like.
There will also be a small room at the back, with twenty seats, where people can watch old films together on Friday nights.
Delgado had only one condition.
He wanted to keep his own shelf, with the thirty films that he thinks everyone should see.
The new owners agreed, and gave him something else as well, a job on Sunday afternoons.
He says that it is the worst-paid job he has ever had, and that he starts this weekend.""",
["Delgado decided to close the store because he|wanted to stop working.|could not pay the rent. ~ The lease is mentioned, but not a money problem.|had received a good offer. ~ He did not get a single offer.|had lost most of his customers. ~ They lined up to say goodbye.|announced in October that he would retire|\"Retire\" means stop working.",
 "The store was saved by|a group of its customers.|a streaming service. ~ Nguyen compares the store with them.|the owner of a cinema. ~ This is not in the report.|the town of Colbourne. ~ That is only where it is.|forty people each put in five hundred dollars|\"Regulars\" are customers who come often.",
 "Nguyen believes the store is better than streaming because|the staff can give personal advice.|it has thousands more films. ~ Streaming has thousands of films.|it is cheaper each month. ~ She does not compare prices.|its films are more modern. ~ They will show old films.|nobody there will tell you that you'd hate this one|A person in the store knows what you like.",
 "One change to the store will be|a place to watch films.|a café inside the shop. ~ Nguyen's café is next door.|a limit on how many films people can take. ~ They can take as many as they like.|longer hours on Sundays. ~ Delgado will work on Sundays.|a small room at the back, with twenty seats|People can watch films there on Fridays.",
 "Delgado will|continue to work at the store.|sell his thirty favourite films. ~ He keeps a shelf for them.|own the store with the group. ~ The group bought it.|open a new store next year. ~ This is not in the report.|a job on Sunday afternoons|He retired, but he has a small job there."],
"""N What: last video store stays open
N Where: Colbourne, Rewind Video
N Delgado, since 1996, retires #1
N 2 yrs no buyer
N Nguyen (café) + 40 regulars x $500 #2
N streaming can't advise you #3
N non-profit club, $8/mo, no limit
N back room, 20 seats, Fri films #4
N Delgado: own shelf, 30 films
N + works Sun #5"""),
N("n20", "Whales change the ferry", "am_fenrir", """Ferry passengers between Tolmie Point and Salter Island should expect a longer trip this summer, and the reason is a family of whales.
Starting on the first of June, ferries will slow down to eleven knots along a six-kilometre stretch of the route.
The change will add about fourteen minutes to each crossing.
Researchers have been following a group of nine killer whales, which usually pass through the area in a day or two.
This year, they have stayed for almost seven weeks.
Marine biologist Ingrid Solheim said that the whales have found a rich supply of salmon, and that one of them is raising a calf, the first to be born in the group in six years.
Whales hunt by listening, she explained, and the noise of a fast ship can make it impossible for them to find food.
At eleven knots, a ferry is about half as loud.
The ferry company first suggested moving the route to the east, but captains warned that the water there is too shallow at low tide.
To make up for the lost time, the first ferry of the day will leave at six ten, instead of six thirty.
The last one will not change.
Some commuters are unhappy, but tour operators are not.
Bookings have doubled since the news came out.
Solheim has a message for them, too.
Boats of any size must stay four hundred metres away, and she will be watching.""",
["The ferries will be slower in order to|reduce the noise underwater.|avoid hitting the calf. ~ It sounds logical, but the reason is noise.|let passengers see the whales. ~ Tour boats do that.|save fuel during the summer. ~ This is not in the report.|a ferry is about half as loud|Whales hunt by listening.",
 "This year, the whales|have stayed much longer than usual.|have come earlier than usual. ~ The report talks about how long, not when.|have left after a day or two. ~ That is what they usually do.|have had nine calves. ~ There are nine whales and one calf.|they have stayed for almost seven weeks|Normally they stay a day or two.",
 "The birth of the calf is important because|it is the first in several years.|it happened close to the ferry. ~ This is not in the report.|it was filmed by researchers. ~ This is not in the report.|it brought salmon to the area. ~ Salmon brought the whales.|the first to be born in the group in six years|No calf was born for six years.",
 "The ferry route was not moved because|the water is not deep enough in the east.|the trip would be too long. ~ The slower speed adds time, not the route.|the captains wanted to see the whales. ~ They warned about shallow water.|the whales also swim in the east. ~ This is not in the report.|the water there is too shallow at low tide|\"Shallow\" is the opposite of deep.",
 "From June 1st, the first ferry of the day will|leave twenty minutes earlier.|leave at six thirty. ~ That is the time now.|leave fourteen minutes later. ~ Fourteen minutes is the extra travel time.|be cancelled. ~ It leaves earlier.|will leave at six ten, instead of six thirty|6:30 becomes 6:10."],
"""N What: ferries slow down for whales
N Where: Tolmie Pt – Salter Is., from June 1
N 11 knots, 6 km, +14 min
N 9 whales, 7 wks (usually 1–2 days) #2
N Solheim: salmon; calf, 1st in 6 yrs #3
N whales hunt by sound → less noise ★ #1
N move east? ✗ too shallow #4
N 1st ferry 6:30 → 6:10 #5
N tours 2x bookings
N stay 400 m away"""),
]
