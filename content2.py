# Same format as content.py
SETS = [
dict(id="s9", title="A cake for Saturday", intro="You will hear a conversation between a man and a woman in a bakery. The man has ordered a cake.", A="af_heart", B="am_eric", an="Baker", bn="Customer", secs=[
("""A: Good morning! Are you here to pick something up?
B: Not yet. I ordered a birthday cake for Saturday, and I need to change it. The name is Warren Pike.
A: Pike, Pike. Here we go. A large chocolate cake with strawberries on top, and it says, Happy Sixth Birthday, Daniel.
B: That's the one. But my wife spoke to some of the other parents last night, and one of the children has a nut allergy. A serious one. So I wanted to ask about the ingredients.
A: I'm glad you did. There are no nuts in the chocolate cake itself. But we make almond cookies in the same kitchen, on the same tables.
B: So there could be tiny pieces in it.
A: Exactly. We clean everything, of course, but I'd never promise a parent that it's completely safe.
B: I appreciate that. I went to a different bakery first, before I came to you, and the man there just laughed and told me not to worry.
A: Goodness. No, you should always worry about that. How many children are coming?
B: Fourteen, plus about eight adults. And the party's at two o'clock, so I don't have a lot of time to find something else.""",
["Why did the man come to the bakery?|He is concerned about an allergy.|He is there to collect his cake.|He wants a different message on it.|He has to change the date.|one of the children has a nut allergy|یکی از بچه‌ها به مغزها حساسیت داره. کیک برای شنبه‌ست و هنوز نیومده ببرتش.",
 "Why does the woman think the cake may not be safe?|Nuts are used in the same kitchen.|The chocolate contains nuts.|The tables are not cleaned.|There are almonds on top of it.|we make almond cookies in the same kitchen|خود کیک مغز نداره، ولی روی همون میزها کلوچه بادومی درست میشه.",
 "What does the woman think of the other baker's answer?|It was careless.|It was amusing.|It was correct.|It was too long.|you should always worry about that|اون نانوا خندیده بود. «Goodness» با این لحن یعنی کارش رو نمی‌پسنده."]),
("""A: Well, let's think. One idea is that you keep this cake for everybody else, and buy a small one for that child from a nut-free bakery.
B: I thought of that. But they're six years old. They touch everything, and they share. I'd be watching their hands all afternoon.
A: That's true. The second idea is an ice cream cake. We don't make those here. They come from a factory in Langley that doesn't allow any nuts in the building.
B: Oh, that's interesting. Would it be big enough for twenty-two people?
A: One of them serves about twelve, so you'd want two. They're thirty-four dollars each.
B: And how much was I paying for the chocolate one?
A: Seventy-five. So you'd actually save a few dollars.
B: That's not what matters, but my wife will be pleased. What about flavours?
A: I have vanilla, mint, and a chocolate and cherry one.
B: Daniel would live on mint ice cream if we let him. So one mint, for sure. And vanilla for the other, I guess. Everybody eats vanilla.
A: You'd be surprised, but yes, it's the safe choice.""",
["Why does the man reject the woman's first idea?|The children would share their food.|The other bakery is too far away.|A small cake would cost too much.|The child would feel left out.|They touch everything, and they share|بچه‌های شش ساله غذاشون رو با هم قسمت می‌کنن، پس کیک جدا فایده نداره.",
 "How much will the two ice cream cakes cost?|$68|$34|$75|$41|They're thirty-four dollars each|هر کدوم ۳۴ دلار، دوتا میشه ۶۸. قیمت کیک شکلاتی ۷۵ بود.",
 "Why does the man choose vanilla?|Most people like it.|It is his son's favourite.|It is the cheapest flavour.|It contains no milk.|Everybody eats vanilla|وانیل رو همه می‌خورن. اونی که پسرش عاشقشه نعناست."]),
("""B: Can you still write his name on an ice cream cake?
A: I can, but only on the vanilla one. The green is too dark for the writing to show up.
B: That's fine. Now, how do I keep them frozen? The party's in a park.
A: Oh! In a park, in July? That's a bit of a problem. They'll start to melt in about twenty minutes.
B: Hmm. We were going to do games first, and the cake around three thirty.
A: How far is the park from here?
B: Five minutes by car. I'm pretty much around the corner.
A: Then don't take them with you at two. Leave them in our freezer, and send someone to get them at three fifteen.
B: Would you mind? That solves everything. My brother can do that. He always disappears when the games start, anyway.
A: Ha! Give him a job, then. We close at four on Saturdays, so make sure he isn't late.
B: I'll set an alarm on his phone. Should I pay the difference now?
A: There's nothing to pay. I owe you seven dollars, actually. Would you like it back, or shall I add some candles?
B: Candles would be great. Six, please. I nearly forgot those.""",
["What do the speakers decide about the cakes on Saturday?|Someone will collect them during the party.|The bakery will deliver them to the park.|They will be served before the games.|The man will take them at two o'clock.|send someone to get them at three fifteen|برادرش ساعت ۳:۱۵، وسط مهمونی، میاد کیک‌ها رو می‌بره که آب نشن.",
 "What will the man receive instead of seven dollars?|Candles|Cookies|A second message|A box with ice|Candles would be great|به جای پس گرفتن ۷ دلار، شمع می‌گیره."])]),

dict(id="s10", title="A flat tire", intro="You will hear a conversation between a woman and a man at the side of a road. The woman's bicycle has a problem.", A="am_michael", B="af_nova", an="Man", bn="Cyclist", secs=[
("""A: Hi. Is everything all right? Do you need a hand?
B: Oh, thanks for stopping. I've got a flat tire. I think I rode over some glass back there, near the bridge.
A: That's bad luck. Do you have a spare tube with you?
B: I do, actually. I even have a pump. What I don't have is any idea how to do it. My boyfriend usually takes care of this kind of thing.
A: Is he nearby?
B: He's in Montreal until Sunday. I tried a video call, but there's hardly any signal out here.
A: I know. It gets better once you pass the farm. Where are you heading?
B: To the ferry. I'm supposed to be on the one o'clock, to meet some friends on the island. We've rented a cabin.
A: It's five after twelve now, and the ferry's what, eight kilometres away?
B: Nine. And they stop letting bikes on fifteen minutes before it leaves. So I was already going to be cutting it close.
A: Well, let's have a look at it. It's the back wheel, I see. That's the harder one, naturally.
B: Naturally! That's the kind of day I'm having.""",
["What does the woman need?|Help changing a tube|A pump for her tire|Directions to the ferry|A phone to call a friend|What I don't have is any idea how to do it|لاستیک یدک و تلمبه داره، ولی بلد نیست عوضش کنه.",
 "Where is the woman going?|To meet friends on an island|To visit her boyfriend|To work at a farm|To a repair shop near the bridge|to meet some friends on the island|با دوستاش تو جزیره کلبه گرفتن. دوست‌پسرش مونترآله.",
 "By what time must the woman reach the ferry?|12:45|1:00|12:05|1:15|they stop letting bikes on fifteen minutes before it leaves|کشتی ساعت ۱ میره و ۱۵ دقیقه قبلش دیگه دوچرخه راه نمیدن: ۱۲:۴۵."]),
("""A: Okay, good news and bad news. The tube is easy. I can do that in ten minutes. But look at the tire itself.
B: Oh no. Is that a hole?
A: It's a cut, about two centimetres long. If I put a new tube in there, it'll push out through the cut and go flat again.
B: So I need a new tire. There's no shop out here, is there?
A: There's one in the village, but it's closed on Mondays.
B: Of course it is. So I'm stuck.
A: Hang on. There's an old trick. You put something strong between the tube and the tire, to cover the cut. Some people even use a folded five-dollar bill.
B: You're joking. Money?
A: It works because the bills here are plastic. It won't last forever, but it should get you nine kilometres, as long as you go slowly.
B: If I go slowly, I'll miss the boat.
A: Hmm, good point. When's the next one?
B: Three thirty. It's not the end of the world, I suppose. But my friends have no food. I've got all the groceries in these bags!
A: Oh, dear. Then we'd better get you on that first one.""",
["What is the more serious problem?|The tire has a cut in it.|The tube is the wrong size.|The back wheel is bent.|The pump does not work.|It's a cut, about two centimetres long|تیوب راحته، ولی خود لاستیک ۲ سانت پاره شده.",
 "Why does the man mention a five-dollar bill?|It can be used for the repair.|It is the price of a new tube.|It is the cost of the ferry.|He wants to be paid for helping.|Some people even use a folded five-dollar bill|اسکناس تاشده رو می‌ذارن بین تیوب و لاستیک که پارگی رو بپوشونه.",
 "Why is it important for the woman to catch the early ferry?|She is carrying the food.|There are no later boats.|She has the key to the cabin.|Her friends will leave at 3:30.|I've got all the groceries in these bags|همه خریدها پیش اونه و دوستاش غذا ندارن. کشتی بعدی ۳:۳۰ هست."]),
("""A: Listen, my truck is parked just up the hill. Your bike would fit in the back. I could drive you there in ten minutes.
B: That's incredibly kind, but I couldn't ask you to do that. You were on your way somewhere.
A: Only to the hardware store, and that's in the same direction.
B: Honestly? Well, then, yes. Thank you so much. But what about when I get to the other side? I'll still have a flat tire.
A: How far is the cabin from the dock?
B: Two or three kilometres. I could walk it.
A: Then let's do the repair at the ferry, while you wait. If the money trick works, great. If not, it's a nice walk.
B: Perfect. And is there a bike shop on the island?
A: A small one, beside the post office. It's run by a woman called Joan. Tell her Pete sent you, and she'll be nice to you.
B: Isn't she nice to everybody?
A: Not before her coffee. Okay, stay here with your bags, and I'll go and get the truck.
B: All right. I'll send my friends a message while you're gone. Well, I'll try. One bar!""",
["What do the speakers agree to do?|Drive to the ferry together|Fix the tire before leaving|Ride slowly to the dock|Go to the hardware store first|I could drive you there in ten minutes|با وانت مرد میرن اسکله و تعمیر رو اونجا انجام میدن.",
 "What does the man suggest about Joan?|She can be unfriendly early in the day.|She works at the post office.|She charges visitors too much.|She sells very good coffee.|Not before her coffee|به شوخی میگه Joan تا قهوه نخورده بداخلاقه."])]),

dict(id="s11", title="The wrong hotel room", intro="You will hear a conversation between a man and a woman at a hotel front desk. The man has just checked in.", A="af_bella", B="am_adam", an="Clerk", bn="Guest", secs=[
("""A: Good evening, sir. Is everything all right with your room?
B: Well, no, not quite. I'm in four twelve. I booked a room with two beds, and there's only one in there.
A: Oh, I'm sorry. Let me look at that. Mr. Delgado, right? It says here one queen bed, non-smoking, for two nights.
B: I have the confirmation on my phone. See? Two double beds. I'm travelling with my son. He's fifteen, and he's nearly two metres tall. We're not sharing a bed.
A: No, I can see that wouldn't work. Hmm. You booked through a travel website, didn't you?
B: Yes, about a month ago. It was the cheapest one I could find.
A: That's what happened, I think. Sometimes the website sends us the number of guests, but not the type of bed. It's happened three times this week.
B: So it's not something I did.
A: Not at all. I just wish they'd fix it. The trouble is, there's a volleyball tournament in town, and we're almost completely full tonight.
B: I know. That's why we're here. My son's team plays at eight in the morning, so I'd like him to get some sleep.""",
["What is wrong with the man's room?|It does not have enough beds.|It smells of cigarette smoke.|It is too small for a tall person.|It is booked for only one night.|I booked a room with two beds, and there's only one|دو تخت رزرو کرده بود، ولی اتاق یه تخت داره.",
 "Who does the woman think caused the mistake?|A booking website|The guest himself|A hotel employee|The volleyball team|Sometimes the website sends us the number of guests|سایت رزرو نوع تخت رو نفرستاده. این هفته سه بار پیش اومده.",
 "Why is the man in town?|His son is in a competition.|He is on a business trip.|He coaches a school team.|He is visiting his family.|My son's team plays at eight in the morning|پسرش تو مسابقات والیباله."]),
("""A: Let me see what I can do. Okay. I have one room with two beds, but it's a smoking room, on the second floor.
B: No, that won't do. My son has asthma.
A: Then definitely not. The other thing I can offer is a folding bed. I can have one brought up to your room right away.
B: How big is it? I'm serious about his height.
A: It's a hundred and ninety centimetres. His feet might hang over the end.
B: They would. I suppose I could take that one, and he could have the big bed. But I've got a bad back, and I did the driving today. Six hours.
A: I see. Then there's one more possibility. We have a suite on the top floor. It has a bedroom with a king bed, and a sofa in the living room that opens into a full-size bed.
B: That sounds wonderful, and very expensive.
A: Normally, it's two hundred and ninety a night. You paid one forty-five.
B: So it's exactly double. I'm sorry, but I can't do that.""",
["Why does the man refuse the room on the second floor?|It could harm his son's health.|It is on a noisy floor.|It has only one bed.|It is far from the elevator.|My son has asthma|اتاق سیگاریه و پسرش آسم داره.",
 "Why doesn't the man want to use the folding bed himself?|He has back trouble.|He is too tall for it.|He has to leave very early.|He thinks it costs extra.|I've got a bad back|کمردرد داره و شش ساعت هم رانندگی کرده. قدبلند پسرشه.",
 "What is the regular price of the suite?|$290 a night|$145 a night|$190 a night|$435 a night|it's two hundred and ninety a night|سوئیت ۲۹۰، اتاق خودش ۱۴۵. عدد ۱۹۰ طول تخت تاشو بود."]),
("""A: No, wait. I'm not asking you to pay for it. It was booked wrong, and that room is empty tonight. I just need my manager to approve it.
B: Really? You could do that?
A: For tonight, I'm fairly sure. Tomorrow is harder, because someone has reserved it from Saturday. But a family is leaving in the morning, and their room has two double beds.
B: So we'd have to move again tomorrow.
A: I'm afraid so. But you wouldn't have to do it yourselves. Just pack your bags before you leave for the game, and we'll move them for you.
B: Well, that's more than fair. My son's going to think I won the lottery.
A: Let me call her now. Oh, and since the game is so early, you should know that breakfast doesn't start until seven thirty.
B: That's too late for us. We need to leave by seven.
A: Then I'll have the kitchen make up two bags for you. Just pick them up here at the desk. Sandwiches, fruit, and juice?
B: That would be perfect. Honestly, I came down here ready for an argument.
A: I could tell! Have a seat, and I'll be with you in a minute.""",
["What will the man have to do tomorrow?|Change rooms again|Pay for the suite|Find another hotel|Carry his bags downstairs|So we'd have to move again tomorrow|سوئیت فقط برای امشبه. فردا به اتاق دوتخته میرن، چمدون‌ها رو هم هتل می‌بره.",
 "How has the man's attitude changed?|From annoyed to grateful|From calm to worried|From cheerful to angry|From confused to bored|I came down here ready for an argument|با آمادگی دعوا اومده بود، ولی آخرش راضی و قدردانه."])]),

dict(id="s12", title="Finding a gym", intro="You will hear a conversation between a woman and a man at a fitness centre. The woman is thinking about joining.", A="am_puck", B="af_sarah", an="Staff member", bn="Visitor", secs=[
("""A: Hi there. Are you a member, or is this your first visit?
B: My first visit. I'm looking for a gym, but I'm a little nervous about it, to be honest. I haven't been in one for about ten years.
A: You'd be surprised how often I hear that. What made you decide to start again?
B: My knee. I hurt it when I fell on some ice last winter. It's better now, but my physiotherapist says the muscles around it are weak, and I need to build them up.
A: Did she give you any exercises?
B: Yes, a whole list. I did them at home for two weeks, and then, well, I got bored. I think I need to go somewhere, or I just won't do it.
A: That makes sense. And do you have an idea of when you'd come?
B: Early. I'm a teacher, so I'd have to be done by about seven thirty. I walked past another place on Fifth Avenue that looked nice, but it doesn't open until eight.
A: We open at five thirty on weekdays. And it's quiet until about six fifteen. Then the office people start coming in.
B: Quiet sounds good. I'd rather not have a big audience.""",
["Why does the woman want to join a gym?|To get stronger after an injury|To lose some weight|To learn how to skate|To meet other teachers|I need to build them up|زانوش زمستون پارسال آسیب دیده و باید عضله‌های دورش رو قوی کنه.",
 "What happened when the woman exercised at home?|She lost interest in it.|She hurt her knee again.|She became much stronger.|She forgot the exercises.|I got bored|بعد دو هفته حوصله‌ش سر رفت.",
 "What was wrong with the gym on Fifth Avenue?|It opens too late.|It is too crowded.|It is for office workers.|It is too expensive.|it doesn't open until eight|هشت باز میشه، ولی اون باید تا ۷:۳۰ کارش تموم بشه."]),
("""B: So how does the membership work?
A: There are two kinds. The full membership is fifty-nine dollars a month. That includes the pool, all the classes, and the machines. The basic one is thirty-five, and that's just the machines.
B: Is the pool warm? My physiotherapist mentioned swimming.
A: Twenty-eight degrees. But I should tell you, it's closed for repairs until the middle of next month.
B: Oh. So there's not much point in paying for it now.
A: That's what I'd say. Start with the basic one. You can move up whenever you want, and it takes about two minutes.
B: Do I have to sign up for a whole year?
A: No, it's month to month. You just have to give us thirty days' notice if you want to stop. There is a joining fee of forty dollars, though.
B: Hmm. I always hate those. What is it for, exactly?
A: It pays for your first meeting with a trainer. She'd look at your list from the physiotherapist, and show you which machines to use, and which to stay away from.
B: Oh, well, in that case, it's probably worth it. I don't want to do something silly and hurt my knee again.""",
["Why does the man recommend the basic membership?|The pool cannot be used now.|The classes are not suitable.|The full one lasts a whole year.|The machines are brand new.|it's closed for repairs until the middle of next month|استخر تا وسط ماه بعد تعطیله، پس پول اضافه دادن فایده نداره.",
 "What does the $40 fee include?|A session with a trainer|One month in the pool|A visit to a physiotherapist|Free classes for thirty days|It pays for your first meeting with a trainer|هزینه عضویت شامل اولین جلسه با مربیه.",
 "How does the woman's opinion of the fee change?|She decides it is reasonable.|She decides it is too high.|She thinks it is a trick.|She thinks it should be monthly.|it's probably worth it|اول گفت از این هزینه‌ها بدش میاد، ولی بعد گفت «worth it»."]),
("""A: Would you like to try it before you decide? I can give you a pass for three days, free.
B: That would be great. Could I start tomorrow morning?
A: Absolutely. But the trainer isn't part of the free pass, so I'd stick to the bicycles for now, and leave the heavy machines alone.
B: That's fine. Bicycles are on my list, anyway.
A: Good. Bring a lock for your locker. We sell them here, but they're twelve dollars, and you can get the same thing at the dollar store for about four.
B: Ha! You're not a very good salesman.
A: My boss says the same thing. Oh, and one more thing. The main door is locked before seven. You have to use the side entrance, by the parking lot. I'll give you a code.
B: Okay. And if I like it, when could I meet the trainer?
A: Her name is Simone. She's here Tuesdays and Thursdays. This week she's full, but I could put you down for next Tuesday at six in the morning.
B: Yes, please. That'll give me a reason to actually show up.
A: Perfect. I'll write it all down for you. And don't worry about an audience. At that hour, everyone's half asleep.""",
["Why does the woman say the man is not a good salesman?|He tells her where to buy a cheaper lock.|He forgets to mention the price.|He lets her use the gym for free.|He tells her not to use the machines.|you can get the same thing at the dollar store|خودش قفل می‌فروشه، ولی میگه همونو جای دیگه ارزون‌تر بخر.",
 "How should the woman enter the building tomorrow?|Through a side door|Through the main door|Through the pool entrance|Through an office next door|You have to use the side entrance|در اصلی قبل از هفت قفله، باید از در کناری با کد بره تو."])]),

dict(id="s13", title="A broken laptop", intro="You will hear a conversation between a man and a woman in a computer repair shop. The man's laptop is not working.", A="af_kore", B="am_liam", an="Technician", bn="Customer", secs=[
("""A: Hi. What seems to be the trouble?
B: I spilled coffee on my laptop. About an hour ago.
A: Oh boy. How much coffee?
B: Half a cup, maybe. I grabbed a towel right away, and I turned it upside down. And then I put it in a bag of rice.
A: Everybody does the rice. It doesn't really help, I'm afraid, but turning it over was smart. Did you switch it off?
B: It switched itself off. And then, well, I tried to turn it back on. A few times.
A: Ah. I wish you hadn't done that. If there's liquid inside, that's how the parts get damaged.
B: I panicked. I'm a graduate student, and my whole thesis is on there.
A: You have a copy somewhere, though, right?
B: Of most of it. My last backup was on the ninth, so I'd lose about ten days of work. And those were ten good days.
A: Okay. Well, take a deep breath. Even if the computer is dead, your files are probably fine. They're stored on a separate part, and coffee doesn't usually get that far.
B: Really? That's the best thing I've heard all day.""",
["What did the man do that was a mistake?|He tried to restart the laptop.|He turned the laptop over.|He dried it with a towel.|He waited too long to get help.|I tried to turn it back on|روشن کردن دوباره‌ش اشتباه بود. برنج فقط بی‌فایده‌ست و برعکس کردنش کار خوبی بود.",
 "What is the man most worried about?|Losing his recent work|Buying a new computer|Paying for the repair|Missing his classes|I'd lose about ten days of work|آخرین بکاپ مال نهم بوده و ده روز کار روی پایان‌نامه ممکنه از بین بره.",
 "What does the woman say about the man's files?|They are likely safe.|They are probably lost.|They have already been copied.|They should be deleted.|your files are probably fine|فایل‌ها جای جدایی ذخیره میشن و قهوه معمولاً بهشون نمی‌رسه."]),
("""A: So here's what I can do. I open it up, clean it, and let it dry for a full day. That's sixty dollars. After that, I turn it on and see what works.
B: And if it doesn't work?
A: Then I tell you which parts are broken, and what they cost. The keyboard is usually the first thing to go. That's around a hundred and twenty.
B: Okay. That's not as bad as I thought. What's the worst case?
A: The main board. That would be about six hundred. And your laptop is, what, five years old? At that point, I'd tell you to buy a new one.
B: Right. That makes sense. The thing is, I have a meeting with my supervisor on Wednesday morning, and I have to send her a chapter by tomorrow night.
A: Then forget about the laptop for now. Let's get your files first. I can take the drive out, and copy everything onto a memory stick. That takes about an hour.
B: You can do that today?
A: If you can wait. It's forty dollars, plus the stick, if you don't have one.
B: I've got one in my bag. Yes, please, let's do that. I can borrow my roommate's computer to finish the chapter.""",
["If the main board is broken, what would the woman advise?|Replacing the computer|Repairing the board|Waiting one more day|Changing the keyboard|At that point, I'd tell you to buy a new one|برد اصلی ۶۰۰ دلاره و لپ‌تاپ ۵ ساله‌ست، پس خرید نو بهتره.",
 "What must the man do by tomorrow night?|Send part of his thesis|Meet with his supervisor|Pick up his laptop|Return a borrowed computer|I have to send her a chapter by tomorrow night|فصل رو تا فردا شب باید بفرسته. جلسه چهارشنبه صبحه.",
 "What will the woman do first?|Copy the man's files|Clean the inside of the laptop|Order a new keyboard|Test the main board|Let's get your files first|اول فایل‌ها کپی میشن، تعمیر بعداً."]),
("""A: Okay, I'll start on that now. And should I go ahead with the cleaning, too?
B: Yes, I think so. When would I know if it's working?
A: It'll dry overnight and most of tomorrow. So I'd call you on Wednesday, after lunch.
B: Good, my meeting will be over by then.
A: And if it needs a keyboard, do I have your permission to order one, or should I check with you first?
B: Check with me first, please. I'm on a student budget.
A: Oh, are you at the university? Then you get fifteen percent off the work. I just need to see your student card.
B: Seriously? Here. I almost left it at home today.
A: It doesn't cover parts, only my time. But it helps. There's a café next door, if you want to wait there. Or maybe you've had enough coffee for one day.
B: Ha! I think I'll switch to tea. Is there anything else I should do?
A: Yes. When you get your files, save them in two different places. Tonight. Not on the tenth, not next month.
B: Tonight. I promise. I've learned my lesson.""",
["What does the man want the woman to do about a keyboard?|Ask him before ordering one|Order one right away|Find a used one|Clean the old one twice|Check with me first, please|بودجه‌ش دانشجوییه، پس قبل از سفارش باید ازش بپرسن.",
 "What does the discount apply to?|The woman's work|The new keyboard|The memory stick|The drinks next door|It doesn't cover parts, only my time|۱۵ درصد تخفیف فقط روی دستمزده، نه قطعه."])]),

dict(id="s14", title="A library mix-up", intro="You will hear a conversation between a woman and a man at a public library. The woman has received a notice.", A="am_fenrir", B="af_heart", an="Librarian", bn="Library user", secs=[
("""A: Hello. Can I help you find something?
B: It's more that you can help me lose something. I got an email saying I owe forty-one dollars for a book I've never heard of.
A: Oh dear. Do you have your library card?
B: Here you go. The book's called Building Garden Sheds. I live on the ninth floor. I don't even have a garden.
A: Hmm. According to this, it was borrowed on your card on the second of August, along with two picture books about dinosaurs.
B: Dinosaurs? Wait a minute. I did take out the dinosaur books. My nephew was staying with us that week. He's four.
A: So you were here that day.
B: Yes, but it was just him and me. And believe me, he wasn't interested in sheds.
A: Did you use the self-checkout machine?
B: I think so. There was a long line at the desk.
A: Then I might know what happened. If the person before you doesn't press the finish button, their last book can end up on the next person's card.
B: So somebody walked away with a book, and I'm paying for it!""",
["Why is the woman at the library?|She was charged for something by mistake.|She lost a book that she borrowed.|She is looking for a gardening book.|She wants to renew her library card.|I owe forty-one dollars for a book I've never heard of|برای کتابی که اصلاً نگرفته ۴۱ دلار ازش خواستن.",
 "Why did the woman borrow the dinosaur books?|A child was visiting her.|She was preparing a lesson.|Her son is interested in them.|A librarian recommended them.|My nephew was staying with us that week|برادرزاده/خواهرزاده چهارساله‌ش اون هفته پیششون بوده.",
 "What probably caused the problem?|Another person did not finish at the machine.|A librarian scanned the wrong card.|The woman pressed the wrong button.|The child took a book from the shelf.|If the person before you doesn't press the finish button|نفر قبلی دکمه پایان رو نزده و کتابش رفته رو کارت این خانم."]),
("""A: You won't have to pay, I'm sure. But I can't just remove it, because the system still thinks the book is missing. It's three months late.
B: So what do you need from me?
A: Nothing, really. First, I'll go and check the shelf. Sometimes a book comes back, and nobody scans it. If it's there, the charge disappears by itself.
B: And if it isn't there?
A: Then I'll look up who used the machine just before you. I can't tell you the name, of course, but I can send that person a message.
B: And what if they say they never had it?
A: Then my manager has to decide. But I'd tell her what you've told me, and I've never seen her say no to something like this.
B: Okay. The thing is, I can't borrow anything until this is fixed. It says my card is blocked. And I've got a book on hold that I've been waiting for since the summer.
A: Which one is it?
B: The new Louise Hartley mystery. The email said I have to pick it up by five o'clock today, or it goes to the next person.""",
["What will the man do first?|See if the book is on the shelf|Contact another library user|Speak to his manager|Cancel the woman's card|First, I'll go and check the shelf|«First» یعنی اول قفسه رو چک می‌کنه، بعد سراغ نفر قبلی میره.",
 "What does the man suggest about his manager?|She will likely agree with the woman.|She is hard to reach by phone.|She often refuses such requests.|She has seen the missing book.|I've never seen her say no to something like this|تا حالا ندیده مدیرش به همچین چیزی نه بگه.",
 "Why is the problem urgent for the woman?|She could lose a book she has reserved.|She has to return a book by five.|She is leaving town this evening.|The charge goes up every day.|or it goes to the next person|کتابی که رزرو کرده فقط تا ۵ امروز نگه داشته میشه و کارتش بسته‌ست."]),
("""A: Well, I can help with that part right now. I'll unblock your card for thirty days, while we sort this out.
B: Oh, wonderful. You have no idea how long I've been waiting.
A: I do, actually. There were eighty-six people on that list. I was number seventy.
B: Really? Then you've read it! Is it good? No, don't tell me anything.
A: I'll just say this. Don't start it at bedtime if you have to work the next day.
B: That's exactly what I wanted to hear. So, how will I find out about the other book?
A: I'll look for it this afternoon, and I'll email you before we close, whether I find it or not.
B: Thank you. And if I use that machine again, what should I do so this doesn't happen?
A: Before you scan anything, look at the screen. If you see a list of books, press cancel, and start over. And take the paper receipt. Most people don't bother.
B: I never do. I will from now on.
A: The mystery is on the shelf behind you, under the first three letters of your last name. You can check it out here with me. No machines.
B: Good. I think that machine and I need some time apart.""",
["What does the man suggest about the Louise Hartley book?|It is hard to stop reading.|It is too long for most people.|It is not as good as her others.|It is best read before sleeping.|Don't start it at bedtime|یعنی اونقدر جذابه که تا صبح بیدار می‌مونی.",
 "What does the man advise the woman to do next time?|Check the screen before scanning|Always go to the front desk|Keep her card in a safe place|Bring back her books earlier|Before you scan anything, look at the screen|قبل از اسکن صفحه رو ببینه و رسید کاغذی رو هم بگیره."])]),

dict(id="s15", title="Renting a car", intro="You will hear a conversation between a man and a woman at a car rental office. The man has a reservation.", A="af_jessica", B="am_onyx", an="Agent", bn="Customer", secs=[
("""A: Next, please. Good morning. Do you have a reservation?
B: Yes, under Osborne. A small car, for four days.
A: Osborne. Yes, I have it. Picking up today, and returning on Sunday. Could I see your licence and a credit card, please?
B: Here's the licence. And here's the card.
A: Thanks. Oh. The name on the card is Helen Osborne.
B: That's my wife. She made the booking online, because she's the organized one. She's at home with a cold, so I'm going by myself.
A: I see. I'm sorry, but the card has to belong to the driver. It's company policy.
B: But it's a joint account. We both use it.
A: I understand, and I believe you. But if your name isn't on the card, the computer won't let me go any further.
B: Well, I do have a card of my own, but it's nearly at the limit. I just paid for new tires on it. For our own car, which then broke down yesterday.
A: Oh no. After you bought the tires?
B: The very next day. It's in the shop until next week. That's the only reason I'm renting one at all.""",
["What problem does the woman find?|The card is not in the man's name.|The man's licence is not valid.|The booking is for a different day.|The car is no longer available.|the card has to belong to the driver|کارت به اسم همسرشه و باید مال خود راننده باشه.",
 "Why is the man's wife not with him?|She is sick.|She is at work.|She is fixing the car.|She does not like driving.|She's at home with a cold|«cold» یعنی سرماخوردگی، نه هوای سرد.",
 "Why does the man need to rent a car?|His own car is being repaired.|His own car needs new tires.|His wife is using their car.|He has never owned a car.|It's in the shop until next week|لاستیک‌ها رو قبلاً خریده بود. فرداش ماشین خراب شد و الان تعمیرگاهه."]),
("""A: How much room is there on your own card?
B: About two hundred and fifty dollars, I'd say.
A: The rental is a hundred and ninety. That would be fine by itself. But we also hold a deposit of three hundred until you bring the car back.
B: So I'd need four ninety. That's not going to work.
A: No. Do you have a debit card?
B: I do, and there's money in that account.
A: We do take debit, but then the deposit goes up to five hundred, and it can take up to ten days to get it back.
B: Ten days! We've got our rent coming out on the first. I'd rather not have five hundred dollars missing.
A: I understand. Okay, here's another thought. Could your wife come in, just to sign?
B: She can hardly get out of bed. I wouldn't ask her to.
A: Or she could add you to the card. Some banks let you do that by phone, but you'd still need a card with your name on it, and that takes a week.
B: And I need to be in Kamloops by four this afternoon. My daughter's graduating tonight.""",
["How much is the regular credit card deposit?|$300|$190|$490|$500|we also hold a deposit of three hundred|۱۹۰ کرایه‌ست، ۴۹۰ جمع هر دو، و ۵۰۰ ودیعه با کارت دبیته.",
 "Why doesn't the man want to use his debit card?|He needs the money for rent.|He has no money in the account.|He left the card at home.|He thinks it is unsafe.|We've got our rent coming out on the first|پول ممکنه تا ۱۰ روز برنگرده و اول ماه اجاره داره.",
 "Why must the man get to Kamloops today?|To attend a ceremony|To start a new job|To pick up his daughter|To meet with his bank|My daughter's graduating tonight|امشب جشن فارغ‌التحصیلی دخترشه."]),
("""A: Tonight! Well, congratulations. Let me think. When you say your card is nearly at the limit, could you pay some of it off right now?
B: Now? Oh. From my phone, you mean?
A: If your chequing account is at the same bank, the payment usually shows up in a few minutes. Then you'd have room for the deposit.
B: It is the same bank. But then I'm still putting money on hold, aren't I?
A: Yes, but with a credit card, we only hold three hundred, and it's released the day you return the car. So you'd have it back on Sunday.
B: Before the first. That works! Why didn't I think of that?
A: Because you've had a rough couple of days. Take your time. I'll get the paperwork ready.
B: Okay, I'm sending three hundred. Done. Now, about the insurance. Do I need to buy it?
A: That depends on your credit card. A lot of them cover it. Is yours a gold card?
B: It is.
A: Then you're almost certainly covered, but I'd call the number on the back to be sure. I don't want to sell you something you've already got.
B: I'll call right now. And after all this, please tell me the car isn't pink.
A: It's grey. Very boring. You'll love it.""",
["How do the speakers solve the problem?|The man pays down his credit card.|The man's wife comes in to sign.|The man uses his debit card.|The woman removes the deposit.|could you pay some of it off right now|۳۰۰ دلار از بدهی کارتش رو با گوشی پرداخت می‌کنه که جا باز بشه.",
 "What will the man do next?|Phone his credit card company|Buy insurance from the woman|Look at the car outside|Call his daughter|I'll call right now|زنگ می‌زنه ببینه کارتش بیمه ماشین رو پوشش میده یا نه."])]),

dict(id="s16", title="The neighbour's tree", intro="You will hear a conversation between a woman and a man at a garden centre. The woman needs some advice.", A="am_echo", B="af_nova", an="Employee", bn="Customer", secs=[
("""A: Hi. You've been looking at those hedges for a while. Can I give you a hand?
B: Please. I need something that grows quickly and blocks the view into my kitchen.
A: Who's looking into your kitchen?
B: Everyone, now. My neighbour had a huge old cedar between our houses. It came down in the storm in November. I never liked that tree, because it made the kitchen so dark. And now that it's gone, I miss it.
A: Isn't that always the way? So what's there at the moment?
B: Just an ugly wire fence, and a stump. And I can see right into his living room. We wave at each other over breakfast. It's getting awkward.
A: Ha! How long is the space?
B: About seven metres. But it's narrow. There's a path along the house, so I've only got sixty centimetres or so to plant in.
A: And how much sun does it get?
B: It used to get none. Now it's sunny in the morning, until about eleven. The rest of the day, it's in the shade of the house.
A: Okay. That already rules out half of what you've been looking at.""",
["What does the woman want?|More privacy|More sunlight|A stronger fence|A new cedar tree|blocks the view into my kitchen|می‌خواد دید آشپزخونه‌ش بسته بشه، چون درخت همسایه افتاده.",
 "How did the woman feel about the cedar tree before the storm?|She thought it blocked the light.|She thought it was beautiful.|She was afraid it would fall.|She did not notice it.|it made the kitchen so dark|دوستش نداشت، چون آشپزخونه رو تاریک می‌کرد. حالا دلش براش تنگ شده.",
 "What limits the woman's choices?|The space is not very wide.|The space gets no sun at all.|The neighbour dislikes plants.|The ground is covered with stones.|I've only got sixty centimetres|فقط ۶۰ سانت عرض داره. آفتاب هم تا ۱۱ صبح می‌گیره."]),
("""B: What about this one? It says it grows a metre a year.
A: That's a laurel. It would do the job, but it gets very wide. In three years, you wouldn't be able to use your path.
B: Oh. And I use that path every day, for the garbage bins.
A: Then you want something thin. Have you thought about bamboo?
B: My sister had bamboo. It came up through her neighbour's patio. They don't speak any more.
A: That's one type. There are others that stay where you put them. But I can see you've made up your mind.
B: I have. Sorry. Anything else?
A: How about yew? This one here. It grows straight up, it's fine with shade, and it stays green all winter. The only thing is, it's slow. Maybe twenty centimetres a year.
B: I'd be seventy before it reached the window!
A: Not if you buy tall ones. These are a metre and a half already. They're more expensive, but you'd have your privacy in about two years.
B: How much more expensive?
A: Eighty-nine each. The little ones are thirty-five.
B: And how many would I need?
A: For seven metres, about ten.""",
["What is wrong with the laurel?|It would block the path.|It would grow too slowly.|It needs a lot of sun.|It loses its leaves in winter.|In three years, you wouldn't be able to use your path|خیلی پهن میشه و راه باریک کنار خونه رو می‌گیره.",
 "Why does the woman mention her sister?|To explain why she dislikes bamboo|To ask for advice about a patio|To show that she knows gardening|To describe a beautiful garden|It came up through her neighbour's patio|بامبوی خواهرش از حیاط همسایه زد بیرون و با هم قهر کردن.",
 "What does the man say about the yew?|It takes a long time to grow.|It must be planted in full sun.|It becomes very wide.|It is the cheapest plant there.|The only thing is, it's slow|«The only thing is» یعنی تنها ایرادش: کند رشد می‌کنه."]),
("""B: So nearly nine hundred dollars. That's a lot more than I planned to spend.
A: Have you talked to your neighbour? He lost his privacy, too. Maybe he'd pay for half.
B: That hadn't even crossed my mind. He's very friendly. He'd probably say yes.
A: It's worth asking. And wait a couple of weeks before you buy. Everything in this section goes on sale on the first of April. Twenty-five percent off.
B: Are you allowed to tell me that?
A: It's on the big sign behind you.
B: Oh! So it is.
A: Now, the other thing is that stump. If it's in the way, you'll have to get it out before you plant anything.
B: It's on his side of the fence, thankfully.
A: Even so, the roots will be all over your side. I'd dig a few holes first, just to see what's down there. If you hit a big root, move the plant a little to the left or right.
B: That I can do. I'll go home, dig some holes, and then invite my neighbour over for a coffee.
A: He'll see it coming. He can see into your kitchen.""",
["What does the man advise the woman to do about the cost?|Share it with her neighbour|Buy the smallest plants|Pay a little every month|Plant only half of the space|Maybe he'd pay for half|همسایه هم حریم خصوصیش رو از دست داده، شاید نصف پول رو بده. تا اول آوریل هم صبر کنه.",
 "Why should the woman dig some holes first?|To find out where the roots are|To remove the old stump|To test how wet the ground is|To let the plants get more sun|just to see what's down there|ریشه‌های درخت قدیمی ممکنه سمت اون هم باشن."])]),
]
