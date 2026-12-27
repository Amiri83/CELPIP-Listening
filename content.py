# Each question: text | correct | wrong | wrong | wrong | evidence (exact substring of the dialogue) | Persian explanation
SETS = [
dict(id="s1", title="The missing suitcase", intro="You will hear a conversation between a man and a woman at an airport. The man has just arrived on a flight.", A="af_heart", B="am_michael", an="Agent", bn="Traveller", secs=[
("""A: Hi there. You look a little lost. Can I help you with something?
B: I hope so. I've been standing at carousel four for about forty minutes, and my suitcase never came out. Everyone else from my flight is gone.
A: Oh, I'm sorry. Which flight were you on?
B: The one from Halifax. Well, I started in Halifax, but I changed planes in Toronto.
A: Okay. And how long was your stop in Toronto?
B: It was supposed to be two hours, but the first flight left late, so I only had about thirty-five minutes. I actually had to run to the gate.
A: That's probably it, then. You made the connection, but your bag didn't. It happens a lot when the stop is that short. Do you still have your baggage tag?
B: I think it's stuck to the back of my boarding pass. Yes, here it is.
A: Great. Let me scan this. While I do that, can you describe the bag for me?
B: Sure. It's a medium-sized suitcase, dark green, with a yellow ribbon on the handle. My wife tied that on so nobody would take it by mistake.
A: Smart. You'd be surprised how many black suitcases we get in here.""",
["Why does the man need help?|His luggage did not arrive.|He missed his connecting flight.|He went to the wrong carousel.|Someone took his bag by mistake.|my suitcase never came out|چمدونش اصلاً روی نوار نیومد. به پرواز دومش رسید، فقط مجبور شد بدوه.",
 "What most likely caused the problem?|The time between flights was too short.|The tag fell off in Halifax.|The bag was too heavy for the plane.|The second flight left early.|It happens a lot when the stop is that short|پرواز اول دیر راه افتاد و فقط ۳۵ دقیقه وقت موند، پس چمدون به پرواز دوم نرسید.",
 "What does the man's suitcase look like?|It is green with a yellow ribbon.|It is black with a green ribbon.|It is yellow with a dark handle.|It is green with a black handle.|dark green, with a yellow ribbon on the handle|رنگ چمدون سبز تیره‌ست و روبانش زرد. مشکی رو کارمند درباره چمدون‌های بقیه گفت."]),
("""A: Okay, good news. Your suitcase is still in Toronto, and it's booked on the next flight.
B: Oh, thank goodness. When does that get in?
A: There's one landing tonight at nine fifty, but that flight is full, so they're not taking extra bags. Yours is on the one after that. It arrives tomorrow morning at seven fifteen.
B: Tomorrow? That's a problem. I have a job interview at ten thirty tomorrow, and my suit is in that bag. All I have is what I'm wearing.
A: Hmm. Jeans and a hockey sweater. I see what you mean.
B: Could I come back here in the morning and pick it up myself?
A: You could. The baggage office opens at six. But where are you staying?
B: At my cousin's place in Richmond. It's only about fifteen minutes from here.
A: Then I'd suggest delivery. It's free, and for Richmond the driver usually gets there within two hours of the plane landing.
B: Usually. But if the driver is late, I'm in trouble. I don't think I want to take that chance.
A: Fair enough. In your position, I'd probably feel the same way.""",
["When will the man's suitcase arrive?|At 7:15 in the morning|At 9:50 at night|At 10:30 in the morning|At 6:00 in the morning|It arrives tomorrow morning at seven fifteen|۹:۵۰ شب پروازیه که پر بود، ۱۰:۳۰ وقت مصاحبه‌ست و ۶ ساعت باز شدن دفتر.",
 "Why is the man worried?|He needs his suit for an interview.|He has to start a new job tonight.|He cannot reach his cousin.|He cannot afford the delivery fee.|my suit is in that bag|کت‌شلوارش تو چمدونه و فردا مصاحبه داره. هزینه ارسال هم مجانیه.",
 "How does the man feel about having the bag delivered?|He thinks it is too risky.|He thinks it costs too much.|He thinks it is very convenient.|He thinks his cousin will object.|I don't think I want to take that chance|«take that chance» یعنی ریسک کردن. می‌ترسه راننده دیر برسه."]),
("""A: So, you'd like to pick it up yourself. I'll put a note on the file so nobody sends it out with the driver.
B: Thank you. And just in case something goes wrong with that flight, is there any way to get some help with clothes?
A: There is, actually. When a bag is delayed overnight, the airline will pay you back for basic things you need. It's up to a hundred and fifty dollars, as long as you keep the receipts.
B: Really? Would that cover a shirt and tie?
A: It should. There's a mall two train stops from here that's open until nine tonight. A jacket might be more than the limit, though.
B: That's all right. My cousin is about my size. He could probably lend me a jacket.
A: There you go. Then even if the plane is late, you'll have something to wear.
B: That makes me feel a lot better. So I'll stop at the mall now, and come back here in the morning.
A: Perfect. Bring this form and a piece of photo ID. And please call the number at the top before you leave the house, just to check that the flight is on time.
B: I will. Thanks. You've been really helpful.
A: Good luck with the interview!""",
["What will the man probably do next?|Go shopping for some clothes|Wait for the next flight|Return to the baggage office|Try on his cousin's jacket|So I'll stop at the mall now|«now» کلید سؤاله: اول میره مرکز خرید، صبح برمی‌گرده فرودگاه.",
 "What does the woman tell the man to do in the morning?|Phone before he comes|Send in his receipts|Meet the delivery driver|Take the train to the mall|please call the number at the top before you leave the house|باید قبل از راه افتادن زنگ بزنه که مطمئن بشه پرواز سر وقته."])]),

dict(id="s2", title="A noisy dishwasher", intro="You will hear a conversation between a woman and a man in an appliance store. The woman is a customer.", A="am_eric", B="af_bella", an="Clerk", bn="Customer", secs=[
("""A: Good afternoon. Are you finding everything okay?
B: Not really. I bought a dishwasher here in March, and it's started making an awful noise.
A: What kind of noise?
B: Like there's a spoon stuck inside. A sort of grinding. It only happens near the end, when the water is draining out.
A: And does it still clean the dishes?
B: They come out clean, yes. But there's always a bit of water left at the bottom, maybe a centimetre deep. My son thinks it's just loud because it's a cheap model, but it was quiet for the first six months.
A: No, I don't think that's it. If it was quiet before, something has changed. Have you looked at the filter?
B: I cleaned it last week. I even watched a video to make sure I was doing it right. It made no difference at all.
A: Then I suspect it's the drain pump. Small things get in there. A piece of glass, or an olive pit.
B: Oh. We did break a wine glass a couple of weeks ago. I thought I'd picked up all the pieces.
A: Well, that could certainly do it.""",
["When does the dishwasher make a noise?|While the water is going out|As soon as it is turned on|When a spoon is left inside|While it is drying the dishes|when the water is draining out|«draining» یعنی خالی شدن آب. قاشق فقط برای توصیف صداست، واقعی نیست.",
 "What does the man think of the son's idea?|He believes it is wrong.|He believes it is probably right.|He thinks it is worth testing.|He thinks it is quite funny.|No, I don't think that's it|پسرش میگه چون ارزونه صدا داره. فروشنده مخالفه، چون شش ماه اول بی‌صدا بوده.",
 "What has the woman already done about the problem?|She has cleaned the filter.|She has removed some glass.|She has replaced the pump.|She has called a repair person.|I cleaned it last week|فیلتر رو تمیز کرده. تکه‌های لیوان رو قبلاً جمع کرده بود، نه برای حل این مشکل."]),
("""B: So what are my options? It should still be under warranty, right?
A: Let me check. You bought it on March the twelfth, so yes. The warranty is one year for parts and labour. You've got almost three months left.
B: Good. So you'll fix it for free?
A: That depends. If the pump failed by itself, it's free. But if the technician finds broken glass in it, that's considered accidental damage, and you'd have to pay.
B: How much are we talking about?
A: The visit is ninety-five dollars, and a new pump is about seventy.
B: Ouch. That's nearly half of what I paid for the whole machine.
A: I know. Now, some customers just buy a new one at that point, but honestly, I wouldn't. It's a good machine.
B: Could I take a look at it myself first? I'm fairly handy.
A: Sure. On your model, the pump cover is under the filter. It's held on by one screw. You take it off, and you can see right in. Just turn off the power first.
B: And that won't cancel the warranty?
A: Not if you're only looking under the cover. If you take the pump itself out, then it would.""",
["In what situation would the woman have to pay?|If glass caused the damage|If the pump stopped by itself|If the warranty has ended|If the machine must be replaced|if the technician finds broken glass in it|گارانتی هنوز سه ماه مونده. فقط اگه شیشه توش باشه پولی میشه.",
 "How much would a new pump cost, without the visit?|About $70|About $95|About $165|About $112|a new pump is about seventy|۹۵ دلار پول ویزیته و ۷۰ دلار پمپ. ۱۶۵ جمع هردوه. سؤال فقط پمپ رو خواسته.",
 "What must the woman avoid doing?|Taking the pump out|Removing the filter|Loosening the screw|Turning the power off|If you take the pump itself out, then it would|دیدن زیر درپوش اشکال نداره، ولی اگه خود پمپ رو دربیاره گارانتی باطل میشه."]),
("""B: All right. I'll have a look tonight. If I see a piece of glass, can I just pull it out?
A: Yes, but don't use your fingers. Use a pair of long tweezers or pliers. And wear gloves.
B: Got it. And if I don't find anything?
A: Then it's likely the pump, and that would be covered. In that case, I'd get a technician to come. The thing is, we're pretty busy before the holidays. The first opening I have is Thursday the eighteenth.
B: That's more than a week away. Can I still use it until then?
A: I'd wash by hand if I were you. You could make it worse, and it could leak on your floor.
B: Okay. Well, could you book me in for the eighteenth anyway? If I manage to fix it, I'll cancel.
A: Good idea. There's no charge as long as you cancel at least a day before. Morning or afternoon?
B: Afternoon. I work until noon on Thursdays.
A: Done. You're down for between one and four. I'll text you the details.
B: Great. Now I just need to tell my son that he's washing dishes this week.
A: Ha! Maybe he'll help you fix it a little faster.""",
["What does the man advise the woman to do until the machine is fixed?|Wash the dishes by hand|Run it only when it is full|Put a towel under the machine|Empty the water after each use|I'd wash by hand if I were you|«if I were you» یعنی توصیه. دلیلش: ممکنه بدتر بشه و آب پس بده.",
 "What do the speakers finally arrange?|A visit that can be cancelled|A refund before the holidays|A free replacement pump|A morning appointment on Thursday|If I manage to fix it, I'll cancel|وقت پنجشنبه ۱۸ام، بعدازظهر، رزرو شد. اگه خودش درستش کرد کنسل می‌کنه."])]),

dict(id="s3", title="Booking the community hall", intro="You will hear a conversation between a man and a woman at a community centre. The man wants to plan an event.", A="af_sarah", B="am_puck", an="Coordinator", bn="Visitor", secs=[
("""A: Hello, welcome to the Maple Ridge Community Centre. What can I do for you?
B: Hi. I'd like to rent a room for a party. It's my parents' fortieth anniversary, and my sister and I are organizing it.
A: Oh, that's lovely. When is it?
B: Their actual anniversary is Wednesday, June the third, but nobody can come on a weekday. So we were thinking of Saturday, June the sixth.
A: Let me see. And how many guests?
B: We started with thirty. Then my mother found out about it, and now it's about seventy.
A: So it's not a surprise party any more?
B: Not since last weekend. My uncle called the house and asked her what he should wear.
A: Oh no! Well, for seventy people, you'd need the Cedar Hall. It holds up to ninety. The Birch Room is cheaper, but the limit there is fifty.
B: The Cedar Hall sounds right. Is it free that Saturday?
A: I'm afraid there's a dance competition in there all day on the sixth. They finish at eight in the evening.
B: Eight? That's too late. A lot of our guests are in their seventies. They'd want to be home by then.""",
["What is the man planning?|A party for his parents|A birthday for his mother|A dance competition|His sister's wedding|It's my parents' fortieth anniversary|جشن چهلمین سالگرد ازدواج پدر و مادرشه. مسابقه رقص مال یه گروه دیگه‌ست.",
 "How did the man's mother learn about the event?|A relative phoned the house.|She saw the guest list.|His sister told her.|She received an invitation.|My uncle called the house|عموش زنگ زد و پرسید چی بپوشه. «uncle» تو گزینه شده «relative».",
 "Why is the Birch Room not suitable?|It is too small.|It is too expensive.|It is already booked.|It closes too early.|the limit there is fifty|هفتاد مهمون دارن و ظرفیت Birch پنجاه نفره. اونی که پره Cedar Hall هست."]),
("""A: Well, I can offer you two other possibilities. The Cedar Hall is free on Sunday the seventh, from noon to six. Or you could have it on Saturday the thirteenth, any time you like.
B: Hmm. My brother is flying in from Calgary, and he has to go back on the eighth. So the thirteenth won't work.
A: Then Sunday it is? An afternoon party could be nice.
B: Actually, yes. We could do a late lunch. What does it cost?
A: It's eighty dollars an hour, with a minimum of four hours. If you live in Maple Ridge, you get twenty percent off.
B: I live in Burnaby, but my parents live here. Does that count?
A: It goes by the name on the contract. So if your mother or father signs it, you'd get the discount.
B: Ha. So they'd be signing the contract for their own party. My mother would think that's hilarious.
A: Lots of families do it. Now, tables and chairs are included, but you have to set them up yourselves.
B: That's fine. What about the kitchen?
A: You can use the fridge and the oven to keep things warm, but you can't actually cook there. Most people bring in a caterer.""",
["Why does the man reject June 13th?|His brother will have left.|The hall is only free at noon.|His parents will be in Calgary.|It costs more on Saturdays.|he has to go back on the eighth|برادرش هشتم برمی‌گرده کلگری، پس سیزدهم نیست.",
 "How can the man get a lower price?|By having a parent sign|By renting for four hours|By setting up the tables|By paying before June|if your mother or father signs it, you'd get the discount|تخفیف به اسم روی قرارداده. پدر و مادرش ساکن Maple Ridge هستن، خودش Burnaby.",
 "What is NOT allowed in the kitchen?|Cooking a meal|Using the fridge|Keeping food warm|Bringing a caterer|you can't actually cook there|یخچال و گرم نگه داشتن با فر آزاده، آشپزی نه."]),
("""B: Okay, so let's say noon to five. We'll need an hour at the start to get ready.
A: I'd be careful there. Seventy chairs take longer than you think, and that includes your cleaning time, too. Why not take the full six hours?
B: That's another eighty dollars, though.
A: Sixty-four, with the discount. And if you go past your time, we charge a hundred and twenty for the extra hour.
B: Oh. In that case, let's take the six hours.
A: I think you'll be glad you did. Will you have music?
B: My niece is going to play the violin, and after that, just a playlist from my phone.
A: You can connect it to our speakers. And will there be alcohol? You'd need a permit for that. You get it online, and it takes about ten days.
B: No, just coffee and punch. My father doesn't drink.
A: That makes it simple. So all I need today is a deposit of a hundred dollars to hold the date. You get that back if the hall is left clean.
B: No problem. And the contract?
A: Take it home with you, get it signed, and bring it back by Friday.
B: Perfect. I'm having dinner with my parents tonight, so I'll do it then.""",
["Why does the man decide to rent the hall for six hours?|Staying late would cost more.|The music will be long.|The hall has no shorter rentals.|His guests asked for more time.|we charge a hundred and twenty for the extra hour|یه ساعت اضافه با تخفیف ۶۴ دلاره، ولی اگه دیر کنه ۱۲۰ دلار جریمه‌ست.",
 "What will the man do this evening?|Get the contract signed|Pay the hundred-dollar deposit|Apply for a permit online|Choose songs for the party|I'm having dinner with my parents tonight, so I'll do it then|امشب شام پیش پدر و مادرشه و قرارداد رو امضا می‌گیره. بیعانه رو همین امروز میده."])]),

dict(id="s4", title="The wrong parking ticket", intro="You will hear a conversation between a woman and a man at a city office. The woman has received a parking ticket.", A="am_adam", B="af_nova", an="Officer", bn="Driver", secs=[
("""A: Number fifty-three, please. Hi. How can I help?
B: Hi. I got this parking ticket on Monday, and I don't think it's fair.
A: Okay. Can I see it? So this says you were parked on Alder Street at four twenty in the afternoon, in a no-stopping zone.
B: Right, but I paid for parking. I've got the receipt on my phone. I paid until five thirty.
A: I see. The trouble is, on Alder Street you can't park between three and six on weekdays, even if you've paid. That lane is used for traffic during rush hour.
B: Yes, I found that out later. But there was no sign where I parked! That's my point.
A: There should be one at each end of the block.
B: There's one at the north end. I went back yesterday and checked. At the south end, there's just a pole with nothing on it.
A: Really? That's interesting. Did you happen to take a photo?
B: I took five. Here, look. You can even see my dentist's office behind it. That's where I was.
A: Hmm. You're right, the sign is definitely missing. I've never seen that before.""",
["Why did the woman get a ticket?|She parked there at a restricted time.|She did not pay for parking.|She stayed after her time ended.|She parked in front of an office.|you can't park between three and six on weekdays|پول داده بود، ولی بین ۳ تا ۶ عصر اونجا پارک ممنوعه و ساعت ۴:۲۰ بود.",
 "What is the woman's main complaint?|A sign was missing.|The machine was broken.|The officer was rude.|The fine was too high.|there was no sign where I parked|«That's my point» نشون میده حرف اصلیش همینه: تابلویی نبود.",
 "Why did the woman go back to Alder Street?|To check the signs|To see her dentist|To move her car|To buy another receipt|I went back yesterday and checked|دیروز برگشت که تابلوها رو ببینه. دندون‌پزشکی مال روز دوشنبه بود."]),
("""B: So can you just cancel it?
A: I wish I could, but nobody at this desk can do that. You have two choices. The first is to pay it. If you do that within fourteen days, it's forty-eight dollars instead of eighty.
B: But that means I'm admitting I was wrong.
A: Exactly. Once you pay, you can't dispute it. The second choice is to ask for a review. You explain what happened, you attach your photos, and someone looks at it.
B: That sounds better. How long does it take?
A: Right now, about six weeks.
B: Six weeks! And if they say no, do I still get the lower price?
A: That's what most people ask. If you apply for the review within the fourteen days, then yes. The lower price is held for you until there's a decision.
B: Oh, so I don't really lose anything by trying.
A: Just a bit of time. And between you and me, with those pictures, I'd say you have a very good chance.
B: Then that's what I'll do. Can I do it here with you?
A: You can fill out a paper form, but they get typed in by hand, and that adds another week. Online is faster.""",
["What happens if the woman pays the ticket?|She can no longer argue against it.|She must also send in her photos.|She will wait six weeks for a receipt.|She will get her money back later.|Once you pay, you can't dispute it|«dispute» یعنی اعتراض کردن. پرداخت یعنی قبول تخلف.",
 "How much would the woman pay if her review is refused?|$48|$80|$14|$128|The lower price is held for you|اگه ظرف ۱۴ روز درخواست بده، همون قیمت پایین‌تر (۴۸ دلار) براش می‌مونه.",
 "What does the man say about the paper form?|It takes longer to process.|It is no longer accepted.|It cannot include photos.|It has to be mailed in.|that adds another week|فرم کاغذی قبول میشه، ولی دستی وارد میشه و یه هفته طولانی‌تره."]),
("""B: Okay, online then. Is there anything special I should write?
A: Keep it short. Give the time, the place, and say the sign was missing at the south end. Don't write about being upset. They get pages and pages of that.
B: Fair enough. And should I send all five photos?
A: I'd pick two. One close up of the pole, and one that shows the whole street, so they can see where it is. The one with the dentist's office is perfect for that.
B: Great. Should I send the parking receipt, too?
A: Yes, definitely. It shows you were trying to follow the rules.
B: Good point. I hadn't thought of that.
A: And there's one more thing. You should report the missing sign. Call three one one. It's a different department, but they'll give you a report number.
B: Oh, I don't mind doing that. I wouldn't want somebody else to get a ticket.
A: It helps you, too. If you put that number in your application, the reviewer can see that the city knows about it.
B: Oh, clever! So I should call first, and then apply.
A: That's the order I'd do it in. You've got until the twenty-second, so there's no rush.
B: I'll do it at lunch, before I forget. Thank you so much.""",
["What does the man suggest about the photos?|Sending only two of them|Sending all five of them|Taking some new ones|Printing them on paper|I'd pick two|پنج تا عکس داره، ولی پیشنهاد مأمور دوتاست: یکی نزدیک از تیر، یکی از کل خیابون.",
 "What should the woman do first?|Report the missing sign|Fill in the online form|Return to Alder Street|Contact her dentist's office|So I should call first, and then apply|اول زنگ به ۳۱۱ برای گرفتن شماره گزارش، بعد پر کردن درخواست."])]),

dict(id="s5", title="Choosing an evening class", intro="You will hear a conversation between a man and a woman at a college. The man is asking about courses.", A="af_kore", B="am_fenrir", an="Advisor", bn="Student", secs=[
("""A: Hi, come on in. Have a seat. What brings you here today?
B: Thanks. I signed up for an evening course in bookkeeping, and I've just found out I can't go. It's on Tuesdays and Thursdays, and my shifts at work have changed.
A: That's a shame. What do you do?
B: I'm a cook. I used to work mornings, but the restaurant has started opening for dinner, so now I'm there four nights a week.
A: So which evenings are you free?
B: Only Mondays, and Sundays, but I guess you're closed then.
A: We are. Has the course started yet?
B: No, it starts next week, on the fourteenth. I was really looking forward to it. My plan is to open my own café one day, and I'm hopeless with numbers.
A: Well, that's a great reason to take it. Let me see what else there is. Would you want to get your money back, or move to a different class?
B: I'd rather move, if there's something that fits. A friend told me I'd lose my money either way.
A: No, not at all. Up to the first day of class, you can switch for free.
B: Oh, that's a relief.""",
["Why can't the man attend the course?|His work schedule has changed.|He has found a different job.|The class has been cancelled.|He is opening a new restaurant.|my shifts at work have changed|شیفتش عوض شده و چهار شب در هفته سر کاره. کافه فقط یه برنامه برای آینده‌ست.",
 "Why does the man want to study bookkeeping?|He hopes to run a business.|He wants to be an accountant.|His manager asked him to.|His friend recommended it.|My plan is to open my own café one day|می‌خواد یه روز کافه خودش رو باز کنه.",
 "What was the man wrong about?|Losing the money he paid|The day the course begins|The days the college is closed|The cost of the course|No, not at all|دوستش گفته بود پولش از دست میره، ولی تا روز اول کلاس تغییر مجانیه."]),
("""A: Okay, I've found three things. There's the same course on Saturday mornings, from nine to twelve.
B: Saturday mornings? I finish work at midnight on Fridays. I'd be asleep on the desk.
A: Fair enough. There's also an online version. You watch the lessons whenever you like, and you hand in one assignment a week.
B: I tried an online course last year. I did two weeks, and then I just stopped. I need a real teacher in front of me.
A: You're not the only one. Then there's this. It's called Money for Small Business. It's on Monday evenings, six thirty to nine.
B: Mondays! That works. Is it the same as bookkeeping?
A: Not quite. It covers basic bookkeeping, but also pricing, taxes, and how to get a loan. It doesn't go as deep, but for someone who wants to open a café, it might be even better.
B: It does sound more useful, actually. How long is it?
A: It's eight weeks instead of twelve. And it's two hundred and sixty dollars. You paid three ninety, so you'd get the difference back.
B: So it's shorter, it's cheaper, and it's on my day off. What's the catch?""",
["What does the man dislike about the Saturday class?|It is too early for him.|It is far from his work.|It lasts for too long.|It is taught online.|I finish work at midnight on Fridays|جمعه‌ها تا نصف شب کار می‌کنه و ۹ صبح شنبه خوابه.",
 "What does the man say about his online course?|He did not finish it.|He finished it in two weeks.|He had a very good teacher.|He found it too simple.|then I just stopped|دو هفته رفت و ول کرد، نه اینکه دو هفته‌ای تمومش کرد.",
 "How is the Monday course different?|It includes more topics.|It lasts for more weeks.|It costs more money.|It teaches more bookkeeping.|also pricing, taxes, and how to get a loan|موضوع‌های بیشتری داره، ولی حسابداریش سطحی‌تره. کوتاه‌تر و ارزون‌تر هم هست."]),
("""A: Well, there is one small thing. The class is full. But you'd be second on the waiting list.
B: Oh. So I probably won't get in.
A: I wouldn't say that. Nearly every term, three or four people drop out in the first week. I'm fairly confident you'll get a place.
B: And what happens to my money in the meantime?
A: I'll keep it in your account. If a place doesn't open up by the twenty-first, you can have all of it back.
B: That seems fair. But if I get in late, won't I miss the first class?
A: You might. But the teacher, Mr. Okafor, lets people on the list sit in on the first evening. You just have to email him and ask.
B: He won't mind?
A: Not at all. He's one of our friendliest teachers. He used to own a bakery, so he'd be a good person for you to know.
B: Really? Then I definitely want to meet him. Can you give me his email?
A: Here, I'll write it down for you. And do it today if you can, because he likes to know how many handouts to print.
B: I'll do it on the bus home. Thanks so much for your help.
A: You're welcome. Save me a table when your café opens!""",
["What does the woman think about the waiting list?|The man will likely get in.|The man should not join it.|It is longer than usual.|It moves very slowly.|I'm fairly confident you'll get a place|هر ترم سه چهار نفر انصراف میدن و اون نفر دومه.",
 "Why should the man write to Mr. Okafor?|To ask to attend the first class|To ask for his money back|To ask about a job at a bakery|To ask for some extra handouts|You just have to email him and ask|باید ایمیل بزنه که اجازه بگیره جلسه اول بشینه سر کلاس."])]),

dict(id="s6", title="Moving a sofa", intro="You will hear a conversation between a woman and a man in an apartment building. The woman is moving in.", A="am_onyx", B="af_jessica", an="Neighbour", bn="New tenant", secs=[
("""A: Excuse me. Are you okay there? That looks heavy.
B: Oh, hi! Sorry, am I blocking the hallway? I'm moving into three oh six, and this sofa won't go through the door.
A: No, no, you're fine. I'm across the hall, in three oh five. I'm Victor.
B: Nice to meet you. I'm Priya. I've had better first days.
A: Are you doing this alone?
B: My brother was helping me, but he hurt his back on the second trip, so he's lying on my kitchen floor.
A: Oh dear. And you didn't hire movers?
B: I did for the big things, on Saturday. But the sofa only came today. The delivery men said they only bring it as far as the front door of the building. They left it in the lobby!
A: That's ridiculous. So how did you get it up here?
B: The elevator, and a lot of pushing. But now it's stuck. I measured the living room twice, but I never thought to measure the door.
A: Everybody does that. When I moved in, I had to give away a beautiful desk.
B: Please don't say that. I've been saving up for this sofa for almost a year.""",
["What is the woman's problem?|Her sofa will not fit through the door.|Her sofa was sent to the wrong place.|The elevator has stopped working.|The movers did not come on Saturday.|this sofa won't go through the door|مبل از در رد نمیشه. آسانسور سالمه و باهاش آوردنش بالا.",
 "Why can't the woman's brother help?|He has been injured.|He has gone back home.|He is at work today.|He is cooking in the kitchen.|he hurt his back on the second trip|کمرش درد گرفته و کف آشپزخونه دراز کشیده.",
 "What mistake did the woman make?|She did not measure the doorway.|She measured the room wrong.|She did not hire any movers.|She bought a used sofa.|I never thought to measure the door|اتاق رو دو بار اندازه گرفت، ولی در رو نه."]),
("""A: Well, let's think about this. Do the legs come off?
B: I don't think so. Let me look underneath. Oh, wait. Yes, they do. They just screw in.
A: Great. That's about ten centimetres right there. How wide is the doorway?
B: I've got a measuring tape. Let's see. Eighty-one centimetres. And the sofa is ninety-five from front to back.
A: So without the legs, it's eighty-five. Still four too many. What if we take the door off? That usually gives you another three or four.
B: Can we do that? I'm only renting. I don't want to get in trouble on my first day.
A: You'd have to ask Mrs. Lam. She's the building manager. She's nice, but she likes to know about things in advance.
B: Is there any other way? I saw a video where people brought one in through the balcony, with ropes.
A: On the third floor? No, please don't. Someone tried that two years ago, and we had a broken window and a very angry woman on the second floor.
B: Okay, okay. No ropes. I'll call Mrs. Lam. Do you have her number?
A: It's on the notice board downstairs, but I have it in my phone. Here.""",
["How wide is the doorway?|81 centimetres|85 centimetres|95 centimetres|91 centimetres|Eighty-one centimetres|در ۸۱، مبل ۹۵، و مبل بدون پایه ۸۵ سانته.",
 "Why is the woman unsure about removing the door?|She does not own the apartment.|She does not have the right tools.|She thinks it will not help.|She thinks the door is too heavy.|I'm only renting|مستأجره و نمی‌خواد روز اول دردسر درست کنه.",
 "What does the man think about using the balcony?|It is a dangerous idea.|It is worth trying first.|It would take too long.|It would cost too much.|No, please don't|دو سال پیش یکی امتحان کرد و پنجره شکست."]),
("""B: Okay, I talked to her. She's fine with us taking the door off, but she doesn't want us to do it ourselves. The caretaker has to do it.
A: Oh, that's Tomas. He's great. When can he come?
B: Not until five. He's fixing a leak in the other building. And it's only two fifteen now.
A: Well, you can't leave the sofa out here for three hours. If there was a fire, nobody could get past.
B: That's what she said, too. She told me to put it back in the lobby.
A: That's a lot of work. Listen, why don't we just stand it up on its end, inside my apartment? I have a wide hallway, and my door is a bit bigger. I had it replaced last year.
B: Are you sure? That's so kind of you.
A: It's three metres away. It's much easier than the elevator.
B: I don't know how to thank you. Can I at least order some pizza for dinner? For you, and Tomas, and my poor brother?
A: Now you're talking. But no mushrooms on mine, please.
B: Deal. Let me just get these legs off first, and then we'll move it.
A: And I'll clear some shoes out of the way.""",
["Where will the sofa be until five o'clock?|In the man's apartment|In the building's lobby|In the third-floor hallway|In the other building|inside my apartment|مدیر گفت برگردونش لابی، ولی همسایه پیشنهاد داد بذارنش خونه خودش و قبول شد.",
 "What will the woman do next?|Remove the legs of the sofa|Order a pizza for everyone|Take the door off its frame|Move some shoes out of the way|Let me just get these legs off first|«first» کلیده: اول پایه‌ها، بعد جابه‌جایی. پیتزا برای شامه و کفش‌ها با همسایه‌ست."])]),

dict(id="s7", title="A lost phone on the train", intro="You will hear a conversation between a man and a woman at a transit customer service office. The man has lost something.", A="af_nicole", B="am_liam", an="Clerk", bn="Passenger", secs=[
("""A: Next, please. Hi there.
B: Hi. I think I left my phone on the train this morning. Is this the right place?
A: It is. Which line were you on?
B: The Expo Line. I got on at Surrey Central at ten to eight, and I got off downtown, at Granville.
A: And when did you notice it was gone?
B: Not until I got to the office. I went to check the time, and my pocket was empty. I'm pretty sure it slipped out when I was sitting down. I was reading, so I wasn't paying attention.
A: Have you tried calling it?
B: Yes, from a colleague's phone. The first time, it rang and rang. When I tried again an hour later, it went straight to voice mail.
A: Hmm. So either the battery died, or somebody turned it off.
B: That's what I'm afraid of. Although it was only at about twenty percent when I left home, so I'm hoping it's the battery.
A: Let's stay positive. Honestly, most phones that are found on the train do get handed in. What does yours look like?
B: It's a black Samsung, in a red case. There's a crack in the top left corner of the screen.""",
["When did the man realize his phone was missing?|When he arrived at work|When he got off the train|When he sat down to read|When a colleague called him|Not until I got to the office|«Not until» یعنی تازه وقتی رسید اداره فهمید.",
 "What does the man hope has happened?|The phone has run out of power.|Someone has turned the phone off.|A colleague has found the phone.|The phone is still at his home.|I'm hoping it's the battery|دو احتمال هست: باتری تموم شده یا یکی خاموشش کرده. امیدش به باتریه.",
 "How does the woman feel about the man's chances?|Hopeful|Doubtful|Annoyed|Surprised|Let's stay positive|میگه بیشتر گوشی‌هایی که پیدا میشن تحویل داده میشن، پس امیدواره."]),
("""A: Okay, I've checked the system. We've got three phones from this morning, but none of them has a red case.
B: Oh. So that's it, then.
A: Not necessarily. Things get turned in at the end of each line first. They're brought here in a van twice a day, at noon and at six.
B: And it's only eleven twenty now.
A: Right. So yours could be sitting in a box at the end of the line. I can't see those until they arrive.
B: Could I just go out there and ask?
A: You could, but the staff there aren't allowed to give anything back. It all has to come through this office, so we can check people's ID.
B: That makes sense. In the meantime, is there anything I should be doing? I've got my banking on that phone.
A: Then I'd lock it right away. You can do that from any computer.
B: Oh, of course. I should have thought of that. Should I ask the phone company to cancel my number as well?
A: I wouldn't do that yet. If someone finds it, they may call you, or answer when you ring. Give it a day.
B: Okay. So lock it, but keep the number.""",
["Why might the phone not be in the system yet?|It has not reached the office.|It has no red case on it.|It was handed to the police.|It was found by the van driver.|yours could be sitting in a box at the end of the line|وسایل اول آخر خط تحویل میشن و ظهر و شش عصر با ون میان دفتر.",
 "Why shouldn't the man go to the end of the line?|The staff there cannot return items.|The office there is closed today.|The trip would take too much time.|The next van leaves at noon.|the staff there aren't allowed to give anything back|کارکنان اونجا اجازه پس دادن ندارن، چون کارت شناسایی باید اینجا چک بشه.",
 "What does the woman advise the man NOT to do yet?|Cancel his phone number|Lock his phone|Use a computer|Contact his bank|I wouldn't do that yet|قفل کردن رو همین حالا بکنه، ولی شماره رو فعلاً کنسل نکنه."]),
("""A: Let me fill out a report for you. Then if it comes in, we can contact you. Oh, but I can't call you, can I?
B: Ha! No, not really. I can give you my work number. It's extension two one seven. I'm there until four thirty.
A: And after that?
B: Email is best. I can check it at home.
A: Good. I'll put down both. Now, is there something on the phone that proves it's yours? We always ask.
B: The picture on the lock screen is my daughter, holding a big orange pumpkin.
A: Perfect. Nobody could guess that.
B: So when should I check back?
A: The noon van usually gets unpacked by one. I'll look for it myself, and I'll call you at work either way. That saves you a trip.
B: Really? That would be amazing. I thought I'd have to wait in line again.
A: No need. But if it does turn up, bring some photo ID, and come before seven. That's when we close.
B: I can come straight from work. It's only two blocks away.
A: Then let's hope for the best. And go lock that phone!
B: I'm doing that the minute I get back to my desk. Thank you.""",
["What will the woman do in the early afternoon?|Phone the man at his office|Send the man an email|Close the office for the day|Visit the end of the line|I'll call you at work either way|«either way» یعنی چه پیدا بشه چه نشه، حدود ساعت یک به محل کارش زنگ می‌زنه.",
 "Why does the man describe a picture?|To prove he owns the phone|To help find his daughter|To explain how he lost it|To show what his case looks like|is there something on the phone that proves it's yours|عکس صفحه قفل ثابت می‌کنه گوشی مال خودشه."])]),

dict(id="s8", title="A mistake on the phone bill", intro="You will hear a conversation between a woman and a man in an internet company's store. The woman has a question about her bill.", A="am_echo", B="af_aoede", an="Clerk", bn="Customer", secs=[
("""A: Hi, thanks for waiting. What can I help you with?
B: Hi. It's about my internet bill. I usually pay sixty-five dollars a month, and this month it's a hundred and seven.
A: That's a big jump. Do you have your account number?
B: Yes, it's on the bill here. I haven't changed anything. I haven't watched more movies, or gone over a limit or anything like that.
A: No, you're on an unlimited plan, so that wouldn't matter. Let me have a look. Okay, I see two things. First, your discount ended on October the thirty-first.
B: What discount?
A: When you joined us, you got a special price for two years. The regular price is eighty-five.
B: Nobody told me it was going to end.
A: We did send an email, back in September.
B: Well, I get about ten emails a week from you, and they're mostly advertising. I just delete them.
A: To be honest, so does everyone. I think that kind of thing should come in a letter.
B: I agree. So that explains twenty dollars. What about the rest?
A: There's also a charge of twenty-two dollars for renting a second modem.
B: A second modem? I live alone, in a one-bedroom apartment!""",
["Why has the woman come to the store?|Her bill is higher than usual.|Her internet is too slow.|She wants a second modem.|She wants to end her contract.|this month it's a hundred and seven|همیشه ۶۵ دلار می‌داد، این ماه شده ۱۰۷.",
 "Why didn't the woman know about the price change?|She didn't read the email.|The letter went to the wrong address.|The company forgot to tell her.|She misunderstood a clerk.|I just delete them|شرکت سپتامبر ایمیل زده بود، ولی اون ایمیل‌ها رو نخونده پاک می‌کنه.",
 "How does the woman feel about the modem charge?|Surprised|Grateful|Bored|Guilty|A second modem? I live alone|تنها زندگی می‌کنه، پس مودم دوم براش عجیبه. تکرار با لحن سؤالی یعنی تعجب."]),
("""A: So you never asked for another modem?
B: No. The only thing that's happened is that my old one broke in the summer. A technician came and put in a new one.
A: Ah. And what happened to the old one?
B: He left it with me. He said somebody would send me a box to mail it back in. The box never came, so it's still in my closet.
A: Well, there's the answer. The system thinks you're using both of them.
B: But why did it only start now? That was in July.
A: You get ninety days to return the old one. After that, the charges start automatically.
B: I see. So if I bring it in, will you take off the twenty-two dollars?
A: I can take it off right now, because the box was our mistake. But you do need to bring the modem back, or it'll show up again next month.
B: That's fine. I'm back in this area on Saturday. Is that all right?
A: Saturday's perfect. We're open from ten to five. Bring the power cord, too, if you have it. A lot of people forget that.
B: I think it's all in the same bag.""",
["Why was the woman charged for a second modem?|The old one was not returned.|The new one cost more to rent.|The technician installed two of them.|She ordered one by mistake.|The system thinks you're using both of them|مودم خراب قبلی هنوز تو کمدشه، پس سیستم فکر می‌کنه از هر دو استفاده می‌کنه.",
 "Why does the man remove the charge immediately?|The company made an error.|The woman is a new customer.|The woman has brought the modem.|The ninety days are not over.|because the box was our mistake|شرکت جعبه رو نفرستاده بود، پس اشتباه خودشون بوده.",
 "What should the woman do on Saturday?|Return the old modem|Pick up an empty box|Meet a technician|Pay the rest of the bill|I'm back in this area on Saturday|شنبه مودم قدیمی و سیم برقش رو میاره."]),
("""B: Now, what about the price? Eighty-five dollars is a lot for just one person.
A: It is. Let's see what we can do. What do you use the internet for?
B: Email, the news, and a video call with my grandchildren on Sundays. Maybe a movie now and then.
A: Then you're paying for much more speed than you need. We have a smaller plan for fifty-five.
B: Would the video calls still work?
A: Absolutely. You wouldn't notice any difference. Now, there's also a deal where you get internet and a cell phone together for ninety.
B: No, thanks. I've been with the same phone company for years, and I'm happy with them.
A: No problem. I have to ask. So, the plan for fifty-five?
B: Is that another one of those special prices that disappears?
A: Ha! No, that's the regular price. It could go up a little some day, but there's no discount to run out. And there's no contract.
B: Then yes, please. That's even less than I was paying before.
A: Great. It'll start on the first of December. And would you like your bills on paper from now on?
B: Is there a charge for that?
A: Three dollars a month. But I could turn off the advertising emails instead, and that's free.
B: Oh, do that! Then I might actually read the important ones.""",
["Why does the woman choose the $55 plan?|It suits her limited needs.|It includes a cell phone.|It has a special discount.|It is faster than her old plan.|you're paying for much more speed than you need|مصرفش کمه، پس پلن کوچیک‌تر کافیه. ۵۵ دلار قیمت عادیه، نه تخفیف.",
 "What does the woman decide about her bills?|She will keep getting them by email.|She will pay extra for paper ones.|She will collect them at the store.|She will have her phone company pay them.|Then I might actually read the important ones|قبض کاغذی ماهی ۳ دلاره. ترجیح داد ایمیل بمونه و فقط تبلیغات قطع بشه."])]),
]
