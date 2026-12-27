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
["Why did the man get lost?|The directions left something out.|He forgot which way to turn ~ همون‌طور که گفته بود پیچید چپ|He was reading an old map ~ گفته نشد|He was looking for the wrong house number ~ شماره عجیبه، ولی هنوز به خیابون نرسیده|I forgot about that|یه چراغ جدید هست که زن یادش رفته بود بگه.",
 "What does the woman tell the man to do at the fence?|Turn right|Turn left ~ چپ به بزرگراه برمی‌گرده|Turn around ~ این رو جلوی قبرستون باید انجام بده|Look for a place to park ~ پارک تو حیاط خونه‌ست|Turn right there, not left|«right, not left»: هر دو جهت رو می‌شنوی.",
 "What should the man look for to find the house?|A door of a certain colour|The number twenty-nine ~ گفت بیست و نه وجود نداره|A green door ~ قبلاً سبز بود، یکشنبه آبی شد|A house beside the church ~ کلیسا دورتره|Look for the blue door|در آبی. شماره‌ها گیج‌کننده‌ان.",
 "What does the woman suggest about the plant?|She does not mind that it is damaged.|She would have preferred more wine ~ گفته نشد|She thinks it should go in the garden ~ گفته نشد|She is surprised that he remembered it ~ گفته نشد|I'm sure it'll recover|«It was standing up when I left» یعنی الان افتاده. زن میگه خوب میشه.",
 "Why did the man wait so long before calling?|He hoped to manage without help.|He did not want to interrupt dinner ~ منطقیه، ولی دلیلش غرورش بود|His phone was not working ~ الان داره زنگ می‌زنه|He thought he was early ~ از شش و نیم دور می‌زنه|I had this idea that I'd find it by myself|می‌خواست خودش پیدا کنه."])]),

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
["What confuses the woman at first?|The name of the place|The time of the dentist appointment ~ وقت دکترش رو خودش می‌دونه|The day that they are meeting ~ جمعه، مشکلی نیست|The type of food that is served ~ دامپلینگ، روشنه|Why would we go to a night market at lunch?|اسمش «night market» هست، ولی از یازده صبح بازه.",
 "What does the man say about Heron Lane?|It does not look like a real street.|It is on the left side of Main ~ سمت راست|It comes just before the theatre ~ بعد از تئاتره|It is named after a swan ~ اول گفت Swan، بعد تصحیح کرد|It looks like somebody's driveway|شبیه ورودی پارکینگ خونه‌ست.",
 "How can people usually recognize the restaurant?|By the people waiting outside|By the sign above the door ~ گفت تابلو نداره|By the garage next to the theatre ~ گاراژ ته کوچه‌ست، نه کنار تئاتر|By the smell of the soup ~ گفته نشد|There's usually a line, so you can't miss it|از صفی که جلوش هست.",
 "What will the man do on Friday?|Wait in line before she arrives|Meet her at the dentist's ~ خودش تنها پیاده میاد|Call Denver for her ~ تماس Denver مال زنه|Bring lunch back to the office ~ همون‌جا می‌خورن|I'll go early, and stand in line for both of us|زودتر میره تو صف.",
 "What does the man imply at the end?|The woman often says that she will pay.|The woman paid the last time ~ برعکس، مرد پول داد|He does not want to pay for lunch again ~ داره می‌پردازه، فقط شوخی می‌کنه|He will lend her some cash ~ گفته نشد|That's what you said last time, too|یعنی هر دفعه میگه من میدم، ولی نمیشه."])]),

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
["How did the woman find out about the problem?|She tested the tent on purpose.|She got wet on a previous trip ~ نه، تو حیاط امتحان کرد|She was told by a neighbour ~ Marty فقط ممکن بود چادر قرض بده|She noticed it when it rained ~ با شلنگ آب ریخت، بارون نبود|I turned the hose on it|عمداً روش آب گرفت که ببینه.",
 "Why does the woman not want to borrow a tent?|The owner would complain about any damage.|The owner's tent is scratched ~ خراش مال یخدونه|The owner lives too far away ~ گفته نشد|The owner needs it for a trip that weekend ~ گفته نشد|we heard about the scratch for a year|یک سال به خاطر یه خراش غر زد.",
 "What does the man forget?|His daughter's age|The date of the trip ~ فردا ظهر، می‌دونه|The time that the store closes ~ زن گفت و اون حساب کرد|The rule about fishing licences ~ قانون رو تقریباً درست می‌دونه، سن رو یادش رفته|She turned sixteen in March, Phil|دخترش شانزده ساله شده و دیگه مجوز می‌خواد.",
 "What does the woman ask the man to do differently this year?|Put the tent in the car at the end|Pack the car in the dark ~ پارسال تو تاریکی گیر افتادن|Bring a spare tire ~ یه اشاره به اشتباه قبلیشه|Leave the tent at the bottom ~ دقیقاً اشتباه پارسال|You put the tent in first|پارسال اول گذاشت و رفت زیر همه چی. «Tent goes in last».",
 "What does the woman mean by mentioning the spare tire?|He has been wrong about such things before.|The car needs to be repaired ~ گفته نشد|They will not need to take one on this trip ~ برعکس|He should buy one at the store ~ گفته نشد|That's what you said about the spare tire|یعنی اون دفعه هم گفتی لازم نمیشه و لازم شد."])]),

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
["What is the man concerned about?|A volunteer is working too slowly.|A volunteer is not reading the labels ~ برعکس، همه رو می‌خونه|A volunteer has stopped coming ~ می‌ترسه بره، ولی هنوز هست|A volunteer cannot lift heavy things ~ تنها کسیه که می‌تونه|he stood there for twenty minutes, reading the labels|«Nothing. That's the problem» یعنی کار جلو نمیره.",
 "Why does the woman feel responsible?|Her instructions were too strict.|She forgot to train the volunteer ~ آموزش داد، زیادی جدی|She brought in some bad tuna ~ «that thing with the tuna» یه اتفاق قبلیه|She asked him to serve forty families ~ خانواده‌ها منتظر بودن|I might have made it sound a bit serious|جوری گفت که اون همه قوطی‌ها رو چک می‌کنه.",
 "What does the woman suggest?|Giving Anthony a task that suits his experience|Asking Anthony to stop carrying the heavy potatoes ~ گفت می‌تونه هر دو رو انجام بده|Letting Anthony work on Sundays instead ~ یکشنبه وقت حساب‌کتاب خود مرده|Paying Anthony eleven dollars ~ یازده دلار اختلاف حسابه|he was an accountant|حسابدار بوده، پس دفترها رو بده به اون.",
 "What do we learn about Anthony?|He lost his wife not long ago.|He knits as a hobby ~ دستکش‌ها رو زنش بافته|He was fired after forty years ~ چهل سال سابقه، اخراج گفته نشد|He often talks about his family ~ گفت درباره‌ش حرف نمی‌زنه|His wife passed away last winter|زمستون پارسال زنش فوت کرده.",
 "What will the man most likely do next?|Speak to Anthony in a friendly way|Tell Anthony to work faster ~ از فشار آوردن پشیمون شد|Check the accounts on his own ~ می‌خواد بسپره به Anthony|Buy Anthony a new pair of mittens ~ گفته نشد|I'll take him for a coffee after the shift|بعد از شیفت با هم قهوه می‌خورن و پیشنهاد رو میده."])]),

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
["What do the parents think is the real reason their son wants to quit?|He is nervous about performing.|He no longer enjoys music ~ شب‌ها خودش می‌زنه|He does not like his teacher ~ گفته نشد|He would rather play hockey ~ هاکی مال بچگی پدره|So it isn't the piano he wants to quit|مشکل اجرا جلوی صد نفره، نه خود پیانو.",
 "Why does the mother mention swimming?|To show that quitting can be a mistake|To suggest another activity for their son ~ پیشنهاد نبود|To explain why she likes the water ~ برعکس، هنوز می‌ترسه|To agree with the father ~ مخالف حذف کامل رسیتاله|I still can't put my face in the water|پدر و مادرش گذاشتن ول کنه و هنوز پشیمونه.",
 "What solution do they come up with?|Having their son perform with a friend|Letting their son miss the recital ~ پیشنهاد اول پدر بود و رد شد|Moving the recital to another evening ~ برنامه چاپ شده|Finding their son a new teacher ~ گفته نشد|What if he plays, but not alone?|دونوازی با دوستش Milo.",
 "What does the father say about Mrs. Hobart?|She is not as strict as she seems.|She is upset about a late payment ~ این نگرانی مادره|She has already refused the idea ~ هنوز نپرسیدن|She prefers an empty chair to a duet ~ برعکس|She only looks frightening|فقط ظاهرش ترسناکه.",
 "Why do they plan to speak to Milo first?|His opinion will influence their son.|His mother must give permission ~ گفته نشد|He knows Mrs. Hobart better ~ گفته نشد|He is a better cook than the father ~ پنکیک رو پدر درست می‌کنه|If Milo thinks that it's cool, it's done|اگه Milo خوشش بیاد، Eli هم قبول می‌کنه."])]),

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
["What is the woman's problem?|She is not dressed for the occasion.|She has missed her turn ~ نوبتشون بعد از ناهاره|She does not like her new haircut ~ عکس جدید می‌خواد چون موهاش عوض شده|She has left her scarf at home ~ شال آبی همراهشه|I'm in a sweater with a reindeer on it!|روز عکسه و پلیور گوزنی با دماغ چراغ‌دار پوشیده.",
 "Why won't the woman borrow a jacket from Bev?|They recently had a disagreement.|The jacket is the wrong size ~ گفته نشد|The jacket is only for funerals ~ اسمیه که خودش گذاشته، شوخی|Bev is away in Toronto ~ زن Derek تورنتوئه|We had words about the parking|«had words» یعنی دعوا کردیم. و همین دوشنبه بوده.",
 "What solution do they find?|Covering the sweater with something|Going home to change clothes ~ چهل دقیقه راهه|Asking for a later time ~ گفته نشد|Using the old photograph again ~ هشت سال پیشه و نمی‌خوادش|Put your scarf over it|پلیور رو برعکس می‌کنه و شال می‌ندازه روش.",
 "Why did the man look unhappy in his last photo?|Something bad had happened to him that day.|He does not like having his picture taken ~ گفته نشد|He had spilled soup on his tie ~ سوپ مال امروزه|He had argued with the photographer ~ گفته نشد|Somebody had. It was that morning|زن به شوخی گفت انگار ماشینت رو دزدیدن. واقعاً دزدیده بودن!",
 "What does the man discover at the end?|His own clothes are dirty.|His tie is the wrong colour ~ لکه داره، نه رنگ اشتباه|The soup is too hot to eat ~ گفته نشد|The time of the photo has changed ~ گفته نشد|You've already got some on your tie|سوپ گوجه ریخته رو کراواتش."])]),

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
["What happened on Saturday?|The dog ate something he should not have.|The dog ran away while she was in the shower ~ گفته نشد|The dog became very ill ~ گفت «Not at all»|The dog damaged the bathtub ~ شوخی: از تشنگی کل وان رو خورد|It was a loaf of bread. A whole one|یه نون کامل خورد.",
 "Why did the woman call the vet?|She was worried about an ingredient.|The dog would not drink any water ~ برعکس، خیلی تشنه بود|The dog had fallen in the shower ~ خودش حموم بود|She wanted to know what to feed him ~ گفته نشد|in case it had raisins in it|کشمش برای سگ خطرناکه، ولی نون نداشت.",
 "Why does the woman blame herself?|She did not follow her friend's advice.|She stayed in the shower too long ~ پنج دقیقه بود|She fed the dog too much ~ خودش برداشت|She let the dog sleep on the bed ~ این مشکلی نبود|You did warn me about the counter|دوستش گفته بود چیزی رو کانتر نذار.",
 "What does the woman imply about her husband?|He enjoyed having the dog there.|He refused to take the dog out ~ روزی سه بار برد|He is afraid of dogs ~ فقط رفت رو مبل چون جا نبود|He has agreed to get a dog ~ میگه صبر کنیم|he went for three walks a day|خودش میگه صبر کنیم، ولی رفتارش نشون میده خوشش اومده.",
 "What has the woman already done?|Prepared for the dog's next visit|Told her husband about August ~ گفت هنوز نگفتم|Put the dog's name down at a kennel ~ مرد می‌خواست این کار رو بکنه|Chosen a dog of her own ~ فقط داره فکر می‌کنه|I've bought a bread box|جانونی قفل‌دار خریده، پس تصمیمش رو گرفته."])]),

dict(id="b18", title="The community play", intro="You will hear a conversation between a woman and a man who are in a theatre group.", A="af_nicole", B="am_fenrir", an="Gwen", bn="Hugh", secs=[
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
["What is the problem?|An actor is unable to speak.|An actor has forgotten his lines ~ صداش گرفته، حفظه|The hall is not available on Thursday ~ پول سالن رو دادن|Not enough tickets have been sold ~ ۲۶۰ تا فروختن|He's got laryngitis|حنجره‌ش ملتهبه و صداش درنمیاد: «He can't make a sound».",
 "Why does the woman think the man can play the part?|She has seen him following the words.|He played a king many years ago ~ چوپان بود، کلاس دوم|He told her that he wanted to act ~ برعکس، نمی‌خواد|He has practised it with Martin ~ گفته نشد|moving your lips|نه هفته همراه بازیگر لب زده، یعنی متن رو حفظه.",
 "What does the woman reveal about Frank?|She had asked him first.|He is better than Martin ~ گفته نشد|He refused to help ~ آریزوناست، نه اینکه قبول نکنه|He has never played the part ~ ۱۹۹۸ بازی کرده|I called him before I called you|قبل از Hugh به Frank زنگ زده.",
 "How will the woman make it easier for the man?|By hiding the words in something he holds|By giving him fewer lines ~ حرکت‌ها رو کم می‌کنه، نه متن رو|By having her daughter whisper to him ~ دخترش نور رو می‌گیره|By moving the show to Friday ~ گفته نشد|We'll put the script inside the big book|متن داخل کتابی که دستشه.",
 "What does the man realize about the costume?|The woman expected him to say yes.|It belongs to a taller person than Martin ~ Martin خودش قدبلنده|It will not be ready by Thursday ~ دارن کوتاهش می‌کنن|It was made for a shepherd ~ شوخی مدرسه|She happened to use your measurements|قبل از قبول کردنش لباس رو اندازه اون می‌کردن."])]),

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
["What does the man think caused the higher bill?|Equipment the woman uses while working|A new fish tank ~ این جواب زنه|A small plane that flies near the building ~ صدای بخاری رو توصیف کرد|A rise in the price of power ~ گفته نشد|And the heater under the desk|بخاری زیر میز، نه لپ‌تاپ.",
 "What does the woman point out?|The man uses a lot of power as well.|Her laptop uses more than a light bulb ~ گفت تقریباً به اندازه یه لامپ|The heater belongs to the man ~ مال خودشه|The fish tank should be sold ~ خودش هم دوستش داره|Who had the fish tank running all winter?|آکواریوم با لامپ و پمپ هم برق می‌بره.",
 "What do they agree to do about this bill?|Share it equally|Divide it two-thirds and one-third ~ پیشنهاد مرد بود. زن گفت شاید ماه بعد|Let the woman pay the extra ~ حدس زن بود|Wait until next month to pay ~ گفته نشد|What if we call this one even|«call it even» یعنی نصف‌نصف.",
 "What does the woman plan to buy?|Something that will warm her feet cheaply|A timer for the lamp ~ مرد این کار رو می‌کنه|A quieter heater ~ زیرانداز گرم، نه بخاری|A bigger and warmer tank for the fish ~ گفته نشد|I'll get one of those heated mats|زیرپایی گرم که یک‌دهم برق مصرف می‌کنه.",
 "What do they discover in the end?|The bill is not unusually high.|The bill was sent to the wrong address ~ گفته نشد|The bill has already been paid ~ گفته نشد|The bill should have been $90 ~ برای دو ماهه، ماهی ۹۴|So it's ninety-four a month|قبض دو ماهه‌ست، پس عادیه. کل بحث الکی بود!"])]),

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
["What does the woman believe about the guest?|He is secretly judging the hotel.|He is unhappy with his breakfast ~ سه تا سفارش داد|He is planning to buy the hotel ~ پرسید چند ساله صاحبشین، ولی حدس زن چیز دیگه‌ست|He has taken something from the window ~ فقط انگشت کشید|I think he's a reviewer|فکر می‌کنه منتقد هتله و مخفیانه نمره میده.",
 "What did the woman say that was not completely true?|That the bread was homemade|That they had owned the hotel for years ~ فقط سؤالش رو نقل کرد|That the fish was fresh ~ گفته نشد|That there was a better room free ~ گفت اتاق خوب رو می‌دادم|And it is, on weekends|فقط آخر هفته‌ها خونگیه و امروز سه‌شنبه‌ست.",
 "What is the man's opinion?|All guests should be treated the same.|Reviewers should get the best room ~ این حرف زنه|The hotel does not need reviews ~ گفته نشد|The bread is better than the toast ~ گفته نشد|he's had the same smile, and the same coffee, as everybody else|باید با همه یکسان رفتار کرد.",
 "Why does the man offer the jam?|To make up for a mistake|To impress a reviewer ~ گفت «That's not for the reviewer»|To use up last summer's fruit ~ مربا مال پارساله، دلیل نبود|To replace the fish ~ گفته نشد|That's for a man who got burned toast|نون سوخته رو جبران می‌کنه.",
 "What does the woman imply in her last remark?|Nobody with good taste would like the painting.|The guest has lied about his job ~ برعکس، حالا باور کرد|The painting should be sold to the guest who likes it ~ گفته نشد|Reviewers never talk about paintings ~ گفته نشد|Then he's definitely not a reviewer|یعنی کسی که از اون نقاشی خوشش بیاد نمی‌تونه منتقد باشه."])]),
]
