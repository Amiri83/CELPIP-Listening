# Task 5: Discussion. Three speakers (left, middle, right), one recording of 1.5-2 minutes, 8 written sentence completions.
# stem | correct | wrong ~ why it is a trap | wrong ~ why | wrong ~ why | evidence | explanation
# In the notes, 1, 2 and 3 are the speakers from left to right.
TASK = 5
def D(id, title, intro, who, text, qs, notes):
    """who: three of (name, voice)"""
    return dict(id=id, title=title, intro=intro, people=who, secs=[(text, qs)], notes=notes)
SETS = [
D("g1", "The staff picnic", "You will hear a discussion between three co-workers. On the left is Marta, in the middle is Leon, and on the right is Dev. They are planning a staff picnic.",
[("Marta","af_sarah"),("Leon","am_michael"),("Dev","am_puck")], """A: Okay, the picnic. We've got nine hundred dollars, and it has to be in June. Leon, you were going to look at places.
B: I was, and I did. Birch Lake is free on the fourteenth. There's a beach, there's shade, and it's only forty dollars to reserve the shelter.
C: Birch Lake is an hour away, though. Half the warehouse doesn't drive.
B: So we rent a bus.
A: I looked into that last year. A bus is six hundred. That's most of our food money gone before anyone's had a sandwich.
C: What about Lincoln Park? It's right on the train line, and it's free.
B: It's free because it's next to the highway, Dev. We'd be shouting at each other all afternoon.
C: Have you been there since they put the wall up? You can hardly hear it. I take my kids every Sunday.
B: Huh. No, I haven't been in years, to be honest.
A: I like that everyone could get there. Two people told me they skipped last year because of the drive, and I felt bad about that. Is there any shade, though? Carol had to go home early with the heat.
C: That's the one thing. There are only a few trees, and they go fast. You'd have to be there by nine to get a good spot.
A: We could borrow the tents from the sales team. They've got three just sitting in the basement.
B: All right, I'm coming around. But if it's the park, I want real food. With what we're saving, we could get that barbecue truck.
C: Now you're talking. My brother-in-law had them at his wedding. They need two weeks' notice, I think.
A: Then I'd better call them today. Dev, can you go early and hold the place?
C: As long as somebody brings me a coffee.
B: I'll bring the coffee. And I'll apologize to the highway.""",
["Leon first suggests Birch Lake because it|has several attractive features.|is close to the office. ~ Dev says it is an hour away.|costs nothing at all to reserve. ~ The shelter is forty dollars.|was popular last year. ~ Two people skipped last year.|There's a beach, there's shade|He lists the good points: a beach, shade and a low price.",
 "Marta is against renting a bus because|it would use up too much of the budget.|it would take over an hour. ~ The time is Dev's point about the lake.|nobody used the bus last year. ~ She only looked at the price last year.|the warehouse staff prefer to drive. ~ Half of them don't drive.|A bus is six hundred|It costs $600 of their $900.",
 "Dev responds to Leon's complaint about noise by saying that|the situation has improved.|the noise does not bother children. ~ He takes his children, but that is not his point.|the train is louder than the highway. ~ The train is how people get there.|the staff will be shouting anyway. ~ Leon talks about shouting.|Have you been there since they put the wall up|A wall was built, so you can hardly hear the road.",
 "Leon admits that he|does not have recent experience of the park.|has never visited Lincoln Park. ~ He has not been \"in years\", so he went before.|did not look at any places. ~ He did look, and he found Birch Lake.|forgot about the people who don't drive. ~ He does not say this.|I haven't been in years|He was judging the park from old memories.",
 "Marta feels bad because last year|some people could not take part.|she ordered too little food. ~ Nobody says this.|the picnic was cancelled. ~ It took place, but two people did not come.|she had to leave early. ~ Carol left early.|they skipped last year because of the drive|Two people did not come because it was too far.",
 "The problem of shade will be solved by|using equipment that belongs to another team.|arriving at the park before nine. ~ That is for a good spot, but there are few trees.|buying three new tents. ~ They will borrow them.|holding the picnic later, in the cool of the evening. ~ Nobody says this.|borrow the tents from the sales team|The sales team has three tents in the basement.",
 "Leon agrees to the park on the condition that|they spend more on the food.|Dev pays for the barbecue. ~ Dev only knows the truck.|the date is changed. ~ The date is not discussed again.|he can stay away from the highway. ~ He jokes about the highway.|I want real food|\"I'm coming around\" means he is changing his mind, but he wants the barbecue truck.",
 "Right after this discussion, Marta will probably|contact the barbecue company.|go to the park to hold a place. ~ Dev will do that on the day.|ask the sales team for a bus. ~ They have tents, not a bus.|bring Dev a cup of coffee. ~ Leon offers this.|Then I'd better call them today|The truck needs two weeks' notice, so she calls today."],
"""1 $900, June
2 Birch Lake 14th: beach, shade, $40 #1
3 1 hr away, no cars
1 bus $600 ✗ #2
3 Lincoln Park: train, free
2 noisy, hwy
3 wall now, quiet #3
2 not there for yrs #4
1 2 skipped last yr, felt bad #5
3 few trees
1 borrow 3 tents ★ #6
2 OK if real food: BBQ truck #7
3 2 wks notice, goes early
1 calls today #8
2 brings coffee"""),
D("g2", "The group project", "You will hear a discussion between three classmates. On the left is Kofi, in the middle is Renee, and on the right is Paul. They are working on a project about their city's water.",
[("Kofi","am_fenrir"),("Renee","af_kore"),("Paul","am_eric")], """A: So the presentation's on the twentieth. That gives us two weeks. Who's doing what?
B: I'd like to do the interviews. I've already emailed someone at the water plant.
C: Already? We only got the topic yesterday.
B: I know, but she's only in on Tuesdays. If I'd waited, we'd have missed her.
A: No, that's great. I'll take the history part. I like old maps, and the library's got a whole drawer of them.
C: So that leaves me with the statistics. Again.
A: You don't have to. You're just really good at them.
C: I'm good at them because I always end up with them. I was kind of hoping to do the speaking part this time.
B: Really? You told me that you hate talking in front of people.
C: I do. That's sort of the point. I've got job interviews in the spring, and I'd like to be terrible at it here first.
A: Fair enough! Then what if we all speak, five minutes each, and Renee does the numbers with me? I'm slow, but I can add.
B: I'm okay with that. But Professor Hale said that one person has to give the introduction and the conclusion. She doesn't like it when it jumps around.
C: Then I'll do those two. That's only about three minutes, and I can write it out.
A: Don't read it, though. She took marks off the last group for reading.
C: Then I'd better start practising on my cat.
B: One thing worries me. Last time, we put the slides together the night before, and I was up until three.
A: That was my fault. I sent you mine at midnight.
B: I wasn't going to say anything. But could we have everything in by the seventeenth?
A: You'll have mine on the sixteenth. I owe you that.
C: And I'll bring the food on the seventeenth, and we'll run through it out loud.
B: Not the cat, though. I'm allergic.""",
["Renee contacted the water plant quickly because|the person she needs is rarely there.|she was told the topic early. ~ They all got the topic yesterday.|the project is due in a few days. ~ They have two weeks.|she wants to work at the plant. ~ Nobody says this.|she's only in on Tuesdays|The woman works there only one day a week.",
 "Paul is unhappy at first because he|is given the same job every time.|finds statistics too difficult. ~ He is good at them.|wanted to do the interviews. ~ Renee wants those.|missed the last meeting. ~ Nobody says this.|So that leaves me with the statistics. Again|The word \"Again\" shows that he is tired of it.",
 "Paul wants to speak in the presentation in order to|prepare for something later.|show that he is not nervous. ~ He says he hates speaking.|get a better mark than Kofi. ~ Nobody says this.|please Professor Hale. ~ She has rules, but that is not his reason.|I've got job interviews in the spring|He wants to practise before his interviews.",
 "Kofi suggests that the statistics should be|shared by him and Renee.|left out of the presentation. ~ Nobody says this.|done by Paul one more time. ~ He says Paul does not have to.|checked by the professor. ~ Nobody says this.|Renee does the numbers with me|Kofi and Renee will do the numbers together.",
 "According to Renee, Professor Hale prefers|one person to open and close the talk.|three speakers of equal length. ~ That was Kofi's idea.|a talk with many different speakers. ~ She does not like it to jump around.|students who write out their words. ~ She takes marks off for reading.|one person has to give the introduction and the conclusion|The same person should begin and end.",
 "Kofi warns Paul that he should not|read his part aloud from a page.|speak for more than three minutes. ~ Three minutes is only the length.|practise at home. ~ Paul jokes about practising on his cat.|change what he has written. ~ Nobody says this.|Don't read it, though|The last group lost marks for reading.",
 "Last time, Renee had to work late because|Kofi was slow to send his part.|she forgot about the slides. ~ She was waiting for them.|Paul did not finish the statistics. ~ Nobody says this.|her computer stopped working. ~ Nobody says this.|I sent you mine at midnight|Kofi says it was his fault.",
 "On the seventeenth, the group will|practise the whole presentation.|give the presentation in class. ~ That is on the twentieth.|start to make the slides. ~ Everything must be ready by then.|meet the woman from the water plant. ~ She works on Tuesdays.|we'll run through it out loud|\"Run through\" means practise from start to end."],
"""1 talk on 20th, 2 wks
2 interviews; plant woman only Tue #1
1 history, old maps
3 statistics again ✗ #2
3 wants to speak: job interviews #3
1 all speak 5 min
1 numbers: me + Renee ★ #4
2 Prof Hale: 1 person intro + end #5
3 I do intro + end
1 don't read! marks off #6
2 last time up till 3 a.m.
1 my fault, sent at midnight #7
2 all in by 17th
3 17th: food + practise ★ #8
2 no cat, allergic"""),
D("g3", "The noisy courtyard", "You will hear a discussion between three neighbours. On the left is Bev, in the middle is Omar, and on the right is Linda. They are talking about the courtyard of their building.",
[("Bev","af_bella"),("Omar","am_onyx"),("Linda","af_nova")], """A: Thanks for coming down. So, the courtyard. I've had four complaints about the basketball hoop this week.
B: Four complaints, or one person four times?
A: Well, three of them were Mr. Haskett.
C: He works nights, Omar. He's trying to sleep at four in the afternoon, and there's a ball going bang, bang, bang under his window.
B: I get that. But my boys are eleven and thirteen, and if they're not down here, they're on their phones. I fought for a year to get that hoop.
C: I'm not saying take it down. I'd hate that. I used to watch my own kids from that window.
A: What if we had hours? Say, after five.
B: In the winter, it's dark at five.
A: Oh, right. I'm only thinking about summer.
C: What about moving it? There's that corner by the garages. There's nobody above it but the storage rooms.
B: Cars go through there, Linda. I wouldn't let them play there.
C: Only on weekday mornings, though. By three, they're all parked.
B: Hmm. All but the delivery van.
A: We could put a chain across. We did that for the paving, and nobody minded.
B: You know what, a chain might work. And honestly, the ground's flatter over there. They're always complaining about that slope.
C: So who's going to talk to Mr. Haskett? He's not exactly my biggest fan, since the thing with the bicycle.
B: I'll go. I've never actually spoken to him. I think I'd like him to know that they're good kids.
A: Take one of them with you.
B: Oh, that's smart. The little one. Nobody can stay mad at the little one.
A: I'll have to ask the owner before we move anything. She'll want to know what it costs.
C: It's four bolts. My son-in-law will do it for a beer.
A: Then I'll tell her it's free. I don't think I'll mention the beer.""",
["Omar's question about the complaints suggests that he|thinks the number may be misleading.|has complained about the noise himself. ~ He defends the boys.|did not know there was a problem. ~ He is not surprised by it.|believes Bev is not telling the truth. ~ He only questions how many people complained.|Four complaints, or one person four times|One person complained three times, so four sounds like more than it is.",
 "Mr. Haskett is bothered by the noise because he|sleeps during the day.|works at home in the afternoon. ~ He works at night.|has young children. ~ Omar has children.|lives above the garages. ~ Only storage rooms are above the garages.|He works nights|He sleeps in the afternoon.",
 "Omar wants to keep the hoop mainly because|it keeps his sons active.|he paid for it himself. ~ He \"fought\" for it. He does not say he paid.|Linda's children still use it. ~ Her children used to play there.|it makes the building worth more. ~ Nobody says this.|if they're not down here, they're on their phones|Without it, they would only use their phones.",
 "Bev's idea about hours would not work because|there is not enough light in the winter.|Mr. Haskett has to leave for work at five. ~ Nobody says when he leaves.|the boys finish school too late. ~ Nobody says this.|the cars come back after five. ~ The cars are parked by three.|In the winter, it's dark at five|After five there is no light in the winter.",
 "Omar's first objection to the corner by the garages is about|his children's safety.|the slope of the ground. ~ The slope is in the present place.|the distance from his window. ~ Nobody says this.|the cost of moving the hoop. ~ The cost comes later.|Cars go through there|He is afraid of the cars.",
 "Omar finally accepts the new place because|access can be blocked, and the ground is better.|the delivery van will stop coming to the building. ~ The van is a problem. The chain is the answer.|Linda promises to watch the boys. ~ She does not promise this.|the owner has already agreed. ~ Bev still has to ask her.|a chain might work|A chain stops cars, and the ground is flatter.",
 "Linda does not want to speak to Mr. Haskett because|they had a problem in the past.|she has never met him. ~ That is Omar.|she agrees with him about the noise. ~ She understands him, but that is not the reason.|he sleeps when she is at home. ~ Nobody says this.|not exactly my biggest fan|\"He's not my biggest fan\" means he does not like her.",
 "What Bev will not tell the owner is that|someone will be rewarded for the work.|the hoop is going to be moved. ~ She must ask about this.|Mr. Haskett has complained. ~ She does not say this.|the work needs only four bolts to finish. ~ That is why it is cheap.|I don't think I'll mention the beer|She will say it is free, but the son-in-law gets a beer."],
"""1 4 complaints, hoop
2 1 person x4? #1
1 3 = Mr. Haskett
3 he works nights #2
2 boys 11, 13, off phones #3
1 only after 5?
2 winter dark at 5 ✗ #4
3 move to garage corner
2 cars! not safe #5
3 cars parked by 3
1 chain
2 OK, flatter too ★ #6
3 Haskett doesn't like me #7
2 I go, w/ little one
1 ask owner: free (not beer) #8"""),
D("g4", "The bakery window", "You will hear a discussion between three people who run a bakery together. On the left is Hugo, in the middle is Anya, and on the right is Tess.",
[("Hugo","am_adam"),("Anya","af_heart"),("Tess","af_jessica")], """A: Okay, I'll say it. I think we should stop making the sourdough.
B: Hugo! It's the first thing we ever sold.
A: I know, and I love it. But it takes two days, and we throw out a third of it. I did the math last night.
C: He's not wrong about the waste. I'm the one who carries it out.
B: That's in the summer, though. In the winter, there's a line for it.
A: There was a line. Before the supermarket started making its own.
B: You can't call that sourdough. It's a sponge with a costume on.
C: What if we only made it on Fridays and Saturdays? People would know when to come.
A: I'd still have to feed the starter every day. The work's in the starter, not in the baking.
C: Oh. I didn't realize that. I thought it was the oven time.
B: Then let me look after the starter. I'm here at five, anyway.
A: You've got enough to do. You nearly fell asleep in the icing on Tuesday.
B: That was one time!
C: Can I say what I'm really worried about? It's not the bread. It's that people walk past. I stood across the street yesterday for an hour, and forty people looked in, and six came through the door.
A: Six? Out of forty?
C: The window's full of cake boxes. Nobody can see that we bake here.
B: She's right. When I was little, I used to stand outside Moretti's, just to watch him roll out the dough.
A: So we put the bread table in the window?
C: You put yourself in the window. You're the show, Hugo.
A: I'm not wearing a hat.
B: You're absolutely wearing a hat. And if they see you making sourdough, they'll buy sourdough.
A: Hm. Fridays and Saturdays, then. For two months. And if I'm still throwing it out, we stop.
B: Two months. Deal. I'll move the boxes tonight.
C: And I'll go back across the street, and count again.""",
["Hugo wants to stop making sourdough because it|takes a lot of time and does not all sell.|is no longer popular with the owners. ~ He says he loves it.|costs more than the supermarket's bread. ~ He does not compare prices.|needs an oven they do not have. ~ Nobody says this.|it takes two days, and we throw out a third of it|Two reasons: two days of work, and a lot of waste.",
 "Anya believes that the waste|happens only at certain times of the year.|is caused by poor baking. ~ Nobody says this.|is less than Hugo says. ~ She does not question his number.|began when they moved the cake boxes. ~ She will move the boxes tonight.|That's in the summer, though|She says in the winter there is a line for it.",
 "Anya's opinion of the supermarket's bread is|very low.|better than she expected. ~ She laughs at it.|mixed. ~ She says nothing good about it.|the same as Tess's. ~ Tess does not give an opinion.|It's a sponge with a costume on|She means it is not real sourdough.",
 "Tess's first idea does not help much because|the daily work would stay the same.|customers prefer to shop on weekdays. ~ Nobody says this.|the oven is busy on Fridays. ~ She thought the oven was the problem.|Anya is too tired on weekends. ~ She was tired on Tuesday.|I'd still have to feed the starter every day|The starter needs care every day, even if they bake twice a week.",
 "Hugo does not accept Anya's offer because he|thinks she is already working too hard.|does not trust her with the bread starter. ~ He is worried about her, not the bread.|wants Tess to do it instead. ~ Nobody says this.|starts work earlier than she does. ~ She is there at five.|You've got enough to do|She nearly fell asleep at work.",
 "What concerns Tess the most is that|few of the people who pass come in.|the cake boxes are too expensive. ~ The boxes block the view.|the shop opens too late. ~ Nobody says this.|other bakeries are opening nearby. ~ Moretti's is a memory from Anya's childhood.|forty people looked in, and six came through the door|She counted: only six of forty came in.",
 "Anya talks about Moretti's in order to|support the idea of baking in view.|suggest a new recipe. ~ Nobody says this.|explain where she learned to bake. ~ She only watched.|complain about another business. ~ It is a happy memory.|just to watch him roll out the dough|Watching the baker made her stop, so it can work for them.",
 "In the end, the three agree to|test the bread for a limited time.|stop selling sourdough in two months. ~ Only if it still does not sell.|make sourdough every day. ~ Only on Fridays and Saturdays.|hire someone for the front window. ~ Hugo will be in the window.|For two months. And if I'm still throwing it out, we stop|It is a trial of two months."],
"""1 stop sourdough: 2 days, 1/3 waste #1
2 no! waste only in summer #2
1 supermarket makes it
2 theirs = sponge, bad #3
3 only Fri + Sat?
1 starter every day anyway #4
2 I do starter
1 ✗ you're too tired #5
3 real worry: 40 look, 6 come in #6
3 window = boxes
2 Moretti: watched dough #7
3 Hugo in window
1 Fri + Sat, 2 months test ★ #8
2 moves boxes
3 counts again"""),
D("g5", "Coaching trouble", "You will hear a discussion between three parents who help with a children's soccer team. On the left is Simon, in the middle is Grace, and on the right is Walt.",
[("Simon","am_liam"),("Grace","af_aoede"),("Walt","am_echo")], """A: Before the kids get here, can we talk about Saturday's game? I've had a message from Jamie's mom.
B: Let me guess. He didn't play enough.
A: Nine minutes. She timed it.
C: He's not very strong, Simon. We were only up by one.
B: They're eight, Walt. They think the score is a kind of weather.
C: My son doesn't. He was in tears after the last one.
B: Because they lost, or because you were quiet all the way home?
C: Ouch. Okay. Maybe a bit of both.
A: The league's rule is that everyone plays half the game. I looked it up. So she's right, whatever we think of it.
C: Is it? I honestly thought that was for the six-year-olds.
A: It changes at ten.
B: So we've been breaking the rule since April. That's embarrassing.
A: The trouble is, I can't keep track. I'm shouting, I'm tying shoes, and I lose count of who's on.
B: Then let's not leave it to your memory. I'll make a chart. Two groups, and they switch every six minutes, no matter what.
C: Even if it's a close game?
B: Especially if it's a close game.
C: Hm. Can I at least decide who's in which group? If all the strong ones are together, we'll lose by ten, and that isn't fun for anybody, Jamie included.
B: That's actually a good point. Mix them up. You know them better than I do.
A: And who's going to watch the clock? I can't.
B: What about Jamie's mom? She's obviously got a stopwatch.
A: Ha! You know, I think she'd love to be asked.
C: She'll have us all running in circles.
A: I'll phone her tonight. I was dreading it, but now I've got something nice to say.
B: Start with sorry, though.
A: I was going to start with sorry.""",
["Jamie's mother contacted Simon because her son|did not get much time on the field.|was hurt in the game on Saturday. ~ Nobody says this.|was crying after the game. ~ That was Walt's son.|wants to leave the team. ~ Nobody says this.|Nine minutes. She timed it|He played only nine minutes.",
 "When Grace says the score is \"a kind of weather\", she means that the children|do not take it very seriously.|play badly whenever it rains. ~ She is not talking about rain.|worry about it too much. ~ She means the opposite.|cannot count the goals. ~ It is about caring, not counting.|They think the score is a kind of weather|For them it just happens, like the weather.",
 "Grace suggests that Walt's son was sad partly because of|his father's behaviour.|Jamie's mistakes. ~ Nobody blames Jamie for this.|the time he spent on the bench. ~ Nobody says this.|something that Simon said. ~ Simon is not mentioned here.|because you were quiet all the way home|Walt was silent in the car, and his son felt it.",
 "Walt believed that the rule about playing time|applied only to younger children.|was changed in April. ~ They have broken it since April.|started only at the age of ten. ~ It changes at ten. That is Simon's information.|did not exist. ~ He knew about it, but not for this age.|I honestly thought that was for the six-year-olds|He thought it was only for six-year-olds.",
 "Simon has not followed the rule because he|has too many things to do at once.|disagrees with the league. ~ He says she is right.|wants to win close games. ~ That is Walt's concern.|did not read the chart from Grace. ~ She has not made it yet.|I lose count of who's on|He is shouting and tying shoes, so he forgets.",
 "Walt asks to choose the groups so that|both groups will be about equal.|the strongest players can stay together. ~ He wants the opposite.|his own son can play more. ~ Nobody says this.|Jamie will not have to play. ~ He says it would not be fun for Jamie.|If all the strong ones are together, we'll lose by ten|He wants to mix strong and weak players.",
 "The three decide to ask Jamie's mother to|keep track of the time.|coach one of the groups. ~ Walt chooses the groups. They do not ask her to coach.|make a chart of the players. ~ Grace will make it.|stop sending messages. ~ They want her help.|who's going to watch the clock|She timed her son, so she can time the game.",
 "By the end, Simon's attitude to the phone call is|more positive than before.|angrier than before. ~ He is happier now.|the same as before. ~ He was dreading it, but now he is not.|one of complete surprise. ~ Nobody is surprised.|I was dreading it, but now I've got something nice to say|\"Dreading\" means he did not want to do it at all."],
"""1 Jamie's mom: 9 min only #1
3 not strong, close game
2 they're 8, don't care about score #2
3 my son cried
2 b/c you were quiet? #3
1 rule: all play 1/2 game
3 thought = 6 yr olds #4
1 changes at 10
1 too busy, lose count #5
2 chart: 2 groups, 6 min
3 I mix strong + weak ★ #6
1 clock? → Jamie's mom ★ #7
1 calls tonight, happier #8
2 say sorry first"""),
D("g6", "The late train", "You will hear a discussion between three friends at a train station. On the left is Carla, in the middle is Ben, and on the right is Yusuf. They are on their way to a concert.",
[("Carla","af_sarah"),("Ben","am_puck"),("Yusuf","am_onyx")], """A: It's just gone up to fifty minutes. It was twenty when we got here.
B: So we'd get in at seven forty. And the doors close at eight.
C: The doors close, but they never start on time. When I saw them in Ottawa, they came on at nine.
A: That was a bar, Yusuf. This is a concert hall. They shut the doors, and you stand in the hallway until the break.
B: Can we drive? We could still make it if we left now.
A: In whose car? Mine's at the shop, and you came on a bicycle.
C: My sister might lend me hers. She lives ten minutes from here. But she's going to want to know why I never brought back the last thing I borrowed.
B: What was the last thing?
C: Her other car.
A: No. We're not doing that. What about the bus? There's one at ten past, from the other side of the street.
B: It takes two hours, though, doesn't it? It stops at every farm.
A: Not the express. I took it at Thanksgiving. It's an hour and fifteen.
C: So it gets in at seven twenty-five. That's before the train.
B: If the train even comes. Fifty minutes means they've no idea.
A: What about our tickets for this? They were thirty-four dollars each.
B: You get your money back if it's over an hour. I read the sign while Yusuf was buying his sandwich.
A: But it's only fifty.
B: Give it five minutes.
C: I'd sooner lose thirty-four dollars than miss the first song. That's the one I learned guitar for.
A: You play guitar?
C: I said I learned it for that. I didn't say I'd learned it.
B: Okay, look, it's three minutes past. Let's go and stand at the bus stop. I'll run back in and check the board at the last second.
A: Fine. But if you miss the bus because you're looking at the train, we're not waiting.
B: That seems fair.
C: And I'm keeping your ticket.""",
["Carla mentions that this is a concert hall to show that|being late would be a serious problem.|the seats will be more comfortable. ~ Nobody talks about the seats.|the music will be quieter. ~ Nobody says this.|the show will not start until nine. ~ That was Yusuf's experience in a bar.|They shut the doors, and you stand in the hallway|In a concert hall, late people must wait outside.",
 "Ben suggests driving, but the problem is that|none of them has a car there.|it would take longer than the train. ~ He thinks they could still make it.|the roads are closed. ~ Nobody says this.|Carla is too tired to drive. ~ Her car is being repaired.|In whose car|Carla's car is at the shop, and Ben came by bike.",
 "Yusuf is probably not the best person to ask his sister for a car because he|did not return one that he borrowed.|had an accident in her other car. ~ Nobody says this.|lives too far from her. ~ She lives ten minutes away.|does not know how to drive. ~ Nobody says this.|Her other car|The last thing he borrowed was her other car!",
 "Ben is wrong about the bus because he|does not know there is a faster one.|thinks it leaves from another street. ~ Carla says where it leaves from.|has read the wrong sign. ~ The sign was about refunds.|took it at Thanksgiving. ~ Carla took it.|Not the express|There is an express that takes 1 hour 15 minutes.",
 "Compared with the train, the express bus should arrive|a little earlier.|at the same time. ~ 7:25 is before 7:40.|a little later. ~ It is before the train.|after the doors have closed. ~ The doors close at eight.|That's before the train|The bus arrives at 7:25 and the train at 7:40.",
 "Passengers can get their money back if the train|is more than an hour late.|is more than fifty minutes late. ~ Fifty minutes is the delay now.|arrives after eight o'clock. ~ Eight is when the doors close.|is replaced by a bus. ~ Nobody says this.|You get your money back if it's over an hour|Ben thinks the delay will soon be over an hour.",
 "From what Yusuf says about the guitar, we can tell that he|did not learn to play it very well.|is going to play at the concert. ~ He is only going to listen.|has played since he was a child. ~ Nobody says this.|does not like the first song. ~ It is his favourite reason to go.|I didn't say I'd learned it|He started to learn, but he did not succeed.",
 "At the end, Ben will|look at the train information one more time.|stay behind at the station and take the train. ~ He will take the bus with them.|ask for his money back. ~ He does not have time for that now.|give his concert ticket away. ~ Yusuf only keeps it as a joke.|I'll run back in and check the board|He will check the board just before the bus leaves."],
"""1 train +50 min (was 20)
2 arrive 7:40, doors 8
3 bar in Ottawa: started 9
1 hall: shut out if late! #1
2 drive? 1 no car ✗ #2
3 sister's car: never gave back last one #3
1 bus 10 past, across st
2 2 hrs? 1 express 1:15 #4
3 bus in 7:25 = before train #5
2 refund if over 1 hr #6
3 1st song; guitar, not good #7
2 checks board, then bus ★ #8
1 won't wait"""),
D("g7", "A name for the café", "You will hear a discussion between three people who are opening a café. On the left is Ingrid, in the middle is Sam, and on the right is Noor.",
[("Ingrid","af_kore"),("Sam","am_michael"),("Noor","af_nova")], """A: The sign maker needs the name by Friday, and we've got forty-one on this list. Can we please get it down to three?
B: I still like The Second Cup of Tea.
C: It's lovely, Sam, but it's too long. People will just call it the tea place. And we sell coffee.
B: What about just Second?
A: Then they'll ask who came first. What's wrong with Harbour Street Café? It's clear, it tells you where we are.
C: It's a bit dull, isn't it? And what if we move? Or open another one?
A: Noor, we haven't sold a muffin yet.
C: I'm only saying. My uncle called his shop Main Street Books, and then the rent went up. Now it's on Oak, and he explains it to somebody every single day.
B: That's a good story, though. People remember him.
A: Okay. So nothing with a street in it. What about our names?
B: Ingrid, Sam and Noor. It sounds like a law firm.
C: What about the building? It used to be a post office. The old brass letter slots are still on the back wall.
B: Oh! I'd forgotten about those. We could put the menus in them.
A: So, The Post Office?
C: Somebody will come in with a parcel.
B: The Letter Box. No. The Dead Letter.
A: I'm not eating a sandwich at The Dead Letter.
C: Return to Sender?
A: That's what you say when the food's bad.
B: What about Postmark? It's short, it's got a bit of history, and it could go on a cup. A little round stamp.
C: Postmark. I like that. You could stamp the date on the bags.
A: I have to admit, that's better than mine. Is it taken?
C: Give me a second. There's a Postmark in Ireland. It's a wedding planner.
A: I think we're safe from the Irish weddings. Let me sleep on it, though. I always love things at five o'clock and hate them at breakfast.
B: But if you still like it in the morning?
A: Then I'll call the sign maker before either of you can change your minds.""",
["The three need to decide quickly because|a sign has to be ordered.|the café opens on Friday. ~ Friday is when the sign maker needs the name.|another business wants the name. ~ Nobody says this.|the list keeps getting longer. ~ It is long, but that is not the reason.|The sign maker needs the name by Friday|The sign maker is waiting for the name.",
 "Noor's objection to The Second Cup of Tea is that it|is long and gives the wrong idea.|is already used by another café. ~ Nobody says this.|reminds her of her uncle's shop. ~ Her uncle has a bookshop.|makes people ask who came first. ~ Ingrid says this about \"Second\".|People will just call it the tea place|It is too long, and they sell coffee.",
 "Ingrid likes the name Harbour Street Café because it|gives useful information.|sounds exciting. ~ Noor says it is dull.|reminds people of the past. ~ That is Postmark.|would look good on a cup. ~ Sam says this about Postmark.|It's clear, it tells you where we are|It tells people the location.",
 "When Ingrid says \"we haven't sold a muffin yet\", she means that Noor is|thinking too far ahead.|spending too much money. ~ They do not talk about money.|not working hard enough. ~ She does not mean this.|wrong about the menu. ~ They do not talk about the menu here.|Noor, we haven't sold a muffin yet|It is too early to think about moving or a second café.",
 "Noor's uncle has a problem because his shop|is no longer on the street in its name.|has the same name as another one. ~ Nobody says this.|is losing customers. ~ Sam says people remember him.|had to close when the rent went up. ~ It moved. It did not close.|Now it's on Oak|It is called Main Street Books, but it moved to Oak.",
 "The building gives them an idea because it|was once used for mail.|was owned by a law firm. ~ That is Sam's joke about their names.|has a famous clock. ~ Nobody says this.|is the oldest on the street. ~ Nobody says this.|It used to be a post office|The old letter slots are still there.",
 "The three do not seem worried that the name Postmark|is used by a business in another country.|is difficult to spell. ~ Nobody says this.|might make people bring parcels. ~ That was about The Post Office.|was suggested by a wedding planner in Ireland. ~ Sam suggested it.|There's a Postmark in Ireland|It is a wedding planner in Ireland, so it is not a problem.",
 "Ingrid wants to wait until the next day because she|knows that she often changes her mind.|wants to ask her family. ~ Nobody says this.|prefers the name that she suggested. ~ She says Postmark is better.|has not seen the sign yet. ~ The sign is not made.|I always love things at five o'clock and hate them at breakfast|She may not like it in the morning."],
"""1 name by Fri, sign maker #1
2 Second Cup of Tea
3 ✗ too long, we sell coffee #2
1 Harbour St Café: clear, where #3
3 dull; what if we move?
1 too early for that #4
3 uncle: Main St Books now on Oak #5
2 our names = law firm
3 bldg = old post office #6
1 Dead Letter ✗
2 POSTMARK ★ short, on cup
3 1 in Ireland, weddings, OK #7
1 sleep on it, changes mind #8
1 calls sign maker tmrw"""),
D("g8", "The office plants", "You will hear a discussion between three people who share an office. On the left is Victor, in the middle is Dana, and on the right is Felix.",
[("Victor","am_eric"),("Dana","af_bella"),("Felix","am_fenrir")], """A: Has either of you looked at the big fern lately? It's gone yellow.
B: I watered it on Monday.
C: I watered it on Tuesday.
A: Oh, no. I watered it this morning.
B: So we've drowned it.
C: I thought nobody else was doing it! It's been on my calendar since Janet left.
B: It's on mine, too. She asked me on her last day. She must have asked all of us.
A: That's so like her. She never did trust just one person with anything.
C: Can it be saved? She's coming back to visit on the thirtieth. She raised that thing from a leaf.
B: I looked it up. You're supposed to take it out of the pot, cut off the soft roots, and let it dry for a day.
A: In here? There'd be mud all over the carpet.
B: I'll take it home. I've got a balcony. And I've got a week off, starting tomorrow.
C: Are you sure? You killed a cactus, Dana.
B: I didn't kill it. I left it with my brother.
A: What if we just bought another one? I saw some at the garden centre, exactly the same size. She'd never know.
C: She'd know. She used to talk to it. She'd say one word, and it'd be the wrong fern.
B: And I'd feel terrible. No, let's try to fix it first. If it's dead by the twenty-fifth, we'll tell her the truth.
A: The truth being that three people loved it too much.
C: That's not a bad line, actually. Put it on a card.
B: And after that, we need a system. One person. One plant.
A: I'll take the fern. I sit closest to it.
C: Then I'll have the little ones by the window. They're nearly impossible to hurt.
B: And what do I get?
A: You get a week off.
C: And no cactus.""",
["The fern is in bad condition because it has|been given too much water.|not been watered since Janet left. ~ It was watered three times this week.|been moved away from the window. ~ The small plants are by the window.|been left in a cold room. ~ Nobody says this.|So we've drowned it|Three people watered it in the same week.",
 "The mistake happened because each of them|believed they were the only one responsible.|forgot to check the calendar. ~ It was on their calendars.|thought that Janet would come back and do it. ~ Janet has left.|wanted to help the others. ~ They did not know about the others.|I thought nobody else was doing it|Janet asked all three, but she did not tell them.",
 "What Victor says about Janet suggests that she was|careful to make sure that things got done.|difficult to work with. ~ He is not complaining.|not very interested in the office plants. ~ She grew the fern from a leaf.|always late for work. ~ Nobody says this.|She never did trust just one person with anything|She asked three people to be safe.",
 "Victor does not want to treat the fern in the office because|it would make a mess.|it would take a week. ~ It needs one day to dry.|the balcony is too small. ~ The balcony is at Dana's home.|the smell would be unpleasant. ~ Nobody says this.|There'd be mud all over the carpet|The mud would be on the carpet.",
 "Felix questions Dana's offer because|a plant in her care died before.|she is going away for a week. ~ She has a week off, at home.|her brother does not like plants. ~ She only left the cactus with him.|she lives too far from the office. ~ Nobody says this.|You killed a cactus, Dana|He is worried because of the cactus.",
 "Felix is against buying a new fern because|Janet would notice the difference.|the garden centre is too expensive. ~ Nobody talks about the price.|they cannot find one of the same size. ~ Victor saw one of the same size.|a new plant would also die. ~ Nobody says this.|She'd know. She used to talk to it|She knows her fern very well.",
 "If the fern does not get better, they plan to|be honest with Janet.|give Janet a cactus. ~ The cactus is a joke about Dana.|cancel Janet's visit. ~ Nobody says this.|replace it before the thirtieth. ~ They decide against this.|we'll tell her the truth|They will tell her and perhaps write a card.",
 "In the future, the plants will be looked after by|one person for each group of plants.|Dana, during her week off. ~ She takes only the fern home now.|all three of them together. ~ That was the cause of the problem.|a company that Victor will call. ~ Nobody says this.|One person. One plant|Victor takes the fern, and Felix takes the small ones."],
"""1 fern yellow
2 watered Mon
3 watered Tue / 1 today → too much #1
3 thought only me #2
2 Janet asked all of us
1 Janet careful, trusts nobody alone #3
3 she visits 30th
2 take out, cut roots, dry
1 not here, mud ✗ #4
2 my balcony, wk off
3 you killed cactus #5
1 buy same one?
3 ✗ she'd know #6
2 dead by 25th → tell truth ★ #7
1 I take fern
3 I take small ones #8"""),
D("g9", "Moving Grandpa's piano", "You will hear a discussion between two sisters and their brother. On the left is Claire, in the middle is Joel, and on the right is Amy. They are talking about their grandfather's piano.",
[("Claire","af_aoede"),("Joel","am_adam"),("Amy","af_jessica")], """A: The new people get the keys on the first, so the piano has to go somewhere by then. Joel, you've got the biggest place.
B: I've got the biggest place, on the third floor, with no elevator.
C: I'd take it in a second. I'm the only one who plays. But I've measured my wall four times, and it's never going to fit.
A: So do we sell it? I had someone look at it. He offered two hundred dollars.
C: Two hundred! Grandpa paid for that with a whole summer of work.
A: I know what it means, Amy. I'm just telling you what the man said. It needs new strings, and there's a crack in the wood.
B: What about the school? They've been asking for instruments. It was in the newsletter.
C: Our old school? Where Mom taught?
B: They've got a new music room. They'd even send a truck.
A: That's a really nice idea. But would they want it with a crack?
B: I asked. I hope that's okay. The crack doesn't matter if it isn't in the main board, and it isn't.
C: You asked already? Without telling us?
B: I asked a question, Amy. I didn't sign anything.
C: No, I know. Sorry. It's just all going so fast. We sold the house in nine days.
A: It is fast. I keep finding myself driving there after work.
B: Look, they said one more thing. If we give it to them, you could play it. They need somebody on Thursday afternoons, to help with the choir.
C: Me? In front of children?
A: You'd be wonderful.
C: I'd be terrified. But I'd get to see it every week.
B: That's what I was thinking.
A: And could we put his name on it? Just something small.
B: A little brass plate. I'll pay for that.
C: Then yes. I think he'd like the noise.
A: He'd say they were all out of tune.
C: And then he'd stay for the whole concert.""",
["The piano must be moved soon because|the house has been sold.|Joel is moving to the third floor. ~ He already lives there.|the school needs it by the first. ~ The new owners come on the first.|it is being damaged by the cold. ~ Nobody says this.|The new people get the keys on the first|The new owners get the house on the first.",
 "Joel cannot take the piano because|it would be too hard to get it upstairs.|his place is too small. ~ He has the biggest place.|he does not know how to play. ~ Amy is the only player, but this is not his reason.|his neighbours would complain about the noise. ~ Nobody says this.|on the third floor, with no elevator|There is no elevator to the third floor.",
 "When Amy hears the price that was offered, she is|offended.|relieved. ~ She is not happy about it.|curious. ~ She does not ask about it.|amused. ~ She is not joking.|Two hundred! Grandpa paid for that|She thinks it is far too little for something so important.",
 "Claire defends herself by saying that she|is only passing on information.|never wanted to sell the piano. ~ She asked if they should sell it.|knows more about pianos than Amy. ~ Amy is the one who plays.|has already refused the offer. ~ Nobody says this.|I'm just telling you what the man said|She is repeating the man's words, not her own opinion.",
 "Joel learned from the school that the crack|is not a serious problem.|must be repaired first. ~ Nobody says this.|is in the main board. ~ It is not in the main board.|makes the piano unsafe. ~ Nobody says this.|The crack doesn't matter if it isn't in the main board|It is not in the main board, so it is fine.",
 "Amy apologizes because she|spoke sharply when she was upset.|contacted the school in secret. ~ Joel contacted the school.|sold the house too quickly. ~ They all sold it.|forgot to measure her wall. ~ She measured it four times.|Sorry. It's just all going so fast|The changes are fast, and she reacted badly to Joel.",
 "What makes the plan attractive to Amy is that she would|still be able to spend time with the piano.|be paid for working there on Thursdays. ~ Nobody talks about money.|enjoy performing for children. ~ She would be terrified.|be able to work with her mother. ~ Her mother taught there in the past.|I'd get to see it every week|She is afraid, but she could see it every week.",
 "The last lines suggest that their grandfather|complained, but loved music.|was not interested in children. ~ He would stay for the whole concert.|taught music at the school. ~ Their mother taught there.|never went to concerts. ~ They say he would stay to the end.|And then he'd stay for the whole concert|He would say they were bad, but he would stay."],
"""1 out by 1st, house sold #1
2 my place 3rd fl, no elevator ✗ #2
3 I play, but no space
1 man offers $200
3 only $200?! upset #3
1 just what he said #4
2 school (Mom taught), truck
2 asked: crack OK #5
3 you didn't tell us! → sorry, too fast #6
2 Amy plays Thu, choir
3 scared, but see it weekly ★ #7
1 his name on it
2 brass plate, I pay
3 he'd like it: complain + stay #8"""),
D("g10", "The market stall", "You will hear a discussion between three friends who sell things at a weekend market. On the left is Priya, in the middle is Marcus, and on the right is Helen.",
[("Priya","af_heart"),("Marcus","am_liam"),("Helen","af_sarah")], """A: So, the market's offered us the corner stall. It's twice the size, but it's a hundred and ten a day, instead of sixty.
B: Take it. We've been climbing over each other since May.
C: Can we fill it, though? I can only make about thirty candles a week, and that's if I don't sleep.
B: We don't have to fill it. Empty space looks expensive.
C: Marcus, last Sunday I made eighty-five dollars. If I'm paying a third of a hundred and ten, that's not a business, that's a hobby with a table.
A: She's got a point. What did you make, Marcus?
B: Two forty. But that was the long weekend. The week before, it was more like ninety.
A: I was about the same. So on a bad day, we'd each be working for fifty dollars.
C: Before materials.
B: Okay, but we've never had the corner. The lady with the honey told me she doubled her sales when she got it. People come at you from two sides.
A: She sells honey, though. People buy honey every week. How many of my scarves does one person need?
B: What if we got a fourth person? Split it four ways, and it's less than thirty each. That's only a bit more than we're paying now.
C: Who, though? I don't want another candle maker.
B: My neighbour does cards. They're beautiful, and they take up no room at all.
A: Cards are good. People buy a card when they've already bought a present.
C: Would she come every week? I've got a baby. I need to know that I can miss one.
B: She's retired. I think she'd come twice a week if we let her.
C: Hm. Then I'm listening. Can we try it for a month before we sign for the whole season?
A: I asked. They want an answer for three months, or nothing.
C: Three. All right. If your neighbour says yes, I'm in. If not, I'd rather stay where we are.
A: That's how I feel, too. Marcus, can you ask her today? They're holding it until Tuesday.
B: I'll go straight there. I'll bring her some honey.""",
["Marcus wants the larger stall mainly because|they do not have enough room now.|it is cheaper per person. ~ It costs more for three people.|Helen needs space for her baby. ~ The baby is about her time.|the market is closing the smaller one. ~ Nobody says this.|We've been climbing over each other since May|The present stall is too small for three people.",
 "Helen's comment about \"a hobby with a table\" means that|she would earn too little.|she does not enjoy making candles. ~ She is talking about money.|the new stall needs better furniture. ~ The table is only part of her joke.|the others do not work seriously. ~ She is talking about herself.|that's not a business, that's a hobby with a table|After the rent, almost nothing would be left.",
 "Marcus's sales of $240 were|higher than usual for him.|lower than Priya's. ~ She made about the same as his normal week.|typical of most weekends. ~ The week before was about $90.|the result of having the corner. ~ They have never had the corner.|But that was the long weekend|A long weekend is not normal.",
 "Priya is not convinced by the honey seller's story because|their products are bought less often.|the honey seller has a smaller stall. ~ She has had the corner.|she thinks the woman was lying. ~ She does not say this.|honey costs more than scarves. ~ She does not talk about the price.|People buy honey every week|One person does not need many scarves.",
 "Marcus suggests adding a fourth person in order to|reduce what each of them pays.|give Helen more time to sleep. ~ She jokes about not sleeping.|sell candles of a different kind. ~ Helen does not want another candle maker.|fill the empty space with cards. ~ The cards take up no room.|Split it four ways, and it's less than thirty each|$110 divided by four is $27.50.",
 "Cards are a good choice because|people buy them together with gifts.|they are easy to make at home. ~ Nobody says this.|Marcus's neighbour sells them cheaply. ~ Nobody talks about the price.|the market has no other cards. ~ Nobody says this.|People buy a card when they've already bought a present|They will not take customers from the others.",
 "Helen needs the new person to be reliable because she|may not be able to come every time.|is planning to leave the group. ~ She says \"I'm in\" if the neighbour agrees.|does not trust Marcus. ~ Nobody says this.|has another job during the week. ~ She has a baby.|I need to know that I can miss one|She has a baby, so she may miss some days.",
 "Whether they take the corner stall depends on|the neighbour's decision.|next weekend's sales. ~ They must answer by Tuesday.|a one-month trial. ~ The market wants three months.|the price of the honey. ~ The honey is only a gift.|If your neighbour says yes, I'm in|If she says no, they stay where they are."],
"""1 corner stall, 2x size, $110 (now $60)
2 yes, no room now #1
3 made $85 → too little left #2
2 $240, but long wkend; usual $90 #3
2 honey lady 2x sales
1 honey = weekly, scarves not #4
2 4th person → < $30 each ★ #5
3 not candles
2 neighbour: cards
1 card + gift together, good #6
3 baby, may miss a day #7
1 3 months or nothing
3 only if neighbour says yes #8
1 same; by Tue
2 asks today"""),
]
