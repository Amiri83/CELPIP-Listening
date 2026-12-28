# Task 2, same format as content_t2.py. b11 and b12 are about finding the way.
TASK = 2
SETS = [
dict(id="b11", title="Finding the new house", intro="You will hear a telephone conversation between a woman and a man who are friends. The man is on his way to visit her.", A="af_heart", B="am_liam", an="Nadia", bn="Tom", secs=[
("""A: Tom! Where are you? The lasagna's been out of the oven for ten minutes.
B: I'm so sorry. I'm parked in front of a church. I think I've driven past it three times.
A: A white one, or a stone one?
B: Stone. With a clock that says quarter past four.
A: It always says quarter past four. Okay, you've gone too far. Did you turn left at the lights, like I said?
B: I did, but there were two sets of lights.
A: Oh. The first one's new. I forgot about that. I meant the ones by the bakery. No wonder.
B: So should I go back?
A: No, you're closer than you think. Are you facing the front door of the church, or the graveyard?
B: The graveyard. It's very cheerful.
A: Then turn around. Go down that street, away from the graves, until you can't go any further. You'll see a fence with a park behind it. Turn right there, not left. Left takes you back to the highway.
B: To the fence, and right. And then?
A: We're the fifth house. But the numbers are strange. We're thirty-one, and the house next door is twenty-seven. There's no twenty-nine. Look for the blue door.
B: You told me it was green.
A: It was. Pete painted it on Sunday. He wanted it to be a surprise.
B: Well, he's done it. Is there anywhere to park?
A: Not on our side. They've started giving tickets. Pull into the driveway behind Pete's truck. He isn't going anywhere.
B: All right. I've got the wine, and I've got a plant for you. It was standing up when I left home.
A: Ha! I'm sure it'll recover. How long have you been going around?
B: Since six thirty. I didn't want to call. I had this idea that I'd find it by myself.
A: Pete's exactly the same. He once drove to the wrong wedding, and stayed for the soup. Listen, don't hang up. Put me on the speaker, and tell me when you get to the fence.""",
["Why did the man get lost?|The directions left something out|He forgot which way to turn ~ He turned left, as she said.|He was reading an old map ~ Nobody says this.|He was looking for the wrong house number ~ The numbers are strange, but he is not on her street yet.|I forgot about that|She forgot to tell him about the new lights.",
 "What does the woman tell the man to do at the fence?|Turn right|Turn left ~ Left goes back to the highway.|Turn around ~ He does this at the church, not at the fence.|Look for a place to park ~ He parks in her driveway.|Turn right there, not left|\"Right there, not left\": you hear both directions.",
 "What should the man look for to find the house?|A door of a certain colour|The number twenty-nine ~ There is no number 29.|A green door ~ It was green until Sunday.|A house beside the church ~ The church is further away.|Look for the blue door|The door is blue now. The numbers are confusing.",
 "What does the woman suggest about the plant?|She does not mind that it is damaged|She would have preferred more wine ~ Nobody says this.|She thinks it should go in the garden ~ Nobody says this.|She is surprised that he remembered it ~ Nobody says this.|I'm sure it'll recover|\"It was standing up when I left\" means it has fallen over. She says it will be fine.",
 "Why did the man wait so long before calling?|He hoped to manage without help|He did not want to interrupt dinner ~ It sounds logical, but he was too proud to call.|His phone was not working ~ He is calling now.|He thought he was early ~ He has been driving around since 6:30.|I had this idea that I'd find it by myself|He wanted to find it by himself."])]),

dict(id="b12", title="Meeting at the market", intro="You will hear a conversation between a man and a woman who work together. They are making plans for lunch.", A="am_eric", B="af_nova", an="Raj", bn="Holly", secs=[
("""A: Holly, are you still coming on Friday? To the night market place? The one with the dumplings?
B: It's lunch, Raj. Why would we go to a night market at lunch?
A: That's just what it's called. They open at eleven.
B: Oh! Then, yes. But I'm coming from the dentist, so I'll meet you there. How do I get to it?
A: Where's your dentist?
B: It's at Main and Seventh, above the shoe store.
A: Okay, so you'll come out on Main. Walk downhill, toward the water. You'll pass a big theatre, and then there's a little street on your right. It doesn't look like a street. It looks like somebody's driveway.
B: What's it called?
A: Something with a bird in it. Swan Lane? No. Heron. Heron Lane.
B: Heron Lane, on the right, after the theatre.
A: Go all the way through, and you'll come out at a parking lot. You'll think it's the back of a garage, and it is. The door's beside the garage, and it hasn't got a sign.
B: Raj, is this a restaurant, or are you selling me something?
A: Trust me. There's usually a line, so you can't miss it. If there's no line, they're closed.
B: How long's the line? I've got a call with Denver at one thirty.
A: It moves fast, but let's say eleven forty-five. By noon, you'll be standing there for half an hour.
B: I won't be out of the dentist before twenty to twelve. And I can't walk that in five minutes, can I?
A: It's more like ten. Don't worry. I'll go early, and stand in line for both of us. What do you want?
B: You choose. Nothing too hot, though. I'll only have half a mouth.
A: Then you'd better have the soup ones. You just sort of drink them.
B: Perfect. And let me pay. You paid last time.
A: You can try. They only take cash.
B: Do they? I haven't had cash in my pocket since 2020.
A: Then you're paying next time. That's what you said last time, too.""",
["What confuses the woman at first?|The name of the place|The time of the dentist appointment ~ She knows her appointment.|The day that they are meeting ~ They agree on Friday.|The type of food that is served ~ It is dumplings, and that is clear.|Why would we go to a night market at lunch?|It is called a night market, but it opens at eleven.",
 "What does the man say about Heron Lane?|It does not look like a real street|It is on the left side of Main ~ It is on the right.|It comes just before the theatre ~ It is after the theatre.|It is named after a swan ~ He says Swan first and then corrects it to Heron.|It looks like somebody's driveway|It looks like a driveway.",
 "How can people usually recognize the restaurant?|By the people waiting outside|By the sign above the door ~ He says it has no sign.|By the garage next to the theatre ~ The garage is at the end of the lane.|By the smell of the soup ~ Nobody says this.|There's usually a line, so you can't miss it|There is no sign, so look for the line.",
 "What will the man do on Friday?|Wait in line before she arrives|Meet her at the dentist's ~ She walks there alone.|Call Denver for her ~ The call with Denver is hers.|Bring lunch back to the office ~ They eat at the restaurant.|I'll go early, and stand in line for both of us|He goes early and stands in line for both of them.",
 "What does the man imply at the end?|The woman often says that she will pay|The woman paid the last time ~ He paid last time.|He does not want to pay for lunch again ~ He is joking. He pays again.|He will lend her some cash ~ He does not offer this.|That's what you said last time, too|She always says \"I'll pay\", but it does not happen."])]),

dict(id="b13", title="The leaking tent", intro="You will hear a conversation between a wife and a husband who are planning a trip.", A="af_bella", B="am_michael", an="Joanne", bn="Phil", secs=[
("""A: Phil, I've got the tent up in the yard, and I turned the hose on it. It leaks.
B: You turned the hose on it?
A: It's better than finding out at two in the morning. It's not a flood. It's just dripping, along the seam by the window.
B: Well, there goes the weekend. I suppose we could borrow Marty's.
A: I'd rather sleep in the rain. He lent us that cooler once, and we heard about the scratch for a year. No, you can buy a kind of a glue for it. I looked it up. You paint it on, and leave it overnight.
B: And that works?
A: It gets five stars. But it's Thursday, and the store closes at six, and we're leaving tomorrow at noon.
B: I'm in a meeting until five. I could be there by quarter to, if I leave straight from work.
A: Quarter to six? You'd be cutting it fine. I'll go. I need to get a fishing licence for Sophie, anyway.
B: I thought kids didn't need one.
A: Under sixteen, they don't. She turned sixteen in March, Phil. There was a cake.
B: Right. Of course she did. So what's left for me?
A: You could pack the car. And please don't do what you did last year.
B: What did I do?
A: You put the tent in first. At the very bottom. In the dark.
B: Ah. Yes. Tent goes in last. What's the forecast, by the way?
A: Sunny on Saturday, and then a sixty percent chance of rain on Sunday.
B: So we might not even need the glue.
A: That's what you said about the spare tire.
B: You know, we could just come home on Saturday night.
A: After I've bought the licence? She's been practising in the bathtub. No, we're staying until Monday, and we're staying dry.
B: Yes, dear. I'll clean the stove, too.
A: I've done it. Just find the matches. And check that they're not in the pocket of the jacket that you washed.""",
["How did the woman find out about the problem?|She tested the tent on purpose|She got wet on a previous trip ~ It happened in the yard, not on a trip.|She was told by a neighbour ~ Marty is only a person who could lend a tent.|She noticed it when it rained ~ It was water from the hose, not rain.|I turned the hose on it|She used the hose to check it.",
 "Why does the woman not want to borrow a tent?|The owner would complain about any damage|The owner's tent is scratched ~ The scratch was on the cooler.|The owner lives too far away ~ Nobody says this.|The owner needs it for a trip that weekend ~ Nobody says this.|we heard about the scratch for a year|He complained about a scratch for a year.",
 "What does the man forget?|His daughter's age|The date of the trip ~ He knows they leave tomorrow at noon.|The time that the store closes ~ He plans his time around it.|The rule about fishing licences ~ He knows the rule, but he forgot her age.|She turned sixteen in March, Phil|She is sixteen now, so she needs a licence.",
 "What does the woman ask the man to do differently this year?|Put the tent in the car at the end|Pack the car in the dark ~ Last year they arrived in the dark.|Bring a spare tire ~ The spare tire is an old mistake of his.|Leave the tent at the bottom ~ That was exactly last year's mistake.|You put the tent in first|Last year he put the tent in first, and it was under everything.",
 "What does the woman mean by mentioning the spare tire?|He has been wrong about such things before|The car needs to be repaired ~ Nobody says this.|They will not need to take one on this trip ~ The opposite: they did need it.|He should buy one at the store ~ Nobody says this.|That's what you said about the spare tire|He said they would not need it, and he was wrong."])]),

dict(id="b14", title="The new volunteer", intro="You will hear a conversation between a man and a woman who volunteer at a food bank.", A="am_onyx", B="af_aoede", an="Gord", bn="Lena", secs=[
("""A: Lena, have you got a minute? It's about the new fellow, Anthony.
B: Uh-oh. What's he done?
A: Nothing. That's the problem. I asked him to sort the cans on Tuesday, and he stood there for twenty minutes, reading the labels.
B: He's checking the dates. I told him to.
A: Every single can?
B: I might have made it sound a bit serious. We'd just had that thing with the tuna.
A: Well, he's taken it to heart. We had forty families waiting, and there wasn't a tin on the shelf.
B: Oh, dear. That's my fault, then. I'll explain it to him. You only need to look at the ones with dents, and anything from somebody's basement.
A: I'd be grateful. I don't want to scare him off. He's the only one of us who can lift the potatoes.
B: You know, he was an accountant. He told me, forty years with the same company. I wonder if he's just in the wrong job.
A: You mean, give him the books?
B: You've been complaining about them since Easter.
A: I have, haven't I? I spend every Sunday night on them, and it still never comes out right. There's eleven dollars that I can't find.
B: He'd find it. He'd be up all night, and he'd love it.
A: But then who'd carry the potatoes?
B: He could do both. The books are only once a week. Ask him, Gord. I think he's lonely, to be honest. His wife passed away last winter. I'd say he wants to be useful more than he wants to be fast.
A: I didn't know that. Now I feel bad for watching the clock.
B: You weren't to know. He doesn't talk about it. He only told me because I asked about his mittens. She knitted them.
A: Right. I'll take him for a coffee after the shift. And I'll bring the eleven dollars.
B: Bring the books. He'll take care of the eleven dollars.""",
["What is the man concerned about?|A volunteer is working too slowly|A volunteer is not reading the labels ~ The opposite: he reads all of them.|A volunteer has stopped coming ~ He is afraid Anthony might leave, but he is still there.|A volunteer cannot lift heavy things ~ He is the only one who can.|he stood there for twenty minutes, reading the labels|Anthony reads every label, so the shelves are empty.",
 "Why does the woman feel responsible?|Her instructions were too strict|She forgot to train the volunteer ~ She did tell him what to do, but too seriously.|She brought in some bad tuna ~ There was a problem with tuna before.|She asked him to serve forty families ~ The families were waiting for food.|I might have made it sound a bit serious|She told him to check the dates, and she sounded very serious.",
 "What does the woman suggest?|Giving Anthony a task that suits his experience|Asking Anthony to stop carrying the heavy potatoes ~ She says he could do both.|Letting Anthony work on Sundays instead ~ On Sundays the man does the books himself.|Paying Anthony eleven dollars ~ Eleven dollars is the mistake in the books.|he was an accountant|He was an accountant, so he could do the books.",
 "What do we learn about Anthony?|He lost his wife not long ago|He knits as a hobby ~ His wife knitted the mittens.|He was fired after forty years ~ He worked there for forty years. Nobody says he was fired.|He often talks about his family ~ She says he does not talk about it.|His wife passed away last winter|His wife died last winter.",
 "What will the man most likely do next?|Speak to Anthony in a friendly way|Tell Anthony to work faster ~ He feels bad about watching the clock.|Check the accounts on his own ~ He wants to give this job to Anthony.|Buy Anthony a new pair of mittens ~ Nobody says this.|I'll take him for a coffee after the shift|He will take him for a coffee after the shift."])]),

dict(id="b15", title="The piano lessons", intro="You will hear a conversation between a mother and a father about their son.", A="af_kore", B="am_adam", an="Irene", bn="Paul", secs=[
("""A: Eli wants to quit piano.
B: Again?
A: He means it this time. He didn't even raise his voice. He just said it, while he was eating his cereal.
B: Did something happen?
A: Mrs. Hobart's put him in the recital. He'd have to play in front of a hundred people.
B: Ah. So it isn't the piano he wants to quit.
A: That's what I think. I heard him playing last night, after he was supposed to be asleep. He was making something up.
B: So let him skip the recital.
A: I'm not sure that's the answer, either. If we say yes every time that something's scary, he'll never do anything. My parents let me drop swimming when I was nine, and I still can't put my face in the water.
B: And mine made me stay in hockey until I was fourteen, and I hated every minute. So there you go.
A: So what do we do? Something in between?
B: What if he plays, but not alone? Doesn't his friend take lessons, too? The one with the hair?
A: Milo? He does. They could play a duet. Oh, that's a good idea, Paul.
B: I have them, now and then.
A: Mrs. Hobart might not like it. She's got the whole evening printed up already.
B: She'd sooner have a duet than an empty chair. You've met her. She only looks frightening.
A: Would you talk to her? She likes you better. I was late with the payment in November.
B: I'll do it on Wednesday, when I drop him off. But let's ask Eli first. If it comes from us, he'll say no.
A: Then we should ask Milo first. If Milo thinks that it's cool, it's done.
B: You're a sneaky woman. Does Milo like anything?
A: Pancakes. His mother told me. He's coming over on Saturday, anyway.
B: Then I'll make pancakes, and I'll mention it, very casually, with my back turned.""",
["What do the parents think is the real reason their son wants to quit?|He is nervous about performing|He no longer enjoys music ~ He plays at night for himself.|He does not like his teacher ~ Nobody says this.|He would rather play hockey ~ Hockey is from the father's childhood.|So it isn't the piano he wants to quit|He is afraid to play for a hundred people. He still likes the piano.",
 "Why does the mother mention swimming?|To show that quitting can be a mistake|To suggest another activity for their son ~ She is not suggesting swimming.|To explain why she likes the water ~ The opposite: she is still afraid.|To agree with the father ~ She does not want him to skip everything.|I still can't put my face in the water|She was allowed to stop, and she still can't put her face in the water.",
 "What solution do they come up with?|Having their son perform with a friend|Letting their son miss the recital ~ The father says this first, but she does not agree.|Moving the recital to another evening ~ The program is already printed.|Finding their son a new teacher ~ Nobody says this.|What if he plays, but not alone?|He will play a duet with Milo.",
 "What does the father say about Mrs. Hobart?|She is not as strict as she seems|She is upset about a late payment ~ The mother is worried about this.|She has already refused the idea ~ They have not asked her yet.|She prefers an empty chair to a duet ~ The opposite: she would rather have a duet.|She only looks frightening|\"She only looks frightening\" means she is not really strict.",
 "Why do they plan to speak to Milo first?|His opinion will influence their son|His mother must give permission ~ Nobody says this.|He knows Mrs. Hobart better ~ Nobody says this.|He is a better cook than the father ~ The father makes the pancakes.|If Milo thinks that it's cool, it's done|If Milo likes the idea, Eli will like it too."])]),

dict(id="b16", title="The staff photo", intro="You will hear a conversation between a woman and a man who work at the same company.", A="af_sarah", B="am_puck", an="Monica", bn="Derek", secs=[
("""A: Derek, why are you wearing a tie?
B: It's picture day. For the website. Didn't you see the notice?
A: That's today? I'm in a sweater with a reindeer on it!
B: It's a nice reindeer.
A: It's got a light-up nose. Oh, this is terrible. My picture's from eight years ago, and I've been asking for a new one since I cut my hair.
B: When's your turn?
A: I don't know. What does it say?
B: It goes by floor. We're after lunch. One fifteen to two.
A: I live forty minutes away. I can't get home and back. What size is your wife?
B: My wife's in Toronto.
A: That doesn't help me. Is there anybody here who's my size, and looks respectable?
B: There's Bev, in accounts. She keeps a black jacket on the back of her door. She calls it her funeral jacket.
A: I couldn't ask her. We had words about the parking.
B: That was ages ago.
A: It was Monday.
B: Ah. Well, you could turn the sweater inside out.
A: Derek.
B: I'm serious. They only take you from here up. Put your scarf over it. Nobody'll see a thing. And turn off the nose.
A: The blue scarf? That might actually work. Hold on, let me look in the window. Hm. I look like a flight attendant.
B: You look very trustworthy. I'd fasten my seat belt.
A: What about you? Are you going to smile this time? In your last one, you look like somebody stole your car.
B: Somebody had. It was that morning.
A: No! You never told me that.
B: I didn't want to spoil the picture. Come on, let's eat. And whatever you do, stay away from the tomato soup.
A: You've already got some on your tie.
B: Where? Oh, for crying out loud.""",
["What is the woman's problem?|She is not dressed for the occasion|She has missed her turn ~ Their turn is after lunch.|She does not like her new haircut ~ She wants a new photo because her hair is different.|She has left her scarf at home ~ She has the blue scarf with her.|I'm in a sweater with a reindeer on it!|It is photo day, and she has a reindeer sweater with a light-up nose.",
 "Why won't the woman borrow a jacket from Bev?|They recently had a disagreement|The jacket is the wrong size ~ Nobody says this.|The jacket is only for funerals ~ That is only Bev's joke name for it.|Bev is away in Toronto ~ The man's wife is in Toronto.|We had words about the parking|\"Had words\" means they argued. It was on Monday.",
 "What solution do they find?|Covering the sweater with something|Going home to change clothes ~ Home is forty minutes away.|Asking for a later time ~ Nobody says this.|Using the old photograph again ~ It is eight years old, and she does not want it.|Put your scarf over it|She turns the sweater inside out and wears the scarf over it.",
 "Why did the man look unhappy in his last photo?|Something bad had happened to him that day|He does not like having his picture taken ~ Nobody says this.|He had spilled soup on his tie ~ The soup is today.|He had argued with the photographer ~ Nobody says this.|Somebody had. It was that morning|She jokes about a stolen car, and it was true!",
 "What does the man discover at the end?|His own clothes are dirty|His tie is the wrong colour ~ It is dirty. The colour is not wrong.|The soup is too hot to eat ~ Nobody says this.|The time of the photo has changed ~ Nobody says this.|You've already got some on your tie|There is tomato soup on his tie."])]),

dict(id="b17", title="Dog sitting", intro="You will hear a conversation between two friends, a man and a woman.", A="am_michael", B="af_jessica", an="Colin", bn="Beth", secs=[
("""A: So, how was the weekend with Duke? Did he behave himself?
B: He was a perfect gentleman. Until about Saturday noon.
A: Oh, no. What did he eat?
B: How did you know that it was eating?
A: It's always eating.
B: It was a loaf of bread. A whole one. I'd left it on the counter, and I was only in the shower for five minutes. When I came out, there was just the bag, and he was looking at the ceiling.
A: Beth, I'm so sorry. Was he sick?
B: Not at all. I called the vet, in case it had raisins in it. It didn't. She said that he'd be thirsty, and he was. He drank the bathtub.
A: Let me pay you for the bread, at least.
B: Don't be silly. It was my fault. You did warn me about the counter. I just didn't think that he was that tall.
A: He isn't. He jumps. Did he sleep?
B: Like a baby. On my feet. My husband went to the couch on Friday, and he never came back.
A: I bet you're glad it's over.
B: That's what's funny. It's awfully quiet. I went to open the fridge this morning, and I looked down, and there was nobody there.
A: You're thinking about getting one, aren't you?
B: I'm thinking about it. Rob says we should wait until the kids are older. But I noticed he went for three walks a day, and he hasn't done that since we were dating.
A: Well, we're away again in August, for two weeks. I was going to put him in the kennel.
B: You'll do nothing of the kind. Bring him here. It'll be a test.
A: Two weeks is a long time. You'd have to hide the bread.
B: I've bought a bread box. It's got a lock on it.
A: So you've already decided.
B: I haven't told Rob. Let me find the right moment. He's still got a sore back from the couch.""",
["What happened on Saturday?|The dog ate something he should not have|The dog ran away while she was in the shower ~ Nobody says this.|The dog became very ill ~ She says \"Not at all.\"|The dog damaged the bathtub ~ \"He drank the bathtub\" is a joke about how thirsty he was.|It was a loaf of bread. A whole one|He ate a whole loaf of bread.",
 "Why did the woman call the vet?|She was worried about an ingredient|The dog would not drink any water ~ The opposite: he was very thirsty.|The dog had fallen in the shower ~ She was in the shower.|She wanted to know what to feed him ~ Nobody says this.|in case it had raisins in it|Raisins are dangerous for dogs, but there were none.",
 "Why does the woman blame herself?|She did not follow her friend's advice|She stayed in the shower too long ~ She was there for only five minutes.|She fed the dog too much ~ He took the bread himself.|She let the dog sleep on the bed ~ This was not a problem.|You did warn me about the counter|He told her not to leave food on the counter.",
 "What does the woman imply about her husband?|He enjoyed having the dog there|He refused to take the dog out ~ The opposite: he went three times a day.|He is afraid of dogs ~ He moved to the couch because there was no room.|He has agreed to get a dog ~ He says they should wait.|he went for three walks a day|He says they should wait, but he walked the dog three times a day.",
 "What has the woman already done?|Prepared for the dog's next visit|Told her husband about August ~ She says she has not told him yet.|Put the dog's name down at a kennel ~ The man was planning to do that.|Chosen a dog of her own ~ She is only thinking about it.|I've bought a bread box|She bought a bread box with a lock, so she has already decided."])]),

dict(id="b18", title="The community play", intro="You will hear a conversation between a woman and a man who are in a theatre group.", A="af_heart", B="am_fenrir", an="Gwen", bn="Hugh", secs=[
("""A: Hugh, I've just heard from Martin. He's got laryngitis.
B: What? We open on Thursday!
A: He can't make a sound. His wife had to phone for him.
B: But he's the king. He's in every scene. Have we got anybody who knows the lines?
A: You do.
B: I do the lights, Gwen.
A: You've been sitting there for nine weeks, moving your lips. I've watched you.
B: Knowing them in the dark is one thing. I haven't been on a stage since I was a shepherd in grade two. I fell over the sheep.
A: Then who? We can't cancel. We've sold two hundred and sixty tickets, and they've paid for the hall.
B: What about Frank? He's done it before, hasn't he?
A: Frank did it in 1998, and he'll tell you all about it. But he's in Arizona until the first. I called him before I called you.
B: So I'm the second choice.
A: You're the only choice. I was just being polite. Look, you wouldn't have to learn the moves. I'd change them. You'd be sitting down for most of it. A king can sit.
B: And who'd do my job?
A: My daughter. You showed her at Christmas. It's all numbered.
B: She did pick it up quickly. Better than I did. What if I forget something?
A: We'll put the script inside the big book that you carry in the second act. Nobody'll know.
B: He doesn't have a book in the first act.
A: He does now.
B: Ha! You've thought of everything. What about the costume? Martin's six foot three.
A: Iris is already pinning it up.
B: Already? You told her that I'd do it?
A: I told her that somebody would. She happened to use your measurements.
B: I'll do Thursday. If Martin's better by Friday, he can have his crown back.
A: That's all I ask. Can you be here at six? And Hugh, there aren't any sheep. I checked.""",
["What is the problem?|An actor is unable to speak|An actor has forgotten his lines ~ He knows his lines, but he has no voice.|The hall is not available on Thursday ~ They have paid for the hall.|Not enough tickets have been sold ~ They have sold 260 tickets.|He's got laryngitis|He has laryngitis: he can't make a sound.",
 "Why does the woman think the man can play the part?|She has seen him following the words|He played a king many years ago ~ He was a shepherd in grade two.|He told her that he wanted to act ~ The opposite: he does not want to.|He has practised it with Martin ~ Nobody says this.|moving your lips|He sat there for nine weeks and moved his lips with the actors.",
 "What does the woman reveal about Frank?|She had asked him first|He is better than Martin ~ Nobody says this.|He refused to help ~ He is in Arizona. He did not refuse.|He has never played the part ~ He played it in 1998.|I called him before I called you|She called Frank before she called Hugh.",
 "How will the woman make it easier for the man?|By hiding the words in something he holds|By giving him fewer lines ~ She changes the moves, not the lines.|By having her daughter whisper to him ~ Her daughter does the lights.|By moving the show to Friday ~ Nobody says this.|We'll put the script inside the big book|The script will be inside the big book.",
 "What does the man realize about the costume?|The woman expected him to say yes|It belongs to a taller person than Martin ~ Martin is the tall one.|It will not be ready by Thursday ~ They are working on it now.|It was made for a shepherd ~ The shepherd is from his school days.|She happened to use your measurements|They were cutting the costume to his size before he said yes."])]),

dict(id="b19", title="Splitting the bill", intro="You will hear a conversation between a man and a woman who share an apartment.", A="am_adam", B="af_nova", an="Owen", bn="Tara", secs=[
("""A: Tara, the power bill came. It's a hundred and eighty-eight dollars.
B: What? It was ninety last time!
A: I know. And I've been thinking about it, and I don't want this to sound like I'm accusing you.
B: That's a bad beginning.
A: It's just that you've been working from home since January.
B: With a laptop, Owen. It uses about as much as a light bulb.
A: And the heater under the desk.
B: Ah. I'd forgotten about the heater.
A: I can hear it from the hall. It sounds like a small plane.
B: My feet get cold! But you're right, that's probably most of it. So, what are you thinking? I pay the extra?
A: I was going to say, two-thirds and one-third.
B: Hm. Can I say something, though? Who had the fish tank running all winter? With the lamp, and the pump?
A: It's a very small tank.
B: It's got its own weather, Owen.
A: All right. So it's not only the heater.
B: What if we call this one even, and then do something about it? I'll get one of those heated mats. My sister has one. It uses a tenth of the power.
A: And I could put the tank lamp on a timer. They don't need it at night. I just like looking at them.
B: So do I, to be fair. They're better than the TV.
A: And what if it's still high next month?
B: Then I'll pay two-thirds, and I won't say a word. Oh, and you should check the date on that bill. Is it for one month, or two?
A: It says December the first to... January the thirty-first.
B: Owen.
A: Oh. So it's ninety-four a month.
B: Which is what we always pay. More or less.
A: I'm so sorry. I had a whole speech. I practised it on the fish.
B: What did they say?
A: They thought that I should check the date.""",
["What does the man think caused the higher bill?|Equipment the woman uses while working|A new fish tank ~ This is her answer to him.|A small plane that flies near the building ~ He is describing the sound of the heater.|A rise in the price of power ~ Nobody says this.|And the heater under the desk|He means the heater under her desk, not the laptop.",
 "What does the woman point out?|The man uses a lot of power as well|Her laptop uses more than a light bulb ~ She says it uses about the same.|The heater belongs to the man ~ The heater is hers.|The fish tank should be sold ~ She likes the fish too.|Who had the fish tank running all winter?|His fish tank has a lamp and a pump, and they use power too.",
 "What do they agree to do about this bill?|Share it equally|Divide it two-thirds and one-third ~ This was the man's idea. She says maybe next month.|Let the woman pay the extra ~ She guessed this, but he had another idea.|Wait until next month to pay ~ Nobody says this.|What if we call this one even|\"Call it even\" means share it 50/50.",
 "What does the woman plan to buy?|Something that will warm her feet cheaply|A timer for the lamp ~ The man will get the timer.|A quieter heater ~ It is a mat, not a heater.|A bigger and warmer tank for the fish ~ Nobody says this.|I'll get one of those heated mats|A heated mat uses a tenth of the power.",
 "What do they discover in the end?|The bill is not unusually high|The bill was sent to the wrong address ~ Nobody says this.|The bill has already been paid ~ Nobody says this.|The bill should have been $90 ~ It is $94 a month, for two months.|So it's ninety-four a month|The bill is for two months, so $94 a month is normal."])]),

dict(id="b20", title="A surprise visitor", intro="You will hear a conversation between a woman and a man who own a small hotel together.", A="af_aoede", B="am_echo", an="Silvia", bn="Bernard", secs=[
("""A: Bernard, don't turn around. The man at the corner table, with the notebook. I think he's a reviewer.
B: The one in the green jacket? He's a birdwatcher. He told me so.
A: That's exactly what a reviewer would say. He ran his finger along the window. I saw him.
B: Maybe he saw a bird.
A: And he ordered three breakfasts. The eggs, the pancakes, and the fish. Who orders three breakfasts?
B: Someone who's been in a swamp since five.
A: He asked me how long we'd owned the place, and whether the bread was homemade.
B: What did you say?
A: I said, of course. And it is, on weekends.
B: It's Tuesday, Silvia.
A: I panicked! What if he puts it in the magazine?
B: Then we'll bake every day. It'd do us good. Look, even if he is one, what would you do differently?
A: I'd give him the good room. I'd take that horrible painting down.
B: That's my aunt's painting.
A: I know whose it is.
B: What I'm saying is, he's had the same smile, and the same coffee, as everybody else. If that isn't good enough, then we shouldn't be in the guidebook.
A: You're very calm for somebody who's just burned the toast.
B: Did I? Oh, no. Take him some of the plum jam. The one from last summer.
A: I thought we weren't doing anything different!
B: That's not for the reviewer. That's for a man who got burned toast.
A: He's getting up. He's coming over. Smile, Bernard.
B: I am smiling. What's he got in his hand?
A: It's a feather. It's... He wants to know if we've got a vase.
B: I told you.
A: All right. All right, he's a birdwatcher. I'm still taking the painting down.
B: You're not touching that painting. He told me he liked it.
A: Then he's definitely not a reviewer.""",
["What does the woman believe about the guest?|He is secretly judging the hotel|He is unhappy with his breakfast ~ He ordered three breakfasts.|He is planning to buy the hotel ~ He asked how long they had owned it, but she thinks of something else.|He has taken something from the window ~ He only ran his finger along it.|I think he's a reviewer|She thinks he is a reviewer who writes about hotels.",
 "What did the woman say that was not completely true?|That the bread was homemade|That they had owned the hotel for years ~ She only repeats his question.|That the fish was fresh ~ Nobody says this.|That there was a better room free ~ She says what she would do, not that a room is free.|And it is, on weekends|The bread is homemade only on weekends, and today is Tuesday.",
 "What is the man's opinion?|All guests should be treated the same|Reviewers should get the best room ~ This is the woman's idea.|The hotel does not need reviews ~ Nobody says this.|The bread is better than the toast ~ Nobody says this.|he's had the same smile, and the same coffee, as everybody else|Every guest gets the same smile and the same coffee.",
 "Why does the man offer the jam?|To make up for a mistake|To impress a reviewer ~ He says \"That's not for the reviewer.\"|To use up last summer's fruit ~ The jam is from last summer, but that is not the reason.|To replace the fish ~ Nobody says this.|That's for a man who got burned toast|He burned the toast, so he gives jam to say sorry.",
 "What does the woman imply in her last remark?|Nobody with good taste would like the painting|The guest has lied about his job ~ The opposite: now she believes him.|The painting should be sold to the guest who likes it ~ Nobody says this.|Reviewers never talk about paintings ~ Nobody says this.|Then he's definitely not a reviewer|She means a reviewer could never like that painting."])]),
]
