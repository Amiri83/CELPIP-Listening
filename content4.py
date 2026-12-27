# Same format as content.py
SETS = [
dict(id="s24", title="Fixing a pair of boots", intro="You will hear a conversation between a woman and a man in a shoe repair shop. The woman has brought in some boots.", A="am_adam", B="af_sarah", an="Repairman", bn="Customer", secs=[
("""A: Good afternoon. What have you got for me?
B: These boots. The heel came off the left one this morning, right in the middle of a crosswalk.
A: Oh no. Did you fall?
B: No, but a very nice man carried my coffee while I hopped to the other side.
A: Ha! Well, let's see. These are good boots. Italian, aren't they?
B: They were my mother's. She bought them in 1985, and she hardly ever wore them. I wear them every single day.
A: You can tell they've had a good life. Now, the heel is easy. I can glue it and put in two new nails. But have you looked underneath? The sole's worn right through, here by the toe.
B: I thought my sock was getting wet.
A: I'm not surprised. And the right one's nearly as bad.
B: Can they be saved? I know it's silly, but I'd rather not throw them away. They're the only thing of hers that fits me.
A: That isn't silly at all. The leather on top is in beautiful shape. It's only the bottom that's tired. I've saved boots a lot worse than these.""",
["What happened to the woman this morning?|Part of her boot broke.|She fell on the street.|She spilled her coffee.|She lost one of her boots.|The heel came off the left one|پاشنه کنده شد، ولی زمین نخورد.",
 "Why are the boots important to the woman?|They belonged to her mother.|They were very expensive.|They were a gift from Italy.|They are her only winter boots.|They were my mother's|یادگار مادرشه و تنها چیزیه که اندازه‌شه.",
 "What does the man think of the boots?|They are worth repairing.|They are too old to fix.|They were badly made.|They should be worn less.|I've saved boots a lot worse than these|بدتر از اینها رو هم درست کرده، پس ارزش تعمیر دارن."]),
("""B: So what would it cost to fix everything?
A: Just the heel is eighteen dollars. New soles on both would be seventy-five. If you do the two together, I'd make it eighty-five.
B: Eighty-five. I saw some new ones at the mall for ninety.
A: You did, and they'd last you one winter. With new soles, these will go another ten years.
B: You're right. I believe you. What kind of sole would you put on?
A: You've got two choices. Leather is what they had originally. It looks better, but it's slippery, and it doesn't like water. Rubber isn't as elegant, but it'll keep your feet dry.
B: I walk to work, about half an hour each way. And we live in Vancouver.
A: Then I think you've answered your own question.
B: Rubber it is. Will people notice?
A: Not unless you put your feet up on the table. I'd use a thin black one.
B: Great. And how long will it take? They're kind of my only shoes for work.
A: At the moment, I'm looking at about ten days. My assistant's away, and half the city decided to fix their boots this week.""",
["How much will the woman pay for the complete repair?|$85|$75|$93|$90|I'd make it eighty-five|۱۸ + ۷۵ میشه ۹۳، ولی اگه با هم باشه ۸۵ حساب می‌کنه. ۹۰ قیمت چکمه نوی مغازه‌ست.",
 "Why does the woman choose rubber soles?|She often walks in the rain.|She wants to save money.|She prefers how they look.|She has to stand all day.|I walk to work, about half an hour each way|هر روز پیاده میره و ونکوور بارونیه. «answered your own question» یعنی جواب معلومه.",
 "Why will the repair take ten days?|The shop is very busy.|The soles must come from Italy.|The glue dries slowly.|The shop will be closed.|half the city decided to fix their boots this week|دستیارش نیست و سفارش زیاده."]),
("""B: Ten days is a bit long. I've only got sandals at home, and a pair of running shoes.
A: What do you do for work?
B: I'm a lawyer. I could get away with running shoes on the way there, but not in court. And I'm in court next Thursday.
A: Next Thursday. That's eight days from now. Let me think. How about if I just do the heel today? It takes fifteen minutes. You wear them until Thursday, and then you bring them back for the soles.
B: But then I'd have wet feet for a week.
A: That's true. Although I could put a patch over the hole. It isn't pretty, but it'll keep the water out.
B: Oh, that would do. Would I have to pay for that?
A: No, no. I'll just throw it in.
B: You're very kind. So I'll come back a week from Friday, once my case is finished.
A: Perfect. By then, my assistant will be back, and I could have them ready in three days.
B: Even better. Can I wait here while you do the heel?
A: Of course. Take a chair. There are some slippers under it. Everybody uses them.""",
["Why does the woman need the boots next Thursday?|She has to be in court.|She is going on a trip.|She is meeting her mother.|She is starting a new job.|I'm in court next Thursday|وکیله و پنجشنبه دیگه دادگاه داره.",
 "What will the man do today?|Repair the heel and cover the hole|Replace both of the soles|Lend the woman another pair|Send the boots to his assistant|I could put a patch over the hole|امروز پاشنه و یه وصله. کف نو هفته بعد."])]),

dict(id="s25", title="Lost on campus", intro="You will hear a conversation between a man and a woman at a university. The man is looking for a building.", A="af_nova", B="am_fenrir", an="Student", bn="Visitor", secs=[
("""A: Excuse me, are you lost? You've walked past me three times.
B: Is it that obvious? I'm looking for the Henderson Building. I've got a map, but I think it's older than I am.
A: Let me see. Oh, wow. Half of these buildings aren't there any more. Where did you get this?
B: From my brother. He studied here twenty years ago.
A: That explains it. Henderson was torn down last summer. Everything that used to be there got moved to other places. What do you need there?
B: The testing centre. I'm writing an exam to become an electrician. It starts at one thirty.
A: Okay. It's ten to one now, so you've got a little time.
B: They told me to be there half an hour early, though, to show my ID. So really, I've only got ten minutes. I came early to be safe, and I've already wasted forty-five minutes walking in circles.
A: Don't panic. I had a friend who wrote a test there in the fall. I think it's in the Science Centre now, but let me check on my phone, so I don't send you to the wrong place.""",
["Why can't the man find the building?|It no longer exists.|It has a new name.|It is on another campus.|It is closed for the summer.|Henderson was torn down last summer|«torn down» یعنی خراب شده. نقشه مال بیست سال پیشه.",
 "Why has the man come to the university?|To take an exam|To visit his brother|To apply for a course|To repair some wiring|I'm writing an exam to become an electrician|در انگلیسی کانادایی «writing an exam» یعنی امتحان دادن.",
 "What time does the man have to be at the testing centre?|1:00|1:30|12:50|12:45|half an hour early|امتحان ۱:۳۰ شروع میشه و باید نیم ساعت زودتر برسه: ۱:۰۰."]),
("""A: Good thing I looked. It isn't in the Science Centre. It's in the basement of the old library.
B: And where's that?
A: It's right across campus, I'm afraid. It's a fifteen-minute walk.
B: Fifteen? I'll never make it by one.
A: There's a free shuttle bus. It stops in front of the bookstore, over there, but it only comes every twenty minutes. The next one's at five after.
B: That's no better. Could I take a taxi?
A: Cars aren't allowed in the middle of campus. It'd have to go all the way around, and you'd be sitting in traffic.
B: So I'd better run.
A: Well, there is a short cut. If you go through the engineering building, you save a lot of time. You go in the front, straight down the hall, and out the back door. Then you're almost there.
B: Is that allowed? I'm not a student.
A: Nobody will care. I do it every day to get out of the rain. It'll take you eight minutes, if you walk fast.
B: Eight minutes. Okay, I can do that. I'm pretty fast when I'm scared.""",
["Where is the testing centre now?|In the old library|In the Science Centre|In the engineering building|Next to the bookstore|in the basement of the old library|اول فکر می‌کرد Science Centre باشه، ولی چک کرد و دید زیرزمین کتابخونه قدیمیه.",
 "Why doesn't the man take the shuttle bus?|It would not get him there in time.|It is only for students.|It does not go to the library.|It costs too much.|The next one's at five after|اتوبوس بعدی ۱:۰۵ میاد و دیر میشه.",
 "Why does the woman suggest the engineering building?|It makes the walk shorter.|It has a taxi stop outside.|It is where she has a class.|It has a better map inside.|you save a lot of time|میان‌بره: از جلو میری تو و از در پشتی میای بیرون، ۸ دقیقه."]),
("""A: When you come out the back door, you'll see a big fountain. The library is the brick building just behind it.
B: Fountain, then brick building. Got it.
A: But don't use the main entrance. There are stairs on the left side that go down to the basement. There's a yellow sign, but it's really small.
B: Of course it is. Stairs on the left.
A: Actually, you know what? I'll walk with you. I was only going to get some lunch, and there's a sandwich place near there.
B: Are you sure? That would be a huge relief. I can't afford to miss this. The next one isn't until June.
A: I'm sure. Come on. Have you got everything? They're strict about what you bring in.
B: I've got my ID, two pencils, and a calculator.
A: Is it a simple calculator? They wouldn't let my friend use the one on his phone.
B: It's a real one. It was my brother's, too.
A: Let's hope it's newer than his map.
B: Ha! It works, I checked. You know, I was so nervous this morning, but this is actually helping. I've stopped thinking about the exam.""",
["What does the woman decide to do?|Go to the library with the man|Lend the man her calculator|Buy the man some lunch|Draw the man a new map|I'll walk with you|می‌خواست ناهار بگیره، ولی باهاش میره چون همون نزدیکیه.",
 "How does the man feel at the end?|More relaxed|More confused|Angry with his brother|Sorry that he came|I've stopped thinking about the exam|صبح عصبی بود، ولی الان آروم‌تره."])]),

dict(id="s26", title="A problem with a train pass", intro="You will hear a conversation between a woman and a man at a train station. The woman's pass is not working.", A="am_liam", B="af_aoede", an="Attendant", bn="Commuter", secs=[
("""A: Hi there. Is the gate giving you trouble?
B: Yes. I've got a monthly pass, but every time I tap it, I get a red light. There are people behind me making noises.
A: Come over here to the side. Let me try it on my reader. When did you buy the pass?
B: On the first, like always. It was working fine last night when I came home.
A: And did anything happen to the card since then? Did it get wet, or bent?
B: It went through the washing machine. It was in my jeans.
A: Ah. That can do it, but not usually. They're tougher than they look. Hmm. My reader can see the card, so it isn't dead. It says that you never tapped out yesterday.
B: Tapped out? You mean at the other end?
A: Yes. When you left the station, you didn't touch the gate, so the system thinks you're still on the train.
B: Well, the gates were all open last night. There was some sort of fire alarm at Lakeview, and they just told everybody to walk out.
A: Oh, that was you! You're the ninth person today.""",
["What is the woman's problem?|She cannot get through the gate.|She has lost her monthly pass.|She got off at the wrong station.|She paid for the wrong month.|every time I tap it, I get a red light|کارتش چراغ قرمز میده و گیت باز نمیشه.",
 "What caused the problem?|The card was not used when she left.|The card was washed with her clothes.|The card was bought too late.|The card was bent in her pocket.|you didn't touch the gate|شستن کارت دلیلش نبود. دیشب موقع خروج کارت نزده، چون به خاطر آژیر گیت‌ها باز بودن.",
 "What does the man mean by \"You're the ninth person today\"?|Others have had the same trouble.|The woman must wait in line.|The station is very quiet today.|The woman has won a prize.|You're the ninth person today|یعنی هشت نفر دیگه هم امروز با همین مشکل اومدن."]),
("""B: So can you fix it?
A: I can reset it, but only from the office computer, and my colleague is using it right now. It'll be about ten minutes.
B: My train's in four. And I've got to open the shop at nine. There'll be a line of people outside.
A: What kind of shop?
B: A flower shop. And tomorrow's Mother's Day.
A: Oh boy. All right, let's not make you late. I could let you through with a paper pass. It's good for today only, both ways.
B: Then what about tomorrow? I'm working all weekend.
A: You'd need to have your card reset before then. You can do it here on your way home, or at any station with an office.
B: Is there an office at Lakeview?
A: There is, but it closes at four on Saturdays. What time do you finish?
B: Not before six.
A: Then come here. Someone's always here until eleven.
B: But this isn't my stop in the evening. Well, I suppose I could get off, come up, and get on the next one.
A: They're every eight minutes, so you wouldn't lose much time.""",
["Why doesn't the woman wait for the card to be fixed?|She has to get to work.|She does not trust the computer.|She would rather buy a new card.|She is going home for the day.|I've got to open the shop at nine|قطارش ۴ دقیقه دیگه‌ست و باید ساعت نه گل‌فروشی رو باز کنه.",
 "What does the man give the woman?|A paper pass for one day|A new monthly pass|A free ticket for the weekend|A letter for her boss|It's good for today only, both ways|بلیت کاغذی فقط برای امروز، رفت و برگشت.",
 "Why can't the woman use the office at Lakeview?|It will be closed when she finishes work.|It does not fix monthly passes.|It is far from where she lives.|It has a fire alarm problem.|it closes at four on Saturdays|چهار می‌بنده و کارش زودتر از شش تموم نمیشه."]),
("""A: Actually, wait. Give me the number on the back of your card. If I write it down, I can reset it from here later, without you.
B: You can? Then I don't have to come back?
A: You don't. Just tap it at the gate tonight, when you get off at Lakeview. If you get a green light, you're all set.
B: And if it's red?
A: Then call the number on this paper, and ask for Marcus. That's me. I'm on until seven thirty.
B: Marcus, you've saved my day. Honestly, I was ready to cry back there.
A: I could see that. Now, you've got about a minute and a half. Take the elevator, not the stairs. It opens right beside the front car.
B: Thank you! What time did you say you finish?
A: Seven thirty. Why?
B: I'll be coming back through here just after six. Does your mother like tulips?
A: She does, but you really don't have to do that.
B: I'll have dozens left over, and I'd only have to throw them out. I'll leave them with whoever's at the gate.
A: Well, then, I won't say no. Go, go! That's your train.""",
["What should the woman do this evening?|Try her card at Lakeview|Bring her card to the man|Call the number right away|Buy another paper pass|Just tap it at the gate tonight|کارت رو از راه دور ریست می‌کنه. اون فقط شب تو Lakeview امتحانش کنه.",
 "What does the woman offer to do?|Leave some flowers for the man|Pay the man for his help|Visit the man's mother|Give the man a job in her shop|Does your mother like tulips?|برای تشکر، گل‌های اضافه رو برای مادر Marcus می‌ذاره."])]),

dict(id="s27", title="Planning a hike", intro="You will hear a conversation between a man and a woman at a park visitor centre. The man is asking about trails.", A="af_kore", B="am_eric", an="Park guide", bn="Hiker", secs=[
("""A: Morning! Welcome to the visitor centre. Are you heading up today?
B: That's the plan. We want to do the Eagle Lake trail. I just came in for a map.
A: I'm sorry to tell you, but the Eagle Lake trail is closed. We had a bear up there yesterday, with two young ones.
B: Oh, no. For how long?
A: At least until Friday. We want to give her some space.
B: That's really disappointing. My cousins are here from Portugal, and I've been showing them pictures of that lake for weeks.
A: I know. It's everyone's favourite. How many of you are there?
B: Five. Me, my two cousins, my wife, and my father. He's sixty-eight, but he walks faster than I do.
A: And do your cousins hike?
B: They say they do. But one of them showed up this morning in white sneakers, so I have my doubts.
A: Ha! And how long do you have?
B: Well, it's nine thirty now, and we've got a dinner reservation in the city at seven. It's a two-hour drive, so I'd like to be back at the car by four, to be safe.""",
["Why is the Eagle Lake trail closed?|A wild animal is in the area.|There is too much snow.|A bridge has been damaged.|It is only open on Fridays.|We had a bear up there yesterday|خرس مادر با دو توله دیده شده.",
 "What does the man think about his cousin?|He may not be an experienced hiker.|He walks faster than everyone.|He would rather stay in the city.|He has visited the park before.|so I have my doubts|با کتونی سفید اومده، پس شک داره واقعاً اهل کوهنوردی باشه.",
 "When does the man want to finish the hike?|By 4:00|By 7:00|By 2:00|By 9:30|I'd like to be back at the car by four|هفت وقت شامه و دو ساعت رانندگی دارن، پس تا چهار."]),
("""A: Okay. There are two others I'd suggest. The first is Bishop's Peak. It's eleven kilometres there and back, and it takes about five hours. The view from the top is even better than the lake, if you ask me.
B: Better than the lake?
A: You can see the ocean on a clear day. But it's steep, especially the last kilometre. You're using your hands in places.
B: In white sneakers.
A: Exactly. The other one is Miller Falls. It's seven kilometres, mostly flat, and it goes along the river. You could do it in two and a half hours.
B: That sounds a bit easy. Is it pretty?
A: It's lovely. And because of all the rain last week, the falls are huge at the moment. You can walk right behind the water.
B: Behind it? Oh, my cousins would love that.
A: You'd get wet, though. Did you bring rain jackets?
B: We've got them in the car. What about lunch? Is there somewhere to stop?
A: There are picnic tables about halfway, beside the river. At the peak, there's nothing but rocks and wind.""",
["What does the woman say about Bishop's Peak?|The final part is difficult.|The view is not very good.|It is shorter than Miller Falls.|It is closed when it rains.|it's steep, especially the last kilometre|کیلومتر آخر شیب تنده و باید از دست هم کمک گرفت.",
 "Why are the falls especially good now?|There has been a lot of rain.|There are fewer visitors.|A new trail has been opened.|The water is warm in summer.|because of all the rain last week|به خاطر بارون هفته پیش آبشار پرآبه.",
 "What can people do halfway along the Miller Falls trail?|Eat at a table|Buy some lunch|Borrow a jacket|Swim in the river|There are picnic tables about halfway|میز پیک‌نیک هست، ولی غذا نمی‌فروشن."]),
("""B: I think it has to be the falls. My father will complain that it's too short, but he'll get over it.
A: Well, if he wants more, there's a loop at the end that adds three kilometres. It goes up to a viewpoint. He could do that while the rest of you have lunch.
B: On his own? With a bear around?
A: That's on the other side of the valley. But you're right, nobody should walk alone. Send your wife along.
B: She'd like that. She can never sit still. Is there anything we should know about bears, just in case?
A: Make noise. Talk, sing, whatever you like. They don't want to meet you any more than you want to meet them. And don't leave any food behind.
B: Singing won't be a problem with this group. And where do we park?
A: The lot for the falls is quite small, and it's usually full by ten. So I'd leave right away. If there's no space, come back and park here, and take the path behind this building. It adds about ten minutes.
B: Then I'd better get them back in the car. Can I still have a map?
A: Of course. It's two dollars, or free, if you bring it back.""",
["What does the woman suggest for the man's father?|A longer route with someone else|A rest beside the river|A different trail on his own|A tour with a park guide|Send your wife along|حلقه سه کیلومتری اضافه، ولی همراه همسر مرد، نه تنها.",
 "Why should the man leave right away?|The parking lot fills up early.|The trail closes at ten.|The weather is changing.|The bear is moving closer.|it's usually full by ten|پارکینگ کوچیکه و تا ده پر میشه. الان نه و نیم گذشته."])]),

dict(id="s28", title="A noisy neighbour", intro="You will hear a conversation between a woman and a man in the office of an apartment building. The woman lives in the building.", A="am_puck", B="af_heart", an="Manager", bn="Tenant", secs=[
("""A: Come in, come in. You're from the fourth floor, aren't you?
B: Yes, four oh nine. I'm Dana Reyes. I'm sorry to bother you, but I haven't slept properly in two weeks.
A: Oh dear. What's going on?
B: There's a noise above me. It starts at about four in the morning. It's like somebody is rolling a bowling ball across the floor.
A: Every night?
B: Every night, except Sundays. It goes on for about twenty minutes, and then it stops. By then, I'm wide awake.
A: And you're sure it's from above? Sound travels in funny ways in this building.
B: Pretty sure. I stood on a chair and put my ear to the ceiling. My husband took a picture.
A: Ha! And have you talked to the person upstairs?
B: I went up twice, but nobody came to the door. I left a note, too. A polite one! That was last Wednesday, and I haven't heard a thing. Except for the bowling.
A: Well, five oh nine is a young man called Theo. He only moved in at the start of the month. He seemed very pleasant to me.""",
["What is the woman complaining about?|A sound that wakes her up|A neighbour who has loud parties|A broken light in her ceiling|A rude note on her door|I haven't slept properly in two weeks|ساعت چهار صبح از طبقه بالا صدا میاد. توپ بولینگ فقط تشبیهه.",
 "What has the woman already tried?|Leaving a message for her neighbour|Phoning her neighbour|Calling the police|Sleeping in another room|I left a note, too|یادداشت گذاشته و دو بار رفته در زده.",
 "When does the noise NOT happen?|On Sundays|On Wednesdays|On weekdays|On Saturdays|Every night, except Sundays|هر شب به جز یکشنبه."]),
("""A: You know, I think I may have an idea. Theo's a baker. He told me he starts work at five.
B: So he's getting up at four. But what is he rolling?
A: That I can't tell you. But I can ask him.
B: I don't want to get him in trouble. I mean, he has to get up. I just don't understand why it has to be so loud.
A: There's a rule about noise between eleven at night and seven in the morning. I could send him an official letter.
B: Oh, no, please don't. That seems a bit harsh. He may not even realize that I can hear it.
A: That's what I think, too. These floors are made of wood, and there's nothing between them. You'd hear a pencil drop. The people before him had thick carpets.
B: So that's why I never heard them!
A: Probably. And in his lease, it says he has to cover most of the floor with rugs. He's supposed to do that in the first thirty days.
B: So he's still got some time.
A: He does, but I can remind him in a friendly way.""",
["Why does Theo get up so early?|He works in a bakery.|He exercises before work.|He cannot sleep at night.|He studies in the morning.|Theo's a baker|نانواست و کارش از پنج شروع میشه.",
 "Why does the woman refuse the official letter?|She thinks it is too severe.|She thinks he will not read it.|She wants to write it herself.|She is afraid of her neighbour.|That seems a bit harsh|«harsh» یعنی سخت‌گیرانه. شاید اصلاً ندونه صداش میاد.",
 "Why was it quieter before Theo moved in?|The floor was covered.|The apartment was empty.|The walls were thicker.|The tenants worked at night.|The people before him had thick carpets|مستأجرهای قبلی فرش ضخیم داشتن."]),
("""A: Speak of the devil. That's him, getting his mail. Theo! Have you got a minute? Hang on, he's got his headphones on. That may explain why he didn't answer the door.
B: Should I go?
A: No, stay. He won't bite. I'll go and get him. Okay, I just asked him. You won't believe it. It's his bicycle.
B: His bicycle? Inside?
A: He keeps it in the bedroom, and he rolls it down the hall to the front door. The noise is a loose wheel. He's extremely sorry. He found your note this morning, under a pile of flyers.
B: Oh, the poor guy. I feel bad now.
A: Don't. He had no idea. He's offered to carry it from now on. But I've got a better solution. There's a bike room in the basement, and one hook is free.
B: So he'd leave it down there?
A: Starting tonight. And he's buying a rug on the weekend. He also asked me if you like cinnamon buns.
B: Do I like cinnamon buns? He can make all the noise he wants!
A: Ha! I won't tell him that. But let me know if you hear anything tomorrow morning, will you?""",
["What was causing the noise?|A bicycle with a loose wheel|A bowling ball on the floor|A machine for making bread|A bed that was being moved|The noise is a loose wheel|دوچرخه‌ش رو از اتاق خواب تا در خونه می‌برده و چرخش لق بوده.",
 "What will Theo do from tonight?|Keep his bicycle in the basement|Carry his bicycle down the hall|Leave for work at a later time|Wear headphones in his apartment|There's a bike room in the basement|خودش پیشنهاد داد بلندش کنه، ولی راه‌حل نهایی اتاق دوچرخه زیرزمینه."])]),

dict(id="s29", title="Buying a used piano", intro="You will hear a conversation between a man and a woman in a music store. The man is looking for a piano.", A="af_bella", B="am_onyx", an="Store owner", bn="Customer", secs=[
("""A: Hello. Please, go ahead and play. That's what they're here for.
B: Oh, I can't play a note. It's for my daughter. She's nine. She started lessons in September, and her teacher says she needs something at home to practise on.
A: That's a nice age to start. What's she been using?
B: A keyboard. It was my nephew's. But it only has sixty-one keys, and now some of her songs need more than that.
A: Yes, that happens quickly. A full piano has eighty-eight. So, are you thinking of a real piano, or a digital one?
B: That's what I'm hoping you'll tell me. My wife wants a real one. She grew up with one. I'm a bit worried about the neighbours. We're in a townhouse, and the walls are thin.
A: What's your budget?
B: Around a thousand. Maybe twelve hundred, if it's something special. We've got two other kids, and they both want to play hockey, so I have to be careful.
A: Hockey! You'll be back here begging me for a second piano. It's cheaper.
B: Ha! I believe it.""",
["Why does the daughter need a new instrument?|Hers does not have enough keys.|Hers is no longer working.|Hers belongs to her teacher.|Hers is too loud for the house.|it only has sixty-one keys|بعضی آهنگ‌ها بیشتر از ۶۱ کلید لازم دارن.",
 "What is the man concerned about?|Disturbing the people next door|Finding a good piano teacher|Upsetting his nephew|Having no room for a piano|I'm a bit worried about the neighbours|دیوارها نازکه و نگران همسایه‌هاست.",
 "What does the woman suggest about hockey?|It costs a lot of money.|It is dangerous for children.|It is easier than the piano.|It takes too much time.|It's cheaper|میگه پیانوی دوم ارزون‌تر از هاکی درمیاد، یعنی هاکی گرونه."]),
("""A: Let me show you two. This is an upright piano from 1978. It's got a warm sound, and it's in good condition. It's nine hundred and fifty.
B: That's in my range. It's beautiful, too.
A: It is. But let me be honest. That's not the whole cost. You need professional movers, and that's about three hundred. And it has to be tuned twice a year, at a hundred and forty each time.
B: Oh. I hadn't thought of that.
A: Most people don't. Now, this one's digital. It has all eighty-eight keys, and they're heavy, like on a real piano. It's eleven hundred, new. You never have to tune it, and two people can carry it.
B: And the sound?
A: It's very good. It's not quite the same, but a nine-year-old won't notice. And here's the best part. She can plug in headphones.
B: So nobody else hears it?
A: Not a thing. She could play at midnight.
B: Please don't tell her that. But won't her teacher say that she needs a real one?
A: Not for the first few years. Ask her, by all means. But most teachers around here send people to me for exactly this model.""",
["What does the woman warn the man about the older piano?|It has extra costs.|It has a poor sound.|It has missing keys.|It is not really for sale.|That's not the whole cost|۳۰۰ دلار حمل و سالی دو بار کوک، هر بار ۱۴۰.",
 "What does the woman think is the digital piano's biggest advantage?|It can be played silently.|It is cheaper to buy.|It looks more beautiful.|It has more keys than others.|here's the best part|«the best part» یعنی بهترین ویژگی: هدفون. قیمت اولیه‌ش از قدیمی بیشتره.",
 "What does the woman say about piano teachers?|Many of them recommend the digital model.|Many of them dislike digital pianos.|Many of them work in her store.|Many of them give lessons at midnight.|most teachers around here send people to me for exactly this model|بیشتر معلم‌ها همین مدل رو پیشنهاد میدن."]),
("""B: I'm nearly convinced. The problem's going to be my wife. She has her heart set on a real piano.
A: Then don't decide today. Bring her in, and let her play both. I'd rather you were all happy with it.
B: She works until six most days. Are you open late?
A: Only on Thursdays, until eight. But I'm here on Sundays as well, from noon to four.
B: We'll come on Thursday, then. And my daughter, too?
A: Definitely. Tell her to bring her music. You learn a lot by watching their faces.
B: What if someone buys it before Thursday?
A: The digital one isn't a problem. I've got three in the back. But the old one's the only one I have. I could hold it for you, if you leave me a small deposit.
B: How small?
A: Fifty dollars. You'd get it back if you choose the other one.
B: That sounds fair. That way, I can tell my wife it's a real competition.
A: Exactly. And if you do take the digital one, I'll include the bench and the headphones for free.
B: You'd better say that in front of her.
A: I'll say it twice.""",
["What will the man do on Thursday?|Return with his family|Pay for the old piano|Meet his daughter's teacher|Pick up a pair of headphones|We'll come on Thursday, then|پنجشنبه‌ها تا هشت بازه و با همسر و دخترش میاد.",
 "Why does the man leave a deposit?|There is only one older piano.|The digital pianos are selling fast.|He has decided to buy the piano.|He wants a free bench.|the old one's the only one I have|از دیجیتال سه تا تو انبار داره، ولی قدیمی فقط یکیه."])]),

dict(id="s30", title="The wedding photos", intro="You will hear a conversation between a woman and a man in a photo shop. The woman needs help with an old photograph.", A="am_michael", B="af_nicole", an="Technician", bn="Customer", secs=[
("""A: Hi. What can I do for you?
B: I've got an old photograph, and I'm hoping that you can perform a miracle. It's my grandparents' wedding, in 1951. It's the only one there is.
A: Oh, may I? What a lovely couple. And what happened to this corner?
B: Our basement flooded. The box was on the bottom shelf. Most of the pictures were fine, but this one got stuck to the one on top of it, and when I pulled them apart, well, you can see.
A: So a piece of the image has come off. And there's this brown line across the middle.
B: That was there before. Somebody folded it, years ago.
A: Is this your grandfather's shoulder, here, where it's missing?
B: Yes, and part of the church door. Thank goodness it wasn't their faces.
A: That's a big help, actually. Shoulders and doors, I can rebuild. Faces are much harder, because you'd always be guessing. When do you need it?
B: That's the other thing. It's my grandmother's ninety-fifth birthday on the twentieth, and I want to surprise her. That's only twelve days from now.""",
["How was the photograph damaged most recently?|It was pulled away from another picture.|It was folded by a relative.|It was left in the sun.|It was dropped in a church.|when I pulled them apart|زیرزمین آب گرفته و به عکس دیگه چسبیده. تا خوردگی مال سال‌ها قبله.",
 "Why is the man able to help?|The faces are not damaged.|The photograph is quite new.|There is another copy of it.|The damage is very small.|Shoulders and doors, I can rebuild|شونه و در رو میشه بازسازی کرد. چهره‌ها سالمن.",
 "Why does the woman want the photograph repaired?|To give it to her grandmother|To use it at her own wedding|To put it in a museum|To replace one that was lost|I want to surprise her|برای تولد ۹۵ سالگی مادربزرگش."]),
("""A: Twelve days is fine. The way it works is this. I scan it, I repair it on the computer, and then I print a new one. Your original doesn't get touched.
B: Oh, good. I was worried you'd have to paint on it.
A: No, no. The price depends on how long it takes. For this, I'd say three hours, at fifty dollars an hour. The print is extra, but it's not much.
B: So around a hundred and fifty. That's about what I expected.
A: Some places will do it for thirty, with a computer program. It's fast, but it makes everybody look like plastic. I've had people bring me those to fix.
B: No, I want it done properly. And could you put some colour in it? My cousin thinks we should.
A: I can. It would be another sixty. But do you know what colours things were? The dress, the flowers?
B: I know the flowers were yellow. My grandmother talks about them. The rest, I'd be guessing.
A: Then I'd leave it in black and white, personally. If the colours are wrong, she's the one person who'd notice.
B: That's a very good point. Forget the colour.""",
["What was the woman worried about?|The original might be changed.|The price might be too high.|The work might take too long.|The scan might be unclear.|I was worried you'd have to paint on it|می‌ترسید روی خود عکس اصلی کار کنن.",
 "What does the man think of the cheaper services?|The results look unnatural.|They take too long.|They damage the original.|They are good for old pictures.|it makes everybody look like plastic|صورت‌ها مثل پلاستیک میشن، یعنی غیرطبیعی.",
 "Why do they decide not to add colour?|It might not be accurate.|It would take too many days.|The cousin is against it.|The grandmother prefers yellow.|If the colours are wrong, she's the one person who'd notice|فقط رنگ گل‌ها رو می‌دونن و مادربزرگ متوجه اشتباه میشه."]),
("""A: So, how big would you like the print?
B: The original's tiny. She doesn't see very well any more, so I was thinking of something really big. Like a poster.
A: I'd be careful. The bigger you go, the more you see every little scratch. For this one, I'd stop at eight by ten inches. It would still be four times bigger than what you have.
B: Okay, I trust you. Eight by ten.
A: And do you have a frame?
B: Not yet. Do you sell them?
A: We do, but if you'd like to save some money, the shop next door has nicer ones for half the price. Just don't tell my boss.
B: Your secret's safe with me. When will it be ready?
A: I'll email you a copy to look at by Friday. If you're happy with it, I'll print it on Monday.
B: And if I see something that's not right?
A: Then you tell me, and I'll change it. There's no charge for that.
B: Wonderful. Could you print two, actually? I have a feeling my mother's going to want one as soon as she sees it.
A: Everybody's mother does. The second one's only twelve dollars.""",
["Why does the man advise against a very large print?|The flaws would be easier to see.|It would not fit in a frame.|It would cost much more.|The grandmother has a small home.|the more you see every little scratch|هر چی بزرگ‌تر، خط و خش‌ها بیشتر دیده میشه.",
 "What will happen by Friday?|The woman will see the repaired image.|The woman will receive two prints.|The man will finish the frame.|The woman will show it to her mother.|I'll email you a copy to look at by Friday|جمعه نسخه‌ای برای تأیید ایمیل میشه، دوشنبه چاپ."])]),
]
