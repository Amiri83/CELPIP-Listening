# Task 6: Viewpoints. One presenter, one prepared report of about 3 minutes, 6 written sentence completions.
# All places, people and studies are invented. Same line format as content_t5.py. In the notes, + is for, - is against.
TASK = 6
def V(id, title, voice, text, qs, notes):
    return dict(id=id, title=title, intro="You will hear a report about an issue on which people have different opinions.", A=voice, B=None, an="Presenter", secs=[(text, qs)], notes=notes)
SETS = [
V("v1", "Should schools ban homework?", "af_sarah", """For more than a century, homework has been as much a part of school life as pencils and lunch bags.
In the district of Marlow, that may be about to change.
Next month, trustees will vote on a proposal to end homework for all children under the age of twelve.
The proposal was put forward by Dr. Elaine Porter, a psychologist who has advised the district for nine years.
Porter points to a survey of eight hundred local families, in which almost half described homework as the main cause of arguments at home.
She maintains that young children learn a great deal after school, but not from worksheets.
They learn by cooking, by building things, and by being bored.
She also raises the question of fairness.
A child with a quiet room and an educated parent, she says, is not doing the same homework as a child who shares a kitchen table with three brothers.
Not everyone in the district is persuaded.
Martin Oyelaran has taught grade five for twenty-two years, and he believes that the proposal confuses bad homework with homework in general.
He agrees that nobody benefits from forty identical math problems.
But fifteen minutes of reading, he argues, builds a habit that cannot be created in the classroom.
Oyelaran is also concerned that parents will lose their clearest view of what their children are struggling with.
In his experience, it is often a parent at the kitchen table, not a teacher, who first notices that a child cannot see the page properly.
A third position comes from the parents' council, led by Sunita Rao.
The council surveyed its own members, and found them divided almost exactly in two.
Rao therefore suggests a compromise.
Homework would continue, but it would be optional, and it would never be graded.
Porter has called this a step in the right direction.
Oyelaran is less enthusiastic.
In his view, optional homework will be done by precisely the children who need it least, and the gap that worries Dr. Porter will only become wider.
Research does not settle the matter.
Most studies find that homework has little effect on test results before the age of eleven, and a moderate effect afterwards.
However, very few of these studies have looked at anything other than test results.
We know almost nothing, for example, about whether homework teaches children to manage their time.
What is striking about the debate in Marlow is how much the two main speakers have in common.
Both want children to read more, and both would happily throw away the worksheets.
Perhaps the trustees should begin there, rather than with a vote that forces them to choose a side.""",
["Dr. Porter supports the proposal partly because homework|creates tension within families.|takes time away from sports. ~ She talks about cooking and building, not sports.|is too difficult for young children. ~ She does not say it is difficult.|is not popular with teachers. ~ The teacher in the report supports it.|the main cause of arguments at home|Almost half of the families said homework causes arguments.",
 "Porter uses the example of the kitchen table to show that|children do not have equal conditions at home.|families should spend more time together. ~ She does not say this.|brothers can help each other with homework. ~ The brothers make it harder to work.|children should work in a quiet school. ~ She wants no homework, not another place for it.|is not doing the same homework as a child who shares|Some children have a quiet room, and others do not.",
 "Oyelaran agrees with Porter that|repetitive exercises are not useful.|homework should end for young children. ~ He is against the proposal.|reading can only be taught in class. ~ He says the habit needs reading at home.|parents should stay out of schoolwork. ~ He wants parents to see the work.|nobody benefits from forty identical math problems|He dislikes bad homework, but not all homework.",
 "According to Oyelaran, homework allows parents to|discover problems that a teacher might miss.|do the work for their children. ~ He does not say this.|judge the quality of the teacher. ~ It is about the child, not the teacher.|check the results of their children's eye tests. ~ A parent notices the problem first. There is no test.|who first notices that a child cannot see the page properly|The parent sees the problem before the teacher.",
 "Oyelaran's criticism of Rao's compromise is that it would|increase the difference between students.|be too expensive for the district. ~ Nobody talks about cost.|be refused by the parents on the council. ~ The council suggested it.|give teachers more work to grade. ~ The homework would not be graded.|the gap that worries Dr. Porter will only become wider|Only the good students would do optional homework.",
 "The presenter concludes that the trustees should|start from what both sides agree on.|vote for the proposal next month. ~ The presenter does not like a vote that forces a choice.|wait for better research. ~ Research is mentioned, but this is not the advice.|choose the compromise. ~ The presenter does not choose one of the plans.|how much the two main speakers have in common|Both want more reading and fewer worksheets."],
"""N Issue: no homework under 12? Marlow, vote next month
N PORTER (psych.) = for ban
N 1/2 families: fights at home #1
N kids learn from cooking, building
N not fair: quiet room vs shared table #2
N OYELARAN (gr 5 teacher) = against
N agrees: 40 same problems = bad #3
N 15 min reading = habit
N parents see problems first (eyes) #4
N RAO (parents) = optional, no grades
N Porter: OK step
N Oyel.: only good kids do it → gap bigger #5
N research: little effect < 11, only tests
N Presenter: start with what they share ★ #6"""),
V("v2", "Cars out of the centre", "am_michael", """In many cities, the question of who owns the street has become one of the most emotional in local politics.
In Halverton, a city of three hundred thousand people, it has now reached the main shopping district.
The city's planning office has recommended that private cars be removed from eleven blocks in the centre, between ten in the morning and eight at night.
Its chief planner, Joanna Reeve, describes the present situation as absurd.
Cars, she notes, take up seventy percent of the space on Queen Street, but bring in only one in five of the people who shop there.
The remaining four arrive on foot, by bicycle, or on public transport, and they are squeezed onto a narrow sidewalk.
Reeve believes that wider sidewalks, trees, and outdoor seating would encourage people to stay longer, and therefore to spend more.
The strongest opposition has come from the owners of small shops.
Their spokesman, Peter Lund, has sold furniture on Queen Street since 1987.
He does not dispute Reeve's figures, but he questions what they mean.
A person who comes on foot may buy a coffee, he says, but nobody carries a wardrobe home on the bus.
In his view, the plan would turn the street into a place for restaurants, and drive out everything else.
A different objection has been raised by Marguerite Shaw, who speaks for an organization of people with disabilities.
Shaw is in favour of fewer cars in principle, and says that crowded sidewalks are a daily problem for anyone in a wheelchair.
But she is alarmed that the plan, as written, makes no exception for people who cannot walk eleven blocks.
She has asked for permits, and for places where a car can stop close to every entrance.
Reeve has admitted that this was an oversight, and has promised to correct it.
Other cities offer some guidance, although it is not as clear as either side would like.
In a review of thirty similar projects, sales fell in the first six months in nearly every case.
After two years, however, they had risen above their earlier level in twenty-one of the thirty.
Critics point out that the shops themselves were not always the same ones.
In several cities, rents went up along with sales, and older businesses could no longer afford to stay.
Lund says that this is precisely his fear.
He does not doubt that the street will be busy in five years.
He doubts that he will be on it.
The council could reduce that risk by offering support with rent during the first two years, as one or two cities have done.
So far, nobody in Halverton has put a price on that, and until somebody does, the debate is likely to remain a matter of hopes on one side, and fears on the other.""",
["Reeve considers the present use of Queen Street absurd because|most of the space serves a minority of shoppers.|too few people visit the shops there. ~ She does not say this.|public transport is not used enough. ~ Most shoppers walk, cycle or use transport.|the sidewalks are much wider than the road itself. ~ The sidewalks are narrow.|bring in only one in five of the people|Cars take 70% of the space but bring only 20% of the people.",
 "Peter Lund's attitude to Reeve's figures is that they|are correct but do not tell the whole story.|are based on a mistake. ~ He does not dispute them.|prove that her plan will succeed. ~ He is against the plan.|were collected in the wrong season of the year. ~ Nobody says this.|he questions what they mean|People on foot buy coffee, not furniture.",
 "Marguerite Shaw's position is best described as|supportive, but only if changes are made.|completely opposed to the plan. ~ She likes having fewer cars.|mainly concerned with small shops. ~ That is Lund.|neutral, because the plan does not affect her group. ~ It affects them a lot.|in favour of fewer cars in principle|She wants permits and places to stop.",
 "When Reeve heard Shaw's criticism, she|accepted that something had been forgotten.|explained why no exceptions were possible. ~ She promised to correct it.|asked for proof of the problem. ~ Nobody says this.|reduced the plan to fewer blocks. ~ Nobody says this.|admitted that this was an oversight|An \"oversight\" is something you forget by mistake.",
 "The review of thirty similar projects showed that|sales usually recovered after an early drop.|sales rose from the very beginning. ~ They fell in the first six months.|most of the projects ended within two years. ~ It says sales rose after two years.|shops with older owners did best. ~ Some older businesses had to leave.|sales fell in the first six months in nearly every case|First down, and then up in 21 of 30 cities.",
 "Lund's greatest worry is that|his own business will not survive the change.|the street will be empty in five years. ~ He thinks it will be busy.|customers will complain about the new trees. ~ Nobody says this.|the council will choose another street. ~ Nobody says this.|He doubts that he will be on it|He thinks the street will do well, but not his shop."],
"""N Issue: no cars, 11 blocks, Halverton, 10-8
N REEVE (planner) = for
N cars 70% space, 1 in 5 shoppers #1
N trees, seats → stay, spend more
N LUND (furniture) = against
N numbers OK but: wardrobe on bus? #2
N only restaurants left
N SHAW (disabled) = yes, but #3
N need permits, stops near doors
N Reeve: forgot it, will fix #4
N 30 cities: sales down 6 mo, up after 2 yrs (21) #5
N but rents up, old shops gone
N Lund fears he will be gone #6
N idea: rent support, no price yet"""),
V("v3", "Robots that keep us company", "af_bella", """The residents of Fernhill Lodge, a home for older adults, have a new companion.
It is forty centimetres tall, it is covered in white fur, and it runs on a battery.
Devices like this one, known as social robots, are designed not to lift or to clean, but simply to keep people company.
Supporters believe that they could ease one of the most serious health problems of our time, which is loneliness.
Others find the idea disturbing.
Dr. Howard Finch has studied social robots for a decade.
His team placed them in fourteen homes, and followed the residents for a year.
On average, those who spent time with a robot slept better, took less medication for anxiety, and, to his surprise, talked more to other people.
Finch thinks that the robot acts as a conversation starter, in much the same way as a dog in a park.
He is careful, however, to describe it as a supplement.
A robot, he says, should never be the reason that a nurse is not hired.
That is exactly what troubles Beatrice Coleman, a writer who has looked after her own mother for six years.
Coleman does not question Finch's results, but she worries about who will use them.
In her opinion, a company that owns a hundred homes will not see a supplement.
It will see a saving.
She also objects on moral grounds.
Many residents have memory loss, and some believe that the robot is alive.
To encourage that belief, she argues, is to deceive people at the very moment when they are least able to defend themselves.
Finch's reply is that nobody is told the robot is real, and that comfort does not always depend on being correct.
Children, he adds, are not harmed by loving a teddy bear.
Coleman finds the comparison insulting.
An eighty-five-year-old woman, she says, is not a child.
The voices that are heard least often are those of the residents themselves.
When a student named Priscilla Yuen interviewed sixty of them, the answers were more practical than anyone had expected.
About a third enjoyed the robots, a third ignored them, and the rest had one main complaint, which was that they were too noisy.
Several knew perfectly well that it was a machine, and talked to it anyway.
One man told her that he had talked to his car for forty years, and nobody had written a report about that.
What Yuen's work suggests is that the question may have been badly framed.
Instead of asking whether robots are good or bad for older people, we might ask who gets to decide.
At Fernhill Lodge, that decision has now been handed to the residents.
Each of them can choose whether the robot visits.
So far, eleven have said yes, seven have said no, and one has asked if it could be a cat.""",
["Social robots are different from other machines because they are meant to|provide company.|help nurses to lift patients. ~ \"Not to lift or to clean.\"|remind people to take medicine. ~ Nobody says this.|clean the rooms at night. ~ \"Not to lift or to clean.\"|simply to keep people company|They do no practical work.",
 "Finch did not expect to find that residents with robots|had more contact with other people.|slept better at night. ~ This is a result, but it was not the surprise.|needed less medicine. ~ This is a result, but it was not the surprise.|preferred a robot to a dog. ~ The dog is only a comparison.|to his surprise, talked more to other people|The words \"to his surprise\" come just before the answer.",
 "Coleman fears that care companies will use robots to|spend less money on staff.|attract younger residents. ~ Nobody says this.|collect information about people. ~ Nobody says this.|improve the results of studies. ~ She does not question the results.|It will see a saving|They could use a robot and not hire a nurse.",
 "Coleman's moral objection is that robots|take advantage of people who are confused.|make people more lonely. ~ She does not say this.|are treated better than the residents. ~ Nobody says this.|frighten people with memory loss. ~ She says they believe it is alive.|to deceive people at the very moment|People with memory loss may think it is alive.",
 "Yuen's interviews showed that many residents|saw the robots in a simple, practical way.|were angry that the robots were not real. ~ Several knew it, and they did not mind.|had never seen a robot before. ~ Nobody says this.|agreed with everything Coleman said. ~ Their main complaint was the noise.|more practical than anyone had expected|Some liked them, some ignored them, and some said they were noisy.",
 "The presenter suggests that the most important point is that|residents should have the choice.|robots should be tested for longer. ~ This is not the conclusion.|every home should have a robot. ~ The residents decide.|robots should look more like cats. ~ One resident asked this as a joke.|we might ask who gets to decide|The presenter changes the question from \"good or bad\" to \"who decides\"."],
"""N Issue: social robots for older people
N company only, not lift/clean #1
N FINCH (researcher) = for, 14 homes, 1 yr
N sleep better, less meds, talk more (surprise!) #2
N but supplement, not instead of nurse
N COLEMAN (writer, cares for mother) = against
N companies → save $ on staff #3
N memory loss: think it's alive = lie #4
N Finch: like teddy bear. C: insulting
N YUEN (student): asked 60 residents
N 1/3 like, 1/3 ignore, rest: noisy #5
N know it's a machine
N Presenter: who decides? residents ★ #6
N 11 yes, 7 no, 1 cat"""),
V("v4", "Four days, not five", "am_adam", """The five-day working week feels as natural to us as the seasons.
In fact, it is less than a hundred years old, and there are growing signs that it may not reach its next birthday.
Last year, forty-six companies in the region of Westmark took part in an experiment.
For six months, their employees worked four days a week, with no reduction in pay.
The organizer, economist Rhoda Nakano, calls the results remarkable.
Output stayed the same or rose in thirty-eight of the companies, sick days fell by a third, and the number of people who quit was cut in half.
Nakano argues that most offices are full of hidden waste.
When time becomes scarce, meetings that used to take an hour somehow take twenty minutes.
All but four of the companies have decided to continue.
It would be a mistake, however, to assume that the results apply to everyone.
Graham Tully runs a business that repairs elevators, and he withdrew after seven weeks.
An elevator, he points out, does not break down more efficiently because the week is shorter.
To keep the same service, he had to hire three more people, and his costs rose by eighteen percent.
Tully says that he is not against the idea, but that it was designed by people who work at desks, for people who work at desks.
A more fundamental doubt has been expressed by Lucia Ferrante, who represents hospital workers.
She fears that a society with two kinds of jobs could become one with two kinds of people.
While office staff enjoy long weekends, nurses and bus drivers would be expected to serve them.
Ferrante is not asking for the experiment to stop.
She is asking for it to begin with the people who are most exhausted, rather than with those for whom it is easiest.
Nakano accepts part of this criticism.
She has begun a second study, which includes two clinics and a bakery, and which is testing shorter days instead of fewer days.
Early figures are encouraging, but she warns that they come from only eleven weeks.
There is one further detail which has received little attention.
In the first study, employees were asked what they had done with their extra day.
Few had travelled, or taken up a new hobby.
The most common answers were laundry, shopping, and medical appointments.
In other words, the fifth day had not become a day of leisure.
It had become the day on which the rest of life finally got done.
To some, that will sound disappointing.
To anyone who has ever spent a Sunday evening ironing shirts, it may be the best argument of all.""",
["In the experiment, the employees|kept their full salary.|worked longer hours on four days. ~ The report does not say this.|chose which day to take off. ~ Nobody says this.|were paid less but were happier. ~ There was no reduction in pay.|with no reduction in pay|Four days of work, with the same money.",
 "Nakano explains the results by saying that|people use limited time more carefully.|companies hired better employees. ~ Nobody says this.|meetings were no longer allowed. ~ They became shorter.|workers were afraid to lose their jobs. ~ Fewer people quit, but nobody mentions fear.|When time becomes scarce|\"Scarce\" means there is not much of it. So meetings became shorter.",
 "Tully left the experiment because|his type of work cannot be done faster.|his employees did not like it. ~ Nobody says this.|he disagreed with the idea completely. ~ He says he is not against it.|several of his workers had quit. ~ He had to hire three more.|does not break down more efficiently because the week is shorter|Elevators break when they break, so he needed more workers.",
 "Ferrante is worried that a four-day week would|create a new kind of inequality.|make hospitals more expensive. ~ Cost was Tully's problem.|cause office workers to become lazy. ~ Nobody says this.|be forced on nurses who do not want it. ~ She wants tired workers to have it first.|a society with two kinds of jobs could become one with two kinds of people|Some people would rest while others serve them.",
 "Nakano's second study is different because it|looks at other kinds of workplaces.|will last for eleven weeks only. ~ Eleven weeks is how long it has run so far.|gives employees a longer weekend. ~ It tests shorter days.|does not include any medical staff. ~ It includes two clinics.|includes two clinics and a bakery|It tests places where people do not work at desks.",
 "According to the presenter, the extra day was mostly used for|ordinary tasks.|travelling with family. ~ Few people travelled.|learning new skills. ~ Few people began a new hobby.|a second job. ~ Nobody says this.|laundry, shopping, and medical appointments|These are everyday jobs that need time."],
"""N Issue: 4-day week, same pay, Westmark #1
N NAKANO (economist) = for; 46 co's, 6 mo
N 38 same/more output, sick -1/3, quit -1/2
N less time → less waste, short meetings #2
N 42 continue
N TULLY (elevators) = not for me #3
N +3 workers, cost +18%; for desk jobs only
N FERRANTE (hospital) = 2 kinds of people #4
N start w/ most tired
N Nakano: 2nd study, clinics + bakery, shorter days #5
N extra day = laundry, shopping, doctor #6
N Presenter: that is a good argument"""),
V("v5", "What to do with an empty mall", "af_kore", """When the Brookside Mall opened in 1979, twenty thousand people came on the first day.
Last Christmas, fewer than two hundred did.
The building, which covers an area the size of nine soccer fields, now has six shops, a dentist, and a fountain that no longer works.
The town of Kessler has until the summer to decide what to do with it.
Three proposals are on the table.
The first, and the most ambitious, comes from developer Craig Whitlock.
He would tear the mall down, and build nine hundred apartments in its place.
Whitlock emphasizes that the town is short of housing, and that rents have risen by a quarter in three years.
He would pay for the project himself.
Critics have noted, however, that only sixty of the apartments would be offered at a reduced rent, and that the nearest school is already full.
The second proposal has been drawn up by the architect Mei-Lin Cho.
Cho regards demolition as a kind of vandalism.
She calculates that knocking the building down would produce forty thousand tonnes of waste, and she insists that its concrete frame is good for another fifty years.
Her plan would keep the structure, and fill it with a mixture of things, including two hundred apartments, a clinic, a branch of the college, and workshops for small businesses.
The weakness of the plan is money.
Cho estimates the cost at seventy million dollars, and the town would have to find almost half of it.
The third voice belongs to someone who is neither a builder nor an architect.
Raymond Oakes has walked in the mall every morning for eleven years, along with about forty other seniors.
He has no drawings and no budget.
What he has is a list of names, more than three thousand of them, asking the town not to forget what the building already is.
For older people in a cold climate, he says, it is the only public space that is warm, flat, and free.
He does not mind what is built, as long as there is somewhere indoors to walk, and somewhere to sit without having to buy anything.
It would be easy to treat Oakes as a footnote.
Yet his request is the only one that could be combined with either of the others.
Indeed, Cho has already added an indoor walking route to her drawings.
Whitlock has said that he will consider it, but that every metre of hallway is a metre that cannot be rented.
Towns in this position often look for the plan with the fewest problems.
A more useful approach might be to ask what each plan would make impossible.
An apartment block can always be built next to a public space.
Once a public space is gone, though, it is rarely built again.
Kessler has six months to think about that.
The mall took thirty years to empty, and it would be a pity to fill it in a hurry.""",
["The numbers at the start of the report show that the mall|has lost most of its visitors.|is popular only at Christmas. ~ Fewer than 200 came last Christmas.|was never a success. ~ Twenty thousand people came on the first day.|is too small for the town. ~ It is the size of nine soccer fields.|fewer than two hundred did|It went from 20,000 visitors to fewer than 200.",
 "One criticism of Whitlock's plan is that|few of the homes would be affordable.|the town would have to pay for it. ~ He would pay for it himself.|too few apartments would be built. ~ He would build nine hundred.|it would raise rents by a quarter. ~ Rents have already risen by a quarter.|only sixty of the apartments would be offered at a reduced rent|Sixty of nine hundred is very few.",
 "Cho is opposed to tearing down the building because|it would be wasteful.|it is the oldest in the town. ~ It opened in 1979. Nobody says it is the oldest.|she designed it herself. ~ Nobody says this.|it would take fifty years to replace. ~ The frame can last fifty more years.|would produce forty thousand tonnes of waste|The frame is still good, and demolition makes a lot of waste.",
 "The main difficulty with Cho's proposal is that|the town would need to provide a lot of money.|the college is not interested in moving there. ~ Nobody says this.|it does not include any housing. ~ It has two hundred apartments.|the concrete is no longer safe. ~ It is good for another fifty years.|the town would have to find almost half of it|It costs $70 million, and the town must find almost half.",
 "Raymond Oakes would accept any plan that|gives people a free indoor space.|keeps the six shops open. ~ He does not talk about the shops.|repairs the old fountain. ~ The fountain is only a detail at the start.|is supported by three thousand people. ~ That is how many signed his list.|as long as there is somewhere indoors to walk|He wants a warm place to walk and sit without buying anything.",
 "The presenter's view is that the town should|be careful not to lose something it cannot replace.|choose the plan with the fewest problems. ~ The presenter suggests a better way to think.|build the new apartments as quickly as possible. ~ \"It would be a pity to fill it in a hurry.\"|ignore the request made by Oakes. ~ The presenter takes it seriously.|Once a public space is gone, though, it is rarely built again|A public space does not come back."],
"""N Issue: empty Brookside Mall, Kessler, decide by summer
N 1979: 20,000 → now < 200 #1
N WHITLOCK (developer): tear down, 900 apts
N he pays; housing short
N - only 60 cheap, school full #2
N CHO (architect): keep bldg; 40,000 t waste #3
N 200 apts, clinic, college, workshops
N - $70M, town pays ~1/2 #4
N OAKES (walks daily): 3,000 names
N warm, flat, free; walk + sit inside #5
N Cho added walking route; Whitlock: maybe
N Presenter: public space gone = gone; don't hurry ★ #6"""),
V("v6", "Paying people to vote", "am_eric", """In the last local election in the city of Ardmore, just twenty-nine percent of adults voted.
Among those under thirty, the figure was eleven.
Worried by these numbers, the city has asked for ideas, and one of them has divided opinion more sharply than any election could.
Political scientist Vera Lindqvist suggests that every person who votes should receive twenty-five dollars.
She rejects the charge that this is a bribe.
A bribe, she says, tells you how to vote.
This would only tell you that your time has value.
Lindqvist reminds her critics that a trip to vote is not free for everyone.
A lawyer can go at lunch.
A cleaner with two jobs may lose an hour's pay.
In a small trial in a neighbouring town, turnout rose by fourteen points, and the largest increase was among people with the lowest incomes.
Walter Drummond, a former judge, has read the same study, and reached the opposite conclusion.
He does not deny that money brings people through the door.
His concern is what happens to the reason they came.
He compares voting to giving blood.
In several countries, when donors were paid, some of the most faithful of them stopped coming, because an act of generosity had been turned into a small and badly paid job.
Drummond predicts that once people are paid to vote, they will never again do it for nothing.
A third view is that both of them are asking the wrong question.
Isabel Moreau, who organizes activities for young people, says that her members do not stay home because they are poor, or because they are lazy.
They stay home because nobody has ever asked for their opinion between elections.
She describes a skate park that was promised by three mayors in a row, and never built.
After that, she says, twenty-five dollars feels like an insult.
Moreau would prefer to spend the money on a youth council, with a real budget, and real decisions to make.
She believes that people who have won a small argument will turn up for a larger one.
There is some support for each of these positions.
Payments do seem to raise turnout, at least at first, but no trial has lasted for more than two elections.
Youth councils are popular, but nobody has shown that their members go on to vote more often.
The city's own report adds a point that all three have overlooked.
When Ardmore moved its voting day from a Tuesday to a Saturday in 1998, turnout rose by nine points, at no cost at all.
Eight years later, the day was moved back, because the staff had complained about working on weekends.
Before the city buys a solution, it may wish to take another look at one that it already owned.""",
["Lindqvist says that the payment is not a bribe because it|does not influence the choice of the voter.|is too small to matter. ~ She does not say this.|would be given only to people with low incomes. ~ Every person who votes would get it.|has worked in a neighbouring town. ~ The trial worked, but this is not her reason here.|tells you how to vote|A bribe tells you what to choose. This does not.",
 "Lindqvist's example of a lawyer and a cleaner shows that|voting costs some people more than others.|lawyers vote more carefully. ~ She does not say this.|cleaners are not interested in politics. ~ She says they may lose pay.|everyone should have two jobs. ~ Nobody says this.|may lose an hour's pay|The lawyer has free time, but the cleaner loses money.",
 "Drummond mentions blood donors in order to show that|payment can damage people's good intentions.|people will do anything for money. ~ Some of them stopped when they were paid.|giving blood is more important than voting. ~ It is only a comparison.|judges should not discuss money. ~ Nobody says this.|an act of generosity had been turned into|When it became a job, some generous people stopped.",
 "According to Moreau, young people do not vote because they|feel that no one listens to them.|cannot afford to take the time. ~ That is Lindqvist's idea.|are not willing to make an effort. ~ She says they are not lazy.|prefer to spend time at the skate park. ~ The park was never built.|nobody has ever asked for their opinion between elections|Mayors made promises and did not keep them.",
 "Regarding the evidence, the presenter says that|there are gaps in the support for each idea.|payments have been tested for many years. ~ No trial was longer than two elections.|youth councils clearly increase voting. ~ Nobody has shown this.|all three ideas have failed. ~ There is \"some support\" for each one.|no trial has lasted for more than two elections|Each idea has some support, but also something missing.",
 "The presenter ends by recommending that the city should think about|holding elections on the weekend again.|paying its staff more for weekend work. ~ The staff complained, but this is not the advice.|buying a new voting system. ~ \"Before the city buys a solution...\"|asking people to vote in 1998. ~ 1998 is when the day was changed.|moved its voting day from a Tuesday to a Saturday|Saturday voting raised turnout and cost nothing."],
"""N Issue: low voting, Ardmore 29%, under 30 = 11%
N LINDQVIST (pol. sci.) = pay $25
N not bribe, doesn't say who #1
N cleaner loses pay, lawyer doesn't #2
N trial: +14, poor most
N DRUMMOND (ex-judge) = against
N like blood donors: paid → good ones stop #3
N later won't vote for free
N MOREAU (youth): wrong question
N nobody listens; skate park 3 mayors #4
N youth council w/ real budget
N proof weak for all 3 #5
N 1998 Sat voting +9, free; moved back
N Presenter: look at Saturday again ★ #6"""),
V("v7", "Bringing back the wolves", "af_nova", """Nobody has seen a wolf in the Carrigan Hills since 1931.
If a group of scientists has its way, that will change within three years.
Their plan is to release fourteen animals in the northern part of the hills, and to let nature do the rest.
The leader of the project, biologist Neil Abara, says that the hills are out of balance.
Without a predator, the number of deer has grown to five times what the land can support.
The deer eat young trees before they can grow, and without trees, the river banks are crumbling.
Abara admits that hunting could reduce the deer.
What hunting cannot do, he explains, is change the way they behave.
Deer that fear wolves keep moving, and it is this movement that gives the plants a chance to recover.
He is supported by the regional tourist board, which hopes that visitors will pay to hear a wolf at night.
The people who would live closest to the wolves are less romantic about it.
Eileen Garrity keeps six hundred sheep on the eastern side of the hills.
She expects to lose some of them, and says that no scientist has been able to tell her how many.
The project has offered to pay for every animal that is killed.
Garrity replies that this misunderstands how a farm works.
A frightened flock eats less, and produces fewer lambs, and nobody sends a cheque for a lamb that was never born.
She also resents what she calls being educated by people who will go home at five o'clock.
Between these two positions stands Tobias Wren, who has spent his career in regions where wolves did return.
Wren agrees with Abara about the science, but he believes that such projects succeed or fail for other reasons.
In his experience, the number of wolves matters less than who is in the room when the rules are written.
In one valley, farmers were invited to help from the beginning.
They were given dogs, fences, and the right to decide when a dangerous wolf should be removed.
Ten years later, most of them opposed the wolves, but hardly any wished to end the project.
In the next valley, where the decision was simply announced, half of the wolves were illegally shot within two years.
Wren's advice to Abara is therefore unusual.
He tells him to wait.
A delay of two years would cost the project some of its funding, and perhaps some of its staff.
Abara is reluctant, since the river, he says, is not going to wait.
Garrity, for her part, says that she would come to a meeting, if someone asked her to one that had not already been decided.
That may be the most hopeful sentence that anybody has spoken so far.""",
["According to Abara, the main problem in the hills is that|there are too many deer.|hunters have killed most of the animals. ~ He says hunting could reduce the deer.|the river has become too deep. ~ The river banks are crumbling.|the trees are too old. ~ Young trees are eaten.|five times what the land can support|With no wolves, the number of deer grew too much.",
 "Abara believes that wolves are better than hunting because they|make the deer move around.|cost less money. ~ He does not talk about money.|kill more deer. ~ He says the behaviour is what matters.|attract many tourists. ~ The tourist board hopes for this.|Deer that fear wolves keep moving|When the deer move, the plants can grow again.",
 "Garrity is not satisfied with the offer of payment because|it does not cover indirect losses.|it is lower than the price of a sheep. ~ She does not say this.|it would arrive too late. ~ Nobody says this.|it is only for the eastern side. ~ That is where her farm is.|nobody sends a cheque for a lamb that was never born|Frightened sheep have fewer lambs, and nobody pays for that.",
 "Wren's two valleys show that wolves are more accepted when|local people help to make the decisions.|farmers are paid in advance. ~ They got dogs, fences and rights.|only a small number of wolves is released. ~ He says the number matters less.|farmers grow to like them. ~ Most of them still opposed the wolves.|farmers were invited to help from the beginning|In the valley where nobody asked, the wolves were shot.",
 "Wren advises Abara to|delay the project.|choose a different valley. ~ He compares two valleys, but does not say this.|release more animals. ~ Nobody says this.|find new staff and money. ~ These could be lost because of a delay.|He tells him to wait|He should wait two years and talk to people first.",
 "The presenter finds hope in the fact that Garrity|is willing to talk.|has changed her mind about wolves. ~ She has not.|has been invited to a meeting. ~ She says \"if someone asked her\".|agrees with the science. ~ Wren agrees with the science.|she would come to a meeting|She will talk, but only if the decision is still open."],
"""N Issue: bring back wolves, Carrigan Hills, 14 in 3 yrs
N ABARA (biologist) = for
N deer 5x too many #1
N eat trees → river banks fall
N hunting ✗ wolves make deer move #2
N tourist board = for
N GARRITY (600 sheep) = against
N paid per dead sheep, but fewer lambs not paid #3
N doesn't like being "educated"
N WREN (worked w/ wolves) = OK, but wait
N valley 1: farmers helped → OK #4
N valley 2: just told → 1/2 shot
N Wren: wait 2 yrs ★ #5
N Abara: river can't wait
N Garrity would come to meeting = hope #6"""),
V("v8", "Museums and their entrance fees", "af_heart", """On the first of September, the Lanford City Museum did something that most museums only talk about.
It removed its entrance fee.
A year later, the results are in, and like most interesting results, they can be read in more than one way.
The number of visits went up by sixty-two percent.
Director Olivia Tran is delighted.
She says that a museum with a ticket price is a shop, and that a museum without one is a library.
People no longer feel that they have to stay for three hours to get their money's worth.
Office workers come in for ten minutes at lunch, and look at a single painting.
Tran also reports that donations have doubled, although she concedes that they cover less than half of the income that was lost.
The rest is being paid by the city, and that is where the argument begins.
Councillor Dennis Agnew has examined the figures more closely.
He found that visits had risen, but that the number of visitors had not.
To put it another way, many of the people who used to come are simply coming more often.
Three-quarters of them still live in the four wealthiest parts of the city.
Agnew has nothing against art lovers.
But he asks why a family on the east side, who never go, should pay taxes so that a banker can see the same painting twice.
He would bring back the fee, and use the money to take the museum to people who do not come.
One might expect the head of the east side community centre to agree with him.
Fatima Idris does not.
In her opinion, a van full of paintings is a nice afternoon, but it sends a message, which is that the real museum is for somebody else.
Idris thinks that the price was never the true barrier.
She once took a group of teenagers to the museum on a free day.
They were followed from room to room by a guard, and two of them have refused to go back.
What would make a difference, she says, is to hire guards, guides, and designers from her side of the city.
Tran has listened.
In the spring, the museum trained twelve young people from the east side as guides, and paid them.
Their tours are given in five languages, and are full every weekend.
It is too early to draw firm conclusions, but there is one small sign.
In the past two months, for the first time, the share of visitors from the east side has begun to rise.
None of this tells us whether museums should be free.
It does suggest that a price is only the easiest part of the wall to see, and the easiest to take down.""",
["Tran compares a free museum to a library because people|can come in briefly whenever they like.|can borrow the paintings for free. ~ Nobody says this.|must be quiet inside. ~ Nobody says this.|stay for several hours. ~ They no longer feel they must stay for three hours.|Office workers come in for ten minutes at lunch|Without a ticket, a short visit feels fine.",
 "Donations to the museum have|increased, but not enough.|replaced the money from tickets. ~ They cover less than half of it.|fallen since the fee was removed. ~ They have doubled.|come mainly from the city. ~ The city pays the rest.|cover less than half of the income that was lost|They doubled, but the museum still needs city money.",
 "Agnew's study of the figures showed that|the same people were visiting more often.|fewer people were visiting. ~ The number of visitors did not rise. It did not fall.|visitors now came from all parts of the city. ~ Three-quarters are from the richest parts.|the museum had made a mistake in counting. ~ The figures are correct.|the number of visitors had not|More visits, but not more visitors. This difference is the trap.",
 "Idris does not support Agnew's idea because it|suggests that some people do not belong in the museum.|would be too expensive for the city. ~ She does not talk about cost.|would damage the paintings. ~ Nobody says this.|has already been tried on the east side of the city. ~ Nobody says this.|the real museum is for somebody else|A van brings paintings, but it tells people to stay away from the real place.",
 "The story of the teenagers shows that|being made to feel unwelcome is a barrier.|most teenagers are not interested in art. ~ They went, but they were followed.|the free day was too crowded. ~ Nobody says this.|guards are needed in every room. ~ The guard was the problem.|They were followed from room to room by a guard|They could enter for free, but they did not feel welcome.",
 "The presenter's conclusion is that removing the price|is only a first step.|was a mistake. ~ The presenter does not say this.|solved the main problem. ~ It is only \"the easiest part of the wall\".|should be done by all museums. ~ \"None of this tells us whether museums should be free.\"|a price is only the easiest part of the wall|There are other barriers that you can't see so easily."],
"""N Issue: free museum, Lanford, 1 yr: visits +62%
N TRAN (director) = for
N free = library, short visits OK #1
N donations 2x but < 1/2 of loss #2
N city pays rest
N AGNEW (councillor) = bring back fee
N same people come more, 3/4 rich areas #3
N use $ → take museum to people
N IDRIS (east side) = not Agnew's van
N van says "real museum not for you" #4
N price not real barrier; teens followed by guard #5
N hire people from east side
N 12 guides, 5 languages, full; east side up
N Presenter: price = easiest part of wall ★ #6"""),
V("v9", "Should tourists pay more?", "am_puck", """The island of Selby has nine thousand residents.
In July, on any given day, it has thirty-one thousand people.
They come for the cliffs, the lighthouse, and the seabirds, and they leave behind about four million dollars a year, and, in the words of one resident, everything they cannot be bothered to carry home.
This winter, the island council is debating a visitor charge of fifteen dollars a person.
The idea belongs to councillor Hazel Munro.
Munro says that the arithmetic is simple.
Visitors use the water, the roads, and the one small clinic, but the cost is carried by the people who live there.
The charge would raise about two million dollars, which would pay for a new water system.
She stresses that it is not intended to keep anybody away.
That is precisely the complaint of Edwin Fairley, who studies seabirds.
In his judgment, fifteen dollars is either too much or too little.
It will not reduce the crowds, because nobody who has paid four hundred dollars for a hotel will be stopped by the price of a sandwich.
But it will allow the council to feel that it has acted.
Fairley has watched the number of puffins fall by half in twelve years.
He would rather see a limit, of perhaps twelve thousand people a day, whether they are rich or poor.
The owners of hotels and restaurants oppose both ideas, though not for the same reason.
Their representative, Colette Brandt, believes that a charge sends the wrong signal, and she describes a limit as economic suicide.
She points out that the season is only fourteen weeks long.
If the problem is July, she says, then the answer is to make people want to come in May.
Brandt has proposed a spring festival, and lower ferry prices outside the summer.
Munro has some sympathy for this, but she observes that the birds nest in May.
Fairley, unusually, agrees with her.
What do other islands tell us?
A comparable charge on the island of Vestray did not reduce the number of visitors, but it did change their behaviour.
Surprisingly, people who had paid dropped less litter, and asked more questions.
The researchers' explanation was that a guest who has been asked to contribute feels some responsibility for the house.
A strict limit was tried on another island, and abandoned within three years, after tickets began to be sold illegally for ten times the price.
There may be a lesson in that.
None of the three proposals would solve every problem on Selby.
But two of them could easily exist together, for a modest charge in the summer could pay for a better spring, provided that the visitors in May were kept well away from the cliffs.
It is not the kind of idea that wins an election.
It might, however, be the kind that works.""",
["Munro supports the visitor charge because|residents pay for services that visitors use.|the island now has too many hotels. ~ Nobody says this.|it would bring fewer visitors. ~ She says it is not intended to keep people away.|the clinic needs to be closed. ~ Visitors use the clinic.|the cost is carried by the people who live there|She wants visitors to help to pay for water and roads.",
 "Fairley thinks a fifteen-dollar charge would|have no real effect on the crowds.|be too expensive for most families. ~ He compares it to the price of a sandwich.|protect the seabirds. ~ He wants a limit to protect them.|cause hotels to raise their prices. ~ Nobody says this.|It will not reduce the crowds|People who pay $400 for a hotel will also pay $15.",
 "Brandt's solution is to|attract visitors at a different time of year.|limit the number of visitors on each day. ~ That is Fairley's idea.|make the summer season longer. ~ She wants people in the spring, not a longer summer.|raise the price of the ferry. ~ She wants lower prices outside the summer.|make people want to come in May|She suggests a spring festival and cheaper ferries.",
 "One problem with Brandt's idea is that May is when|the birds are raising their young.|the weather is dangerous. ~ Nobody says this.|the hotels are closed. ~ Nobody says this.|the water system is being repaired. ~ The new system is not built yet.|the birds nest in May|Visitors in May could disturb the nests.",
 "On the island of Vestray, visitors who paid a charge|behaved more responsibly.|stayed for a shorter time. ~ Nobody says this.|came in smaller numbers. ~ The number did not fall.|complained about the litter. ~ They dropped less of it.|dropped less litter, and asked more questions|They paid, so they felt responsible, like guests in a house.",
 "The presenter seems to favour|a combination of two proposals.|a strict limit on visitors. ~ It failed on another island.|leaving things as they are. ~ The presenter suggests a plan.|the idea that is most popular with voters. ~ \"It is not the kind of idea that wins an election.\"|two of them could easily exist together|A summer charge could pay for a better spring."],
"""N Issue: $15 visitor charge, Selby island
N 9,000 live there, 31,000/day in July
N MUNRO (councillor) = for: locals pay for visitors #1
N $2M → water system; not to stop people
N FAIRLEY (birds) = too little, crowds same #2
N puffins -1/2; wants limit 12,000/day
N BRANDT (hotels) = against both
N season 14 wks → bring people in May #3
N but birds nest in May #4
N Vestray: charge → less litter, more care #5
N other island: limit failed, illegal tickets
N Presenter: summer charge + better spring ★ #6
N keep May visitors off cliffs"""),
V("v10", "Handwriting in a digital age", "af_aoede", """When was the last time you wrote a whole page by hand?
For most adults, the answer is measured in months.
For a growing number of children, it may soon be never.
The province of Eastmere is considering whether to remove handwriting from its primary schools, and to give the time to typing instead.
The change is supported by Gavin Holt, who advises the province on technology.
Holt regards handwriting as a beautiful skill, like riding a horse.
He believes that it should be available to those who enjoy it, but that it no longer needs to be compulsory.
He estimates that children spend about a hundred and forty hours learning to form letters.
In that time, he says, they could learn to type at the speed at which they think.
He adds that for children with certain difficulties, handwriting is not a skill at all, but a daily humiliation.
Neuroscientist Miriam Adeyemi would like him to slow down.
Her laboratory has recorded the brains of children as they learn new words.
When the children wrote by hand, areas linked to memory were noticeably more active than when they typed.
A month later, they also remembered more of the words.
Adeyemi's explanation is that typing every letter feels the same, whereas writing each one is a different movement, and gives the brain something to hold on to.
She is quick to say what her research does not prove.
It concerns children between five and seven, and it says nothing about teenagers taking notes.
Holt has responded that the difference, although real, was small, and that children could remember as much by other means.
On this point, the two of them are perhaps closer than they sound.
A rather different case is made by Philip Anand, who has spent thirty years in the provincial archive.
Anand is not concerned with memory, but with reading.
He notes that students who have never learned to join their letters often cannot read documents in which others have done so.
He has met history students who needed a computer to read their own grandmother's letters.
A society, he warns, can lose the key to its past in a single generation, without noticing that the door has closed.
Anand does not want children to write beautifully.
He would be content with twenty hours, spread over one year, so that they could at least recognize what they see.
When the province asked parents, sixty-eight percent wished to keep handwriting.
But when the same parents were asked how often they used it themselves, most mentioned only shopping lists and birthday cards.
Perhaps the most sensible suggestion has come from a teacher, who wrote to the province to ask why it had to be one or the other.
Her pupils write in the mornings, and type in the afternoons.
She mentioned that the letter had been written by hand.
She had then typed it, in case nobody could read it.""",
["Holt compares handwriting to riding a horse to suggest that it|is pleasant but no longer necessary.|is difficult to learn at school. ~ He talks about time, not difficulty.|is dangerous for young children. ~ Nobody says this.|should be taught outdoors. ~ Nobody says this.|no longer needs to be compulsory|People may do it because they like it, but it should not be required.",
 "Holt also argues that handwriting lessons can|be painful for some children.|improve a child's typing speed. ~ He wants typing instead.|help children who have difficulties. ~ He says the opposite.|take more time than teachers admit. ~ He gives his own estimate only.|a daily humiliation|For some children, writing by hand makes them feel ashamed every day.",
 "Adeyemi's experiment found that children who wrote by hand|remembered new words better.|learned to read earlier. ~ The study was about remembering words.|could type more quickly later. ~ Nobody says this.|became tired more easily. ~ Nobody says this.|they also remembered more of the words|After a month, they knew more words.",
 "Adeyemi is careful to explain that her results|apply only to a certain age group.|have been proved wrong by Holt. ~ He says the difference is small but real.|are the same for teenagers. ~ She says the study tells us nothing about teenagers.|were taken from another laboratory. ~ It was her own laboratory.|It concerns children between five and seven|The children were five to seven years old.",
 "Philip Anand fears that without handwriting lessons, people will|be unable to read older documents.|forget their family history. ~ He talks about reading letters, not forgetting.|stop writing to their grandparents. ~ The letters are from a grandmother.|write less beautifully. ~ He does not want beautiful writing.|often cannot read documents in which others have done so|They can't read letters that are joined together.",
 "The teacher's letter is used by the presenter to show that|both skills can be taught.|handwriting is difficult to read. ~ That is her joke at the end.|parents do not use handwriting. ~ That was in the survey.|the province does not listen to teachers. ~ Nobody says this.|why it had to be one or the other|Her students write in the morning and type in the afternoon."],
"""N Issue: stop handwriting in primary, Eastmere
N HOLT (tech) = for typing
N like horse riding: nice, not needed #1
N 140 hrs; hard kids = humiliation #2
N ADEYEMI (brain) = slow down
N by hand: memory areas active, more words #3
N only ages 5-7, not teens #4
N Holt: small difference
N ANAND (archive) = keep some
N can't read old letters #5
N 20 hrs in 1 yr enough
N parents 68% keep, but only lists + cards
N teacher: write a.m., type p.m. = both ★ #6"""),
]
