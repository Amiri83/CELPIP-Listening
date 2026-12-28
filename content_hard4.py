# Same format as content_hard1.py. h16-h18 are about finding the way.
SETS = [
dict(id="h16", title="Directions from a bus driver", intro="You will hear a conversation between a woman and a man on a city bus. The woman is a passenger, and the man is the driver.", A="af_heart", B="am_onyx", an="Passenger", bn="Driver", secs=[
("""A: Excuse me. Does this bus go to the Riverside Medical Centre?
B: Riverside? Not any more, ma'am. It did until September. Now we turn off at Fourteenth, and go up the hill to the college.
A: Oh, no. The lady at the information desk said to take the number nine.
B: She wasn't wrong. There's a nine, and there's a nine A. You're on the A. They look exactly the same from the back.
A: I didn't see any letter. I just saw a nine, and I ran.
B: Everybody does. What time do you have to be there?
A: Twenty past two. It's an eye appointment, and I waited three months for it.
B: It's five to two now. You're all right. You've got a couple of choices. You could ride with me to Fourteenth, and walk down from there. It's about six blocks.
A: I've got a bad hip. Six blocks is a lot for me.
B: Then don't do that. It's downhill, but it's steep. What I'd do is get off at Baker Street. That's not this stop, and not the next one, but the one after.
A: The third one.
B: If you count this one, yes. We haven't left yet. Then you cross the road, and you wait on the other side.
A: The other side? But that's going back the way I came.
B: I know it sounds strange. But the regular nine makes a loop there, so for one block, it's going the opposite way.""",
["Why did the woman get on the wrong bus?|She did not notice a small difference|She was given the wrong number ~ The driver says \"She wasn't wrong.\"|She was told that the route had changed ~ She learns this only now.|She got on at the back of the bus ~ \"From the back\" is about how the buses look.|I didn't see any letter|The 9 and the 9A look the same, and she did not see the letter.",
 "Why does the woman not want to walk from Fourteenth?|It would be hard on her body|It would make her late ~ He says she has enough time.|It would take her uphill ~ It is downhill, not uphill.|It would be easy to get lost ~ Nobody says this.|I've got a bad hip|She has a bad hip, and the hill is steep.",
 "Where should the woman wait for the other bus?|Across the road from where she gets off|At the same stop where she gets off ~ She must cross the road.|At the next stop from here ~ He says not this one, not the next one, but the one after.|At the corner of Fourteenth ~ There the bus turns toward the college.|you cross the road, and you wait on the other side|She gets off at Baker and crosses the road, although it looks like the wrong way."]),
("""A: All right. So I take the nine, with no letter, from across the road. And how many stops is it?
B: Five, I think. No, I tell a lie. They closed the one by the fire hall. Four. You'll go over a bridge, and then you'll see a big green water tower on your right. When you see the tower, ring the bell. It's the next one after that.
A: So I don't get off at the tower.
B: No. If you get off at the tower, you're on the wrong side of the highway, and there's no way across. I've seen people standing there, looking at the hospital, and waving at it.
A: Goodness. Tower, ring the bell, next stop.
B: That's it. Now, when you get off, you'll be facing the old building. That's the one that says Riverside over the door. Don't go in there.
A: But that's what I'm looking for!
B: It's all offices now. The clinics moved into the new part, behind it. You go around to the left, past the parking lot, and there's a glass door.
A: To the left. And if I go to the right?
B: You'll end up at the laundry.
A: How do you know all this?
B: My wife's a nurse there. I've brought her lunch more times than I can count. What kind of appointment did you say? Eyes?
A: Eyes, yes.
B: That's the second floor. But there's a machine by the glass door, and you need to take a number first, or they won't know that you've come.""",
["How many stops will the woman travel on the second bus?|Four|Five ~ He says five first, and then corrects it.|Three ~ Three is for the first bus.|Two ~ Nobody says this.|No, I tell a lie|\"I tell a lie\" means \"I made a mistake\". One stop is closed, so it is four.",
 "When should the woman get off?|At the stop following the water tower|As soon as she sees the water tower ~ There she only rings the bell.|Just before the bus goes over the bridge ~ The bridge comes before the tower.|At the stop beside the fire hall ~ That stop is closed.|When you see the tower, ring the bell. It's the next one after that|At the tower she rings the bell, and she gets off at the next stop.",
 "What should the woman do when she arrives?|Walk around the building on the left side|Go in under the Riverside sign ~ He says not to go in there. It is only offices.|Go around to the right, past the laundry ~ On the right there is only the laundry.|Ask for a nurse at the parking lot ~ The nurse is the driver's wife.|You go around to the left, past the parking lot|She goes around to the left, past the parking lot, to the glass door."]),
("""A: I'm going to forget all of this the minute I stand up. Would you mind if I wrote it down?
B: Go ahead. We've got a red light, and it's a long one.
A: Okay. Get off at Baker. Cross over. Take the plain nine. Four stops, bridge, tower, bell.
B: Good. And have your ticket ready. It's good for ninety minutes, so you don't have to pay again. When did you get on the first one?
A: The first one? Oh, there was another bus before this. I got on that at one o'clock.
B: Then you've got until half past two. You'll be fine going, but you'll need a new one coming back.
A: And how do I get back? Do I just do it all in reverse?
B: No, no, it's much easier. Coming home, the nine A stops right behind the clinic. You'll see the shelter from the glass door.
A: Then why couldn't I go in that way?
B: It only runs one direction on that street. Don't ask me why. I just drive the thing.
A: Ha! All right. And that goes where?
B: Straight to the station. Every fifteen minutes until six. After that, it's every half-hour.
A: I should be out by four. My daughter was going to pick me up, but she's stuck at work.
B: Then you're all set. Here's Baker now. Watch your step, there's ice on the curb. And ma'am? It's that shelter over there, with the blue roof. Not the red one.
A: The blue. What's the red one?
B: That one will take you to the airport.""",
["What does the driver say about the woman's ticket?|It will not be good for the return trip|It has already run out ~ She has until 2:30.|It must be bought again for the next bus ~ It is good for the second bus.|It is good for ninety minutes from now ~ It counts from one o'clock, not from now.|you'll need a new one coming back|Her ticket is good from 1:00 to 2:30, so she needs a new one to go back.",
 "What is different about the woman's trip home?|She can go without changing direction|She has to walk to the station ~ The bus takes her there.|She will be driven by her daughter ~ Her daughter is stuck at work.|She has to take the plain number nine ~ Going home, she takes the 9A.|it's much easier|The 9A stops behind the clinic and goes straight to the station."])]),

dict(id="h17", title="Lost in the hospital", intro="You will hear a conversation between a man and a woman in a hospital. The man is visiting someone.", A="af_kore", B="am_michael", an="Volunteer", bn="Visitor", secs=[
("""A: You look a bit turned around. Can I point you somewhere?
B: I hope so. I'm looking for my brother. They told me room four twenty-six, and I've been up to the fourth floor twice. The numbers stop at four nineteen.
A: Which elevator did you take?
B: The one by the gift shop.
A: That's the west side. It's really two buildings, you see. They were joined together in the nineties, and the numbers were never fixed. Four twenty-six is on the east side.
B: So I just walk across?
A: On four, you can't. There's a door, but it's staff only. You can cross on two, or on six.
B: Of course you can. Was the person who built this place angry at somebody?
A: Ha! I've wondered. Now, the best way is to go up to six. Most people try two, because it sounds closer, but that corridor goes through the X-ray department, and they stop you if there's a patient on a bed.
B: Up to go down. All right. I did ask somebody already, a young man in green, and he sent me to the basement.
A: Oh dear. Did he say why?
B: He heard forty-six, I think, not four twenty-six. I ended up with the vacuum cleaners.""",
["Why can't the man find his brother's room?|It is in the other part of the building|It is on a different floor than he was told ~ It is the right floor.|The room number was written incorrectly ~ The number is correct.|His brother has been moved to the basement ~ He went to the basement by mistake.|Four twenty-six is on the east side|There are two buildings. He is on the right floor but on the wrong side.",
 "Why does the woman suggest the sixth floor?|He is less likely to be held up there|It is the only floor with a way across ~ You can cross on two as well.|It is closer to his brother's room ~ Two sounds closer, but it is slower.|It has a door that staff can open for him ~ That door is on four.|they stop you if there's a patient on a bed|On two, the X-ray department can stop him.",
 "What happened when the man asked for help earlier?|He was misunderstood|He was ignored by a staff member ~ The young man answered him, but wrongly.|He was told to take the wrong elevator ~ He chose the elevator himself.|He was asked to wait in the basement ~ He was sent there by mistake.|He heard forty-six, I think, not four twenty-six|46 and 426 sound alike."]),
("""B: So let me get this straight. The same elevator, up to six.
A: No, not the same one. That one only goes to five. Go past the gift shop, and past the café, and there's a silver one on the right-hand side. It's for beds, but anybody can use it.
B: Silver, on the right.
A: When you come out on six, turn left. You'll go through two sets of doors. The first set opens by itself. The second, you have to push the button on the wall. People stand there for ages, waiting for it.
B: Left, two doors, push the button.
A: Then you're on the east side. You'll feel it, because the floor changes from green to grey. Right after that, there's a staircase, and an elevator across from it. Go down two floors, and when you come out, his room's the third on your left.
B: If I take the stairs?
A: If you take the stairs, you come out facing the other way, so it'd be on your right.
B: I'll take the elevator. I'd only get it backwards.
A: Good idea. Oh, and before you go in, there's a desk. You have to sign, and they'll give you a mask if he's got anything on his chest.
B: It's his knee. He fell off a ladder, putting up lights for somebody else's party.
A: Then you won't need one. But do sign. The nurse on that floor is very particular.""",
["Which elevator should the man take first?|A silver one beyond the café|The one next to the gift shop ~ That one only goes to five.|One across from a staircase ~ That one is on the east side, for later.|One that is only for staff ~ It is for beds, but anybody can use it.|there's a silver one on the right-hand side|Past the gift shop and the café: the silver one, on the right.",
 "What does the woman say about the second set of doors?|They do not open automatically|They are reserved for people in beds ~ Beds are about the elevator.|They lead to a green floor ~ The floor changes from green to grey after them.|They are usually locked in the evening ~ Nobody says this.|you have to push the button on the wall|The first doors open alone. The second ones need a button.",
 "Where will the man find the room if he uses the elevator?|On his left, the third one|On his right, the third one ~ This is right only if he takes the stairs.|On his left, after two sets of doors ~ The two doors are on the sixth floor.|On his right, beside the desk ~ The desk is where he signs.|his room's the third on your left|With the elevator it is on the left. With the stairs it is on the right."]),
("""B: What time do they throw us out?
A: Eight, officially. But it's quiet time from two until three thirty, and you can't go in then.
B: It's ten to two now! I'll never make it.
A: You might, if you go this minute. Although you'd only have about three minutes with him. Honestly, I'd wait. Have some lunch, and go up at half past three. He'll be asleep, anyway. They all are.
B: I suppose I could. I drove straight from Kelowna, and I haven't eaten since six.
A: Then you need it more than he needs you. The café's all right for coffee, but don't have the soup. If you go out of the main doors, and turn right, there's a little Greek place on the corner. All the doctors eat there.
B: That's a good sign. Is it far?
A: Two minutes. And if you spend ten dollars there, they'll stamp your parking ticket, and you'll save six.
B: You should be running this place.
A: I've been coming here on Tuesdays for eleven years. I know where everything is, except my own car. Now, if you'd like, I'm here until four. Come back and find me, and I'll walk you up there myself.
B: Would you really? That would be a load off my mind.
A: It's on my way. I bring the library cart around at that time.
B: Then it's a date. And could you do me one favour? Have you got anything on that cart about ladders?
A: For your brother? I'll see what I can do.""",
["What does the man decide to do now?|Go out and have a meal|Go up to see his brother ~ There are only ten minutes left, and she says to wait.|Have soup in the café ~ She says not to have the soup.|Move his car to another place ~ Only his parking ticket gets a stamp.|Have some lunch, and go up at half past three|He eats first, and goes up at 3:30.",
 "How will the man get to the room later?|The woman will take him there|He will follow her written directions ~ She does not write anything.|A doctor from the restaurant will show him ~ The doctors only eat there.|He will meet the nurse at the main doors ~ The nurse is on his brother's floor.|I'll walk you up there myself|She will walk him up when she brings the library cart."])]),

dict(id="h18", title="The road to the cabin", intro="You will hear a conversation between a woman and a man at a country gas station. The woman is trying to find a place.", A="am_eric", B="af_kore", an="Attendant", bn="Driver", secs=[
("""A: That's forty-two on pump three. Anything else?
B: Yes. Could you tell me how to get to Loon Lake? My phone says that I'm in the middle of it.
A: Ha! You wouldn't be the first. There's no signal past here, so it just guesses. Where on the lake?
B: We've rented a cabin. It's called the Birches. The owner sent me directions, but they start from the other end, from the highway. I came through the valley.
A: Can I see? Oh, this is Gary's place. Gary's directions. No wonder. He's got a turn here at the old schoolhouse, and the schoolhouse burned down when I was twelve.
B: I drove up and down for half an hour, looking for a schoolhouse!
A: I'm sure you did. All right. Forget the paper. You've got two ways to go. The short one is up Miller Road. It's nine kilometres, but the last three are gravel, and it rained last night.
B: I've got a small car, and it's full of children.
A: How many?
B: It feels like nine. It's three.
A: Then I wouldn't. You'd make it up there, but I'd worry about you coming down. The long way is about twenty-two kilometres, and it's paved right to the gate. It'll take you ten minutes more, that's all.
B: I'll go the long way. I've had enough excitement.""",
["Why are the owner's directions no use to the woman?|They begin at a different place|They are written by hand ~ Nobody says this.|They describe a gravel road ~ The attendant talks about the gravel road.|They are for another cabin ~ It is the right cabin.|they start from the other end, from the highway|Gary's directions start from the highway, but she came through the valley.",
 "What does the man say about the schoolhouse?|It no longer exists|It is on Miller Road ~ Nobody says this.|It is hard to see from the road ~ It is not there at all.|It is where he went as a child ~ He was twelve when it burned down.|the schoolhouse burned down when I was twelve|It burned down years ago, but it is still in the directions.",
 "Why does the woman choose the longer way?|The surface of the road is better|It passes fewer farms ~ Nobody says this.|It takes less time than the other ~ It takes ten minutes more.|It has a phone signal ~ There is no signal after this place.|it's paved right to the gate|The long way is paved, and her car is small and full of children."]),
("""A: Good. So, when you pull out of here, turn right. Not left. Left is where you came from. You go about four kilometres, until you come to a church with a red door.
B: And I turn there?
A: No, that's just so you know you're on the right road. Keep going. After the church, there's a bridge, and right after the bridge, the road splits. You want the left-hand one.
B: Left at the split. Is there a sign?
A: There's a sign, but it says Harper's Mill. It doesn't say anything about the lake. The one on the right says Lake Road, and everybody takes it.
B: And where does that go?
A: To a different lake.
B: Oh, for heaven's sake.
A: I know. We've written to them. So, left, toward Harper's Mill. Then it's about twelve kilometres, and you won't see a thing but trees. You'll think that you've gone wrong. You haven't.
B: Twelve kilometres of trees. Okay.
A: Then you'll see a row of mailboxes on your right-hand side. There used to be nine, and I think there's seven now. The road to the cabin is straight across from them. So it's on your left.
B: Mailboxes on the right, turn left.
A: You've got it. Go slowly there, because it comes up fast. If you reach a farm with a blue silo, you've missed it.""",
["What is the purpose of mentioning the church?|To let her know she is going the right way|To tell her where to turn ~ He says \"No\". She must not turn there.|To suggest a good place to stop and rest ~ Nobody says this.|To show her where the bridge begins ~ The bridge comes later, but that is not why he mentions it.|that's just so you know you're on the right road|The church only shows that she is on the right road.",
 "Why is the road called Lake Road a problem?|It leads people to the wrong lake|It has no sign on it ~ It has a sign, and that is the problem.|It is closed after heavy rain ~ The rain is about Miller Road.|It goes back to the gas station ~ Nobody says this.|To a different lake|It is called Lake Road, but it goes to another lake.",
 "How will the woman know that she has gone too far?|She will come to a farm|She will see a row of mailboxes ~ She must turn there.|She will see nothing but trees ~ This is normal. She has not gone wrong.|She will cross a second bridge ~ He mentions only one bridge.|If you reach a farm with a blue silo, you've missed it|If she sees the farm with the blue silo, she missed the turn."]),
("""B: Let me say it back to you. Right out of here, past the church, over the bridge, left at the split, and then left again at the mailboxes.
A: That's better than Gary could do it. Now, there's a gate at the end. It looks locked, but it isn't. You lift it, and push.
B: He did mention that. He said to kick it.
A: That works, too. When did he tell you to come?
B: Any time after three. But it's nearly five, and I was hoping to get there before dark.
A: You'll have light until about six thirty. You'll be fine. Have you got food?
B: Some. I thought we'd find a store on the way.
A: You're standing in it. There's nothing after this. And I close at six, so if you've forgotten something, now's the time.
B: Oh! Then I'd better have some milk, and bread. And candles? He said that the power goes out sometimes.
A: Take the flashlight instead. With three kids in a wooden cabin, I wouldn't go near a candle.
B: You're right. The flashlight. And is there anybody around, in case something goes wrong? I can't call from up there, can I?
A: There's a phone at the main dock. It only takes coins. Hold on, I'll give you some quarters for that five. And my sister lives in the last house before the mailboxes. White, with a green truck. If you get stuck, knock.
B: That's so kind of you. I'm Rachel, by the way.
A: Doug. If you see Gary, tell him that I'm going to write his directions for him. And I'm going to charge him.""",
["What does the man advise the woman to buy?|A flashlight|Some candles ~ He says no candles, with three kids in a wooden cabin.|A map of the lake ~ Nobody says this.|A new lock for the gate ~ The gate is not locked.|Take the flashlight instead|\"Instead\" means in place of the candles.",
 "Why does the man give the woman coins?|So that she can make a phone call|So that she can pay for the milk ~ The milk is a different thing.|So that she can park at the dock ~ There is a phone at the dock. He does not mention parking.|So that she can pay his sister ~ His sister would help for free.|It only takes coins|The phone at the dock only takes coins."])]),

dict(id="h19", title="The museum booking", intro="You will hear a conversation between a man and a woman at a science museum. The woman is a teacher.", A="am_liam", B="af_bella", an="Bookings clerk", bn="Teacher", secs=[
("""A: Good afternoon. You're here about a school visit?
B: I am. I've got twenty-eight ten-year-olds coming next Wednesday, and I've just had an email saying that the planetarium is closed.
A: Yes, I'm sorry about that. The projector failed on Friday. They're waiting for a part from Germany.
B: The trouble is, the planetarium's the whole reason we're coming. We've been doing the planets since September. They've each made one out of paper. I've got eleven Saturns.
A: Ha! Everybody wants the rings.
B: So I'm trying to work out if we should still come, or wait. When will it be fixed?
A: They're telling us the end of the month. But they told us the end of last week, before that.
B: I see. And if I move it, is there a charge?
A: Not when it's us who's let you down. You can have any day that's open. But I should tell you, after the twentieth, we're into the science fair season, and there's nothing until May.
B: May! The bus is booked for Wednesday, too. If I cancel that, I lose two hundred dollars. The parents raised that money. They sold cookies in the rain.
A: Then let's see if we can't make Wednesday worth it.""",
["Why has the teacher come to the museum?|Part of her planned visit is not available|The date of her visit was changed ~ It is still Wednesday.|Her students have damaged one of the displays ~ The projector failed by itself.|She wants to bring more students ~ She still has twenty-eight.|the planetarium is closed|The planetarium is the main reason for the visit, and it is closed.",
 "What does the man suggest about the repair?|It may take longer than expected|It will be finished by Wednesday ~ They say the end of the month.|It has been cancelled ~ They are waiting for a part from Germany.|It was completed last week ~ It was promised, but it did not happen.|they told us the end of last week, before that|They promised last week too, so she can't be sure.",
 "Why is the teacher unwilling to change the date?|She would lose money on transportation|The museum would charge her a fee ~ He says there is no charge.|The students will have finished the topic ~ Nobody says this.|The parents have to work in May ~ The parents only raised the money.|If I cancel that, I lose two hundred dollars|The bus is booked, and she would lose $200."]),
("""A: We've got something called the Star Lab. It's like a tent, and you blow it up with a fan. You crawl in, and there's a small projector in the middle. It isn't as grand, but honestly, the kids like it more. They get to lie on the floor.
B: Oh, they'd love that. How many fit?
A: Fifteen at the most. So you'd split them in two.
B: And what does the other half do? I've only got two parents coming, and one of them's bringing a baby.
A: There's a rocket workshop. They build one out of a bottle, and we shoot it off in the courtyard. That's normally six dollars a child, but I'll put it in for nothing, because of the trouble.
B: That's generous. And someone from here runs it?
A: Two people. So your parents could go with the tent group, and you could float.
B: I never float. I run. What about the wind? We did kites last spring, and I spent the afternoon on a roof.
A: If it's over thirty kilometres an hour, we do it with balloons, in the gym. It's just as loud.
B: And how long does each one take?
A: Forty minutes. Then they switch. So you'd be done by about noon, if you start at ten thirty.
B: We've got one boy in a wheelchair. Could he get into this tent?
A: There's a wide flap at the back for that. I'll make sure they set it up facing the ramp. What's his name? I like them to know ahead of time.
B: It's Theo. And if you could let him press the button on the rocket, you'd have a friend for life.""",
["What is an advantage of the Star Lab, according to the man?|Children enjoy it more|It holds a whole class at once ~ It holds fifteen at the most.|It has a better projector ~ He says it is not as grand.|It can be used outdoors ~ The rockets are outside.|the kids like it more|The kids like it more, because they can lie on the floor.",
 "Why will the rocket workshop be free?|The museum wants to make up for the problem|The class is large enough for a discount ~ Nobody says this.|The parents will help to run it ~ Two people from the museum run it.|The school has already paid six dollars each ~ $6 is the normal price.|because of the trouble|It is free \"because of the trouble\".",
 "What does the teacher ask the man to do for Theo?|Give him a special part in an activity|Find him a quiet place to rest ~ Nobody says this.|Carry him into the tent ~ There is a wide flap for the wheelchair.|Let him keep a rocket ~ She wants him to press the button, not keep a rocket.|let him press the button on the rocket|She wants Theo to press the button."]),
("""A: Now, lunch. Are they bringing their own?
B: They are. Can we eat in the café?
A: Only if you buy something there. But there's a room downstairs, the Blue Room. It's got sinks, and it's a long way from anything breakable. I've got it free from twelve to twelve forty-five.
B: That's perfect. The bus is coming back for us at half past one, so we'd have a bit of time afterwards.
A: Then let them loose in the main hall. The one thing I'd keep them away from is the gift shop. If twenty-eight of them go in at once, you'll still be there at three.
B: I learned that at the aquarium. I hand out one pencil each, on the bus, and I tell them that the shop's closed.
A: That's brilliant. I'm going to pass that on. Now, I'll send you a new confirmation today. The old one still says planetarium, so please throw it away. The people at the door will only go by what's on the paper.
B: And the price? I've already paid for the show.
A: That was four dollars a head. I'll send it back to the school. Or I could turn it into tickets, so each child gets to come again with their family, once the projector's running.
B: Oh, that's a lovely idea. Some of them would never get here otherwise. But I don't think it's up to me. It was the parents' money.
A: Then ask them, and let me know by Monday. I'll hold on to it until then.
B: They'll say tickets. I'd bet my Saturn on it.""",
["What does the teacher do to avoid the gift shop?|She tells the students something untrue|She keeps them on the bus until three ~ Three is only how late they would be.|She lets them in a few at a time ~ Nobody says this.|She buys each of them a gift there ~ She gives them pencils on the bus.|I tell them that the shop's closed|She tells them it is closed, and this is not true.",
 "What must the teacher find out by Monday?|How the parents want to use some money|Whether the projector has been repaired ~ Nobody knows when the repair will end.|How many tickets the students need ~ One for each child.|Whether the Blue Room is available ~ The Blue Room is free.|Then ask them, and let me know by Monday|A refund or new tickets: she must ask the parents."])]),

dict(id="h20", title="A complaint about a tour", intro="You will hear a conversation between a woman and a man at a tour company. The man went on a tour the day before.", A="af_sarah", B="am_puck", an="Supervisor", bn="Customer", secs=[
("""A: Mr. Lindqvist? I'm Paula. My colleague said you wanted to speak to someone about yesterday's whale tour.
B: I did. And before you say it, I know that you can't promise whales. I read the small print.
A: Well, that's usually where these conversations start.
B: Not this one. I've been on six of these, all over the world, and I've seen a whale on two of them. I don't mind that. I mind being told that we saw one.
A: I'm not sure I follow you.
B: About an hour in, the guide pointed, and everyone rushed to one side. I've got good binoculars. It was a log. And when I said so, very quietly, he winked at me, and he told the whole boat that it was a humpback.
A: Oh, dear.
B: There was a little girl beside me who'd saved up for it. She cried, she was so happy. I couldn't say a word.
A: No. No, of course not. I'm really sorry. Who was the guide, do you remember?
B: He said to call him Captain Rick. Though he wasn't driving.
A: He isn't a captain, either. He's a summer student. He's very popular.
B: I'm sure he is. He was funny. He was good with the kids. It was just that one thing.
A: It's not a small thing, though. We've got a rule here. If you don't know, you say that you don't know.""",
["What is the man complaining about?|The guide was not honest|The guide failed to find any whales ~ He says he does not mind that.|The guide was rude to a child ~ The guide was good with the kids.|The boat was too crowded ~ Everyone rushed to one side, but he does not complain about it.|I mind being told that we saw one|He does not mind that there was no whale. He minds the lie.",
 "Why didn't the man speak up on the boat?|He did not want to upset a child|He was not sure what he had seen ~ He used binoculars and saw a log.|He was afraid of the guide ~ Nobody says this.|He had not read the small print ~ He read the small print.|I couldn't say a word|A little girl was crying with happiness, and he did not want to hurt her.",
 "What does the man say in the guide's favour?|He was entertaining|He was an excellent captain ~ He is not a captain at all.|He knew a lot about whales ~ He called a log a whale.|He apologized afterwards ~ He only winked.|He was funny. He was good with the kids|He is fair: the guide was funny and good with children."]),
("""A: What would you like us to do, Mr. Lindqvist? I could refund your ticket.
B: I don't want the money. I had a nice boat ride. I'd just like somebody to have a word with him.
A: I'll do that today. He's out until four. But could I ask you something? Would you be willing to write down what you've told me?
B: I don't want to get the boy fired.
A: You won't. If I go in there and say that somebody complained, he'll think it was about the whales, like you said. If he reads it in your words, he'll understand.
B: Hm. That's a fair point. All right. But I'd like to put in the good part, too.
A: Please do. I wish everyone would.
B: And what about the others? There were thirty people on that boat. They've all gone home and told their families.
A: I've been thinking about that while you were talking. I can't very well email them, and say, it was a log.
B: No. You'd break that little girl's heart.
A: What we do have is a rule that if there's no whale, you can come again for free. They'd all have had that, if Rick had told the truth. So I could send everybody a pass, and just say, with our compliments.
B: And say nothing about why?
A: Do you think that's wrong?
B: I think it's kind. It isn't completely honest, but it's kind. I'd go that far.""",
["Why does the woman want a written statement?|It would help the guide understand the problem|It is needed before she can give a refund ~ He does not want his money back.|It would allow her to dismiss the guide ~ She says \"You won't\" get him fired.|It must be sent to the other passengers ~ The others only get a free pass.|If he reads it in your words, he'll understand|In the man's own words, the guide will understand the real problem.",
 "What does the company normally do when no whales are seen?|It offers a second trip at no charge|It returns the price of the ticket ~ She offers a refund only to him.|It sends an email to apologize ~ Nobody says this.|It extends the trip by an hour ~ Nobody says this.|if there's no whale, you can come again for free|If there is no whale, you can come again for free.",
 "What does the man think of the woman's plan for the other passengers?|He accepts it, with some doubt|He thinks it is completely honest ~ He says it is not completely honest.|He thinks it is too expensive ~ Nobody says this.|He wants her to explain the reason ~ He asks about it, but he agrees.|It isn't completely honest, but it's kind|He sees both sides: it is kind, but not completely honest."]),
("""A: And you'll get a pass as well, of course. How long are you in town?
B: Until Sunday morning. My sister lives here. She's the one who bought me the ticket, so I haven't told her yet.
A: Well, we've got a boat on Saturday at nine, and another at one. If it were me, I'd take the morning. The water's calmer, and they've been feeding by the north point all week.
B: The whales have, or the logs?
A: Ha! The whales. I saw them with my own eyes on Thursday. Two of them, a mother and a calf.
B: Now you've got my attention. But Saturday morning, I've promised my nephew that I'd go to his swim meet.
A: How old is he?
B: He's eight. He's in one race. It takes about forty seconds, and we'll be there for four hours.
A: Then come at one, and bring him along. I'll make it two passes. How about your sister?
B: She gets seasick in the bathtub. Two would be wonderful. Who's the guide on that one?
A: On Saturday, it's me. I do the weekends in the summer, when we're short.
B: And if we don't see anything?
A: Then I'll say so, loud and clear. And you'll get another pass.
B: At this rate, I'll be coming here for the rest of my life.
A: I've heard worse complaints. If you could be at the dock by twelve thirty, I'll save you a place on the left side. And bring those binoculars.
B: Oh, I will. I'm going to be watching you.""",
["Why can't the man take the morning tour?|He has agreed to watch a child compete|He is leaving town in the morning ~ He leaves on Sunday morning.|His sister does not feel well on boats ~ His sister is not coming for this reason.|The water is not calm at that time ~ The water is calmer in the morning.|I've promised my nephew that I'd go to his swim meet|He promised to go to his nephew's swim meet.",
 "Who will go on the tour on Saturday afternoon?|The man and his nephew|The man and his sister ~ His sister gets seasick.|The man, his sister and his nephew ~ There are only two passes.|The man and Captain Rick ~ On Saturday the woman is the guide.|I'll make it two passes|Two passes: one for him and one for the eight-year-old."])]),
]
