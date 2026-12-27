# Exam-level sets. Every wrong option reuses something said in the recording.
# Question: text | correct | wrong ~ why it is a trap | wrong ~ why | wrong ~ why | evidence | Persian explanation
SETS = [
dict(id="h1", title="The sofa delivery", intro="You will hear a conversation between a man and a woman in a furniture store. The woman is calling in person about an order.", A="am_michael", B="af_heart", an="Store manager", bn="Customer", secs=[
("""A: Good afternoon. I'm Leonard, I look after the floor here. Somebody told me there was an issue with a delivery?
B: Well, I wouldn't call it an issue with the delivery. The drivers were lovely, and they came right on time. It's what they left behind that I'm not thrilled with.
A: Okay. This is the grey sectional? Order from the eleventh?
B: That's what the paper says, yes. And when I ordered it, the fellow showed me a little square of fabric, and I said, fine, that one. But what's sitting in my living room is practically blue.
A: Hm. We do hear that now and then. Under the store lights, that fabric looks a lot warmer than it does at home. It's the same code, though. Slate, forty-two.
B: I thought of that, so I carried a cushion out to the balcony. It's blue in there, it's blue out here, and my sister, who tells me I'm imagining things about once a week, took one look and said, that's blue.
A: Did you happen to bring the cushion with you?
B: It's in the car. I was going to bring it in, but I'm in a loading zone, and I figured I'd find out first whether anybody would talk to me.
A: Please, go and get it. If it's from a different batch than the sample, that's on us, and I'd rather see it than argue about it. I'll have someone keep an eye on your car.""",
["What is the woman unhappy about?|The appearance of an item she bought|How the delivery was handled ~ «delivery» رو شنیدی، ولی گفت راننده‌ها عالی بودن و سر وقت اومدن|The time it took for her order to arrive ~ گفت «right on time»|The way a salesperson spoke to her ~ فروشنده فقط نمونه پارچه رو نشون داده بود، ازش شکایتی نداشت|what's sitting in my living room is practically blue|مشکل رنگ مبله، نه تحویل. اول جمله «I wouldn't call it an issue with the delivery» تله رو باطل می‌کنه.",
 "Why did the woman take a cushion outside?|To rule out one explanation|To show it to her sister ~ خواهرش هم دید، ولی دلیل بیرون بردن این نبود|To put it in her car ~ کوسن الان تو ماشینه، ولی بالکن موضوع دیگه‌ایه|To let it dry in the sun ~ حرفی از خیس بودن نبود|I thought of that, so I carried a cushion out to the balcony|می‌خواست مطمئن بشه تقصیر نور نیست. «rule out» یعنی رد کردن یک احتمال.",
 "What does the man imply about the store?|It may be responsible for the problem.|Its lights should be replaced ~ نور رو به عنوان دلیل احتمالی گفت، نه اینکه باید عوض بشه|It rarely gets complaints like this ~ برعکس: «We do hear that now and then»|It no longer sells that fabric ~ فقط کد پارچه رو گفت، نگفت تموم شده|that's on us|«that's on us» یعنی تقصیر ماست. ولی شرطیه (If)، پس «may»."]),
("""A: You're right. I've got the sample here, and yours is a shade darker, no question. It's the same code, but they must have changed the dye. I'm sorry about that.
B: Thank you. You have no idea how nice it is to hear that. So what happens now?
A: Well, the simplest thing is that I refund you, and we pick it up. You'd have your money by the end of the week.
B: And then I'm sitting on the floor. I gave my old one to my nephew the day before this one came.
A: Right. In that case, I could order you a replacement from the original batch. The factory's in Quebec, so you'd normally be looking at five weeks. Six, if they're busy.
B: My in-laws are staying with us from the ninth. That's three weeks from Saturday, and there are four of them.
A: You could hang on to the blue one until the new one shows up. We'd swap them the same day.
B: Oh! I assumed you'd have to take it right away. Then I don't mind waiting, honestly. What about the cost? I'm not paying for two deliveries, I hope.
A: No, no. There's nothing to pay. The only thing I'd ask is that you keep the cover on it, especially with guests in the house. If it comes back with wine all over it, I'll have a hard time explaining that to head office.
B: You haven't met my father-in-law. I'll put him in the armchair.""",
["Why does the woman not want a refund?|She would have no place to sit.|She would have to wait a week for it ~ آخر هفته پول می‌رسید، ولی این دلیلش نبود|She still likes the blue one better ~ فقط قبول کرد موقتاً نگهش داره|She has already given it to her nephew ~ مبل قدیمی رو داده، نه این یکی|And then I'm sitting on the floor|مبل قدیمی رو داده به خواهرزاده‌ش، پس اگه این رو پس بده مبلی نداره.",
 "What changes the woman's mind about waiting?|Keeping the present sofa in the meantime|Getting the new one in three weeks ~ سه هفته دیگه مهمون‌ها میان، مبل ۵ تا ۶ هفته طول می‌کشه|Not having to pay for the new cover ~ روکش فقط باید روی مبل بمونه|Finding out the factory is not busy ~ گفت اگه شلوغ باشن شش هفته|You could hang on to the blue one until the new one shows up|«hang on to» یعنی نگه داشتن. فکر می‌کرد باید فوراً پسش بده.",
 "What does the woman suggest about her father-in-law?|He might spill something.|He prefers sitting in an armchair ~ خودش می‌خواد اونجا بشوندش، نه اینکه اون دوست داشته باشه|He would be hard to explain things to ~ «hard time explaining» درباره دفتر مرکزی بود|He is not staying with them ~ جزو همون چهار مهمونه|You haven't met my father-in-law|جواب حرف شراب ریختنه. با شوخی میگه اون همون آدمیه که میریزه."]),
("""A: All right. I've put the order through. Now, I should mention one thing. The factory won't promise the colour in writing. They just say, as close as possible.
B: So I could wait six weeks and end up with another blue one?
A: It's unlikely, but I can't rule it out. What I'd suggest is this. I'll have them mail me a piece of the actual fabric before they cut it. You come in, or I send it over to you, and if you're not happy, we stop right there.
B: That would make me feel a lot better. Could you send it? I'm over in Port Moody, and it took me an hour and ten to get here.
A: Sure. It'd be about ten days. I've got you down at eighteen fifty Clarke Street?
B: Fifteen eighty. Eighteen fifty is the bakery. We get their mail, they get ours.
A: Good thing I asked. Fifteen eighty. And a phone number?
B: The one you've got is my husband's, and he never picks up. Let me give you mine. Actually, email's better. I'm a nurse, so I can't answer the phone on shift.
A: Email it is. And if you decide in the end that you'd sooner have your money back, that's still open to you. Up until they cut the fabric, that is. After that, I'm stuck with it.
B: That's more than fair. You know, I practised a whole speech in the car.
A: Well, I'm a little sorry I missed it.""",
["What will the man send to the woman?|A sample for her to approve|A written promise about the colour ~ کارخونه همچین قولی کتبی نمیده|A new cushion for her sofa ~ کوسن مال بخش اول بود|A letter from the factory ~ کارخونه پارچه پست می‌کنه، نه نامه|I'll have them mail me a piece of the actual fabric|تکه‌ای از پارچه واقعی رو می‌فرسته که قبل از برش تأیید کنه.",
 "Until when can the woman cancel her order?|Until work on the sofa begins|Until the end of the six weeks ~ شش هفته زمان ساخته|Until ten days from today ~ ده روز زمان رسیدن نمونه‌ست|Until the sofa is delivered to her ~ بعد از برش پارچه دیگه دیره|Up until they cut the fabric|«cut the fabric» با «work begins» جایگزین شده. شرط رو آخر جمله گفت."])]),

dict(id="h2", title="A new pair of glasses", intro="You will hear a conversation between a woman and a man in an eyeglasses store. The man picked up new glasses last week.", A="af_kore", B="am_puck", an="Optician", bn="Customer", secs=[
("""A: Hi, there. Are you here for an eye exam, or to look at frames?
B: Neither, I'm afraid. I picked these up last Thursday, and I've had a headache ever since. I gave it the weekend, because the young man said they'd take some getting used to.
A: That's generally true. Three or four days, for most people. But a week is on the long side. Are things blurry?
B: No, that's what's odd. I can read the tiny print on a medicine bottle, which I couldn't do before. It's more that the floor isn't where I expect it to be. I missed a step coming out of the bank on Monday.
A: Oh, no. Did you hurt yourself?
B: Only my pride. There was quite a lineup. But I drive a school bus, so you can see why I'm not keen to wait another week and hope for the best.
A: You haven't been driving in them, have you?
B: Heavens, no. I've been wearing my old ones for work. They've got a crack in them, but at least the road stays put.
A: Good. Now, are these your first progressives? I mean, with the reading part at the bottom?
B: No, I've had those for six or seven years. That's why I didn't think it was me.
A: Then I don't think it is, either. Let me put them on the machine, and see what they actually made.""",
["What problem is the man having with his new glasses?|He misjudges where things are.|He cannot read small print ~ برعکس: حالا ریزترین نوشته رو می‌خونه|He sees everything as blurry ~ پرسید تاره؟ گفت «No»|He finds that they have cracked ~ عینک قدیمیش ترک داره|the floor isn't where I expect it to be|زمین اونجایی که فکر می‌کنه نیست، یعنی فاصله رو اشتباه تشخیص میده.",
 "Why is the man unwilling to wait longer?|His job depends on his eyesight.|His old glasses are broken ~ ترک دارن، ولی باهاشون رانندگی می‌کنه|He was hurt when he fell at the bank ~ فقط «my pride»، یعنی آسیبی ندید|He was told to come back in a week ~ گفته بودن چند روز عادت لازم داره|I drive a school bus|راننده سرویس مدرسه‌ست و کارش با چشم و ایمنی بچه‌ها سروکار داره.",
 "Why does the woman ask about progressives?|To find out if he is used to that type|To sell him a better type ~ حرف فروش نبود|To check if he has a reading problem ~ «reading part» قسمتی از عدسیه|To learn how old his last pair is ~ شش هفت سال مدت استفاده از این نوعه|are these your first progressives|اگه بار اولش بود، سردرد طبیعی بود. چون سال‌ها استفاده کرده، پس مشکل از عینکه."]),
("""A: Well, the prescription's perfect. Both eyes, exactly what the doctor wrote.
B: So it is me.
A: Hold on. The strength is right, but the centres are off. There's a spot in each lens that has to sit directly in front of your pupil. On the left one, it's four millimetres too low.
B: Four millimetres? That's nothing, is it?
A: In ordinary glasses, you might not notice. In these, it means you're looking through the reading part when you look at your feet. Did somebody measure you with the frames on?
B: A fellow drew a dot on the glass with a pen. But, come to think of it, that was on a different pair. I changed my mind at the last minute, because those pinched my nose.
A: There it is. They used the first measurements on the second frames. That shouldn't have happened, and I apologize.
B: To be fair, I was the one who switched. He'd already done all the paperwork.
A: That's kind of you, but it was still our job to do it over. So, new lenses, at no charge, obviously. The frames are fine.
B: And how long is that going to take? The first ones took nearly three weeks.
A: That was over the holidays. I can mark it as a remake, and they go to the front of the line. I'd say five working days. I'd rather promise you that, and call you early.""",
["What is wrong with the glasses?|The lenses were not positioned correctly.|The lenses are not strong enough ~ گفت «The strength is right»|The frames are too tight on his nose ~ اون یه فریم دیگه بود که انتخابش نکرد|The doctor wrote down the wrong numbers ~ نسخه «perfect» بود|the centres are off|«off» یعنی سر جاش نیست. نسخه و قدرت درسته، جای مرکز عدسی اشتباهه.",
 "What does the man say in defence of the employee?|The late change was his own decision.|The first pair had also been comfortable ~ برعکس، بینی‌ش رو اذیت می‌کرد|The paperwork had taken too long ~ فقط گفت کاغذها قبلاً پر شده بود|The holidays made everyone busy ~ خانم گفت، و درباره زمان ساخت بود|I was the one who switched|«To be fair» یعنی منصف باشیم: خودش لحظه آخر فریم رو عوض کرد.",
 "What does the woman suggest about the five days?|It could be sooner.|It might become three weeks ~ سه هفته مال دفعه قبل تو تعطیلات بود|It depends on the holidays ~ تعطیلات تموم شده|It would cost extra ~ گفت «at no charge»|I'd rather promise you that, and call you early|زمان محتاطانه میده و ترجیح میده زودتر زنگ بزنه."]),
("""B: Five days, then. The trouble is, these old ones are hanging on by a thread, and I've got the bus every morning and every afternoon.
A: Could I see them? Oh, my. That's tape.
B: That's good tape.
A: I can't replace that lens, because they don't make that shape any more. But I could lend you a plain pair, just for distance. They wouldn't have the reading part.
B: I don't need to read when I'm driving. Well, only the signs.
A: Then they'd do nicely. I'd have to make them up from your prescription. If you leave me an hour, I can do that in the back.
B: An hour's fine. I need to go to the hardware store, anyway. What do I owe you for those?
A: Nothing. Just bring them back when you collect the others. And let me measure you properly, right now, before you go. Look at the bridge of my nose. Don't move.
B: You've got a very steady hand.
A: Twenty-two years. There. Now, one more thing. When the new ones come in, don't just grab them and run. I want you to try them on here, and walk up and down the stairs a few times.
B: With an audience?
A: Only me. And if there's anything at all that bothers you, you tell me on the spot, not a week later.
B: Yes, ma'am. My wife would like you.""",
["What will the man use for driving this week?|A borrowed pair made for him today|His old pair with a new lens ~ گفت اون عدسی دیگه تولید نمیشه|His new pair until they are remade ~ برای رانندگی خطرناکه و عدسیش عوض میشه|A pair from the hardware store ~ ابزارفروشی فقط جاییه که تو این یک ساعت میره|I could lend you a plain pair|«lend» یعنی قرض دادن. یک ساعته از روی نسخه‌ش می‌سازه.",
 "What does the woman want the man to do when he returns?|Test the glasses before he leaves|Wait a week and then call her ~ دقیقاً برعکس: «not a week later»|Pay for the pair that he borrowed ~ گفت «Nothing. Just bring them back»|Have his eyes measured once more ~ همین الان اندازه گرفت|walk up and down the stairs a few times|باید همونجا امتحان کنه و از پله بالا پایین بره."])]),

dict(id="h3", title="Renting a storage unit", intro="You will hear a conversation between a man and a woman at a storage company. The man needs a place to keep some things.", A="af_nova", B="am_eric", an="Agent", bn="Customer", secs=[
("""A: Hi, come on in. Is it for yourself, or for a business?
B: A bit of both, I suppose. I repair guitars. I used to do it in my garage, but we're turning that into a suite for my mother-in-law, so everything's got to go by the thirtieth.
A: That's a week from tomorrow!
B: Don't remind me. I called two other places, and the first one was full. The second one had room, but they told me flat out, no working on the premises. Storage only.
A: I'll save you some time, then. We're the same. It's an insurance thing. You can come and go as you please, but you can't set up a workshop.
B: No, no, that's all right. I've already found a bench to rent in a shared studio downtown. It's just that there's no space there for anything else. I've got about thirty instruments, plus the wood.
A: Thirty! And are they worth much?
B: Some of them are worth less than the cases. But there are three or four that I'd cry over. And most of them aren't mine. They belong to customers, which is what keeps me up at night.
A: I can imagine. So it's not so much the size that matters. How do you feel about temperature?
B: Now you're asking the right question. Wood hates change. It can be cool, it can be warm, but it can't be both in the same week.""",
["Why does the man have to move his things?|A relative is going to use the space.|His garage is too small for thirty guitars ~ گاراژ کوچیک نبود، کاربریش عوض میشه|His landlord does not allow repairs ~ «no working on the premises» حرف یه انباری دیگه بود|He has rented a studio downtown ~ استودیو رو به خاطر همین اسباب‌کشی گرفته، نه برعکس|we're turning that into a suite for my mother-in-law|گاراژ میشه سوئیت مادرزنش. «relative» جایگزین «mother-in-law» شده.",
 "What does the man say about the rule against working there?|It is not a problem for him.|It is the reason he left another place ~ اونجا اصلاً اجاره نکرده بود|It is different from the other company's ~ خانم گفت «We're the same»|It is unfair to small businesses ~ همچین حرفی نزد|I've already found a bench to rent in a shared studio|جای کار داره و فقط انبار می‌خواد. «that's all right» یعنی مشکلی نیست.",
 "What worries the man the most?|Being responsible for other people's property|Paying too much for the insurance ~ بیمه دلیل ممنوعیت کار بود|Losing the wood that he collected ~ چوب داره، ولی نگرانی اصلیش این نبود|Finding enough time to finish all of his repairs ~ زمان محدود مال اسباب‌کشیه|which is what keeps me up at night|«keeps me up at night» یعنی نگرانم می‌کنه: گیتارها مال مشتری‌هاست."]),
("""A: So, a regular unit won't do. They're fine for furniture, but they get to about thirty-five degrees in August. What you'd want is one of our climate-controlled ones, upstairs.
B: I had a feeling you'd say that. And I have a feeling I know what comes next.
A: It's not as bad as you think. A five by ten is a hundred and thirty-nine a month. The regular one, the same size, is ninety-five.
B: And is a five by ten big enough? They have to stand up. I can't stack them.
A: Let me think. With shelves, you'd get two rows. I'd say it would be snug, but it would work. The next one up is eight by ten, at one ninety-nine.
B: Hm. My wife and I agreed on one fifty, tops.
A: Then start with the smaller one. If it doesn't work, you can move across the hall, and I'd only charge you the difference. What people do wrong is the opposite. They rent a big one, half fill it, and then they can't be bothered to change.
B: That sounds like me and my gym membership. Okay, and what about getting in? I sometimes finish late.
A: The gate's open from six until eleven. The elevator, though, shuts off at nine.
B: So after nine, I'm carrying guitars up the stairs.
A: Or down them, which is worse. I'd plan around it if I were you.""",
["How much will the man most likely pay each month?|$139|$95 ~ قیمت انبار معمولی که به درد چوب نمی‌خوره|$199 ~ قیمت اندازه بزرگ‌تر، بالاتر از بودجه|$150 ~ این سقف بودجه‌شونه، نه قیمت|A five by ten is a hundred and thirty-nine a month|انبار با دمای کنترل‌شده، اندازه کوچیک: ۱۳۹. چهار عدد شنیدی و باید بفهمی هر کدوم مال چیه.",
 "What mistake does the woman say people often make?|Paying for space they do not use|Choosing a unit that is too small ~ گفت مشکل برعکسه: «the opposite»|Moving across the hall too often ~ این پیشنهاد خودش بود|Forgetting to cancel their membership ~ باشگاه شوخی مرد بود|They rent a big one, half fill it|انبار بزرگ می‌گیرن، نصفش خالی می‌مونه و دیگه عوضش نمی‌کنن.",
 "What does the woman advise the man to do?|Move his guitars before nine o'clock|Leave the building by eleven ~ یازده وقت بسته شدن دره، ولی توصیه‌ش درباره آسانسور بود|Use the stairs to go down only ~ گفت پایین اومدن حتی بدتره|Arrive when the gate opens at six ~ شش فقط ساعت باز شدنه|I'd plan around it if I were you|آسانسور ساعت نه خاموش میشه. «plan around it» یعنی کارت رو با اون تنظیم کن."]),
("""B: All right, I'm nearly sold. What do I have to sign?
A: It's month to month. You pay the first month today, and a lock is fifteen dollars, unless you've got your own.
B: I've got a good one. What about insurance? I've got a policy for the business, but it only covers the address on the form.
A: Then call them, and have this address added. I could sell you ours, but it has a limit of two thousand dollars, and it doesn't cover musical instruments. I'd be taking your money for nothing.
B: I appreciate you telling me that. The last place tried to sell it to me twice.
A: Well, you'd only come back and shout at me. Now, when do you want to start? There's a promotion from the first of the month. Half price for the first two months.
B: The first? But I have to be out by the thirtieth.
A: I know, and I hate to mention it. It's one day.
B: One day. I could leave them in my living room for a night. My wife would have something to say.
A: Seventy dollars a month, for two months. You could take her out for dinner.
B: That's not a bad argument. Can you hold the unit for me?
A: I can hold it with a deposit of twenty, and that comes off your first bill. But it's the last one upstairs, so I wouldn't think about it for too long.
B: I'm not thinking. Here's my card. And then I'd better go home and be very, very nice to somebody.""",
["What does the woman say about her company's insurance?|It would be of no use to him.|It would cover up to $2,000 of guitars ~ سقف دو هزار هست، ولی ساز رو اصلاً پوشش نمیده|It must be bought with the unit ~ گفت بیمه خودت رو صدا کن|It is cheaper than his own policy ~ مقایسه قیمت نکرد|I'd be taking your money for nothing|سازها رو پوشش نمیده. نصف اول جمله (دو هزار دلار) تله‌ست.",
 "What does the man decide to do?|Keep the instruments at home overnight|Start renting on the thirtieth ~ اگه سی‌ام شروع کنه تخفیف رو از دست میده|Ask his wife before he pays ~ کارت رو همونجا داد|Think about the offer for a few days ~ گفت «I'm not thinking»|I could leave them in my living room for a night|برای تخفیف از اول ماه شروع می‌کنه، پس یک شب گیتارها تو پذیرایی می‌مونن."])]),

dict(id="h4", title="The dry cleaner", intro="You will hear a conversation between a woman and a man at a dry cleaner's. The man has come to collect a suit.", A="af_bella", B="am_fenrir", an="Owner", bn="Customer", secs=[
("""A: Hello again. It's Mr. Farrell, isn't it? You were in on Monday.
B: That's right. I dropped off a suit, and I got a text this morning saying it was ready. I rushed over on my lunch break.
A: One navy suit. Here you are.
B: Thanks. Um. This isn't mine.
A: No? It's got your ticket on it. Six oh eight.
B: I can see that. But mine's navy with a very thin stripe, and this one's plain. And I'd love to think I could still get into these trousers, but those days are gone.
A: Oh, dear. Let me see the label. No, you're right. This is a thirty-two. What size are you?
B: On a good day, thirty-six.
A: So the tickets have been switched. It must have happened at the plant. We don't do the cleaning here, you see. Everything goes out in the evening, and comes back two days later.
B: So somebody else has my suit.
A: Either that, or it's still on the rack in the back under his number. That's what I'm hoping. Is there any rush on it?
B: Well, I'm giving a speech at my brother's wedding on Saturday. I'm not wearing it to the wedding itself, I've rented something for that. But there's a dinner the night before, and my mother picked out that suit.
A: Friday, then. And today's Wednesday. All right. Don't panic.""",
["How does the man know the suit is not his?|By its pattern and its size|By the number on the ticket ~ شماره بلیت درست بود، مشکل همینه|By its colour ~ هر دو سرمه‌ای‌ان|By the label with another name ~ برچسب سایز رو نشون می‌داد، نه اسم|mine's navy with a very thin stripe|کت خودش راه‌راه نازک داره و شلوار هم کوچیکه. رنگ یکیه، پس «colour» تله‌ست.",
 "What does the woman think has happened?|Two orders were mixed up elsewhere.|She gave him the wrong ticket on Monday ~ گفت «at the plant»، نه تو مغازه|Another customer ruined his suit ~ حرفی از خراب شدن نبود|The suit has not been cleaned yet ~ پیامک آماده شدن اومده|the tickets have been switched. It must have happened at the plant|بلیت‌ها تو کارگاه جابه‌جا شدن. «elsewhere» همون «at the plant» هست.",
 "When does the man need the suit?|On Friday evening|On Saturday, for the wedding ~ برای خود عروسی لباس اجاره کرده|On Saturday, for his speech ~ سخنرانی روز عروسیه و اونجا لباس اجاره‌ای می‌پوشه|On Wednesday, at lunch ~ امروز چهارشنبه‌ست|there's a dinner the night before|شام شب قبل از شنبه، یعنی جمعه. باید خودت حساب کنی."]),
("""A: Well, it isn't on the rack. But I've found the other ticket. Six eighty. Six oh eight, six eighty. You can see how somebody did it.
B: I can, but that doesn't get me my suit back. Who's six eighty?
A: I can't give you his name, but he's a regular. He comes in every other week. And according to this, he collected his order yesterday, at closing time. My son was at the counter.
B: And he didn't notice that he had the wrong suit?
A: People don't look. They hang it up in the bag, and they find out three weeks later, on the way to a funeral.
B: That's reassuring.
A: Sorry. I'll call him now. No answer. I'll leave a message. Hello, this is Irene, at Bright's. Could you please check your blue suit, and give me a call as soon as you get this? It's rather urgent.
B: What if he's away on a trip, and he's packed it?
A: Then he'll have a surprise, won't he? The trousers would fall right off him. No, I don't think so. He told me he works from home. I'd say we'll hear from him by tonight.
B: I wish I had your confidence.
A: I've been doing this for thirty years, Mr. Farrell. I've lost gloves, and I once lost a wedding dress for a whole afternoon. But I've never not found something.""",
["What explains the mistake?|Two numbers looked alike.|The woman's son misread a name ~ پسرش پشت پیشخون بود، ولی اشتباه از شماره‌ها بود|Two customers have the same suit ~ یکی راه‌راه بود، یکی ساده|A regular customer came too early ~ مشتری دائمی دیروز آخر وقت اومد|Six oh eight, six eighty|۶۰۸ و ۶۸۰ شبیه همن. دقیقاً از اون تله‌های شنیداری عددی.",
 "How does the man feel when he says \"That's reassuring\"?|Worried|Comforted ~ معنی ظاهری کلمه همینه، ولی با کنایه گفت|Amused ~ شوخی نمی‌کنه، نگرانه|Grateful ~ کمکی نگرفته که قدردان باشه|That's reassuring|کنایه‌ست (sarcasm): خانم گفت مردم سه هفته بعد می‌فهمن، پس خیالش اصلاً راحت نشد.",
 "Why does the woman doubt that the other customer is travelling?|He does his job at home.|He would have packed another suit ~ حرف بسته‌بندی حدس مرد بود|He was in the store this morning ~ دیروز آخر وقت اومده بود|He always answers his phone ~ الان جواب نداد|He told me he works from home|از خونه کار می‌کنه، پس احتمالاً سفر نیست."]),
("""A: Now, let's have a plan in case I'm wrong. How would you feel about borrowing one? I've got a rack of suits that people never came back for. After a year, I'm allowed to give them away.
B: That's very generous, but my mother would spot it from across the street. She's got a thing about that stripe.
A: Mothers do. All right, then. If I haven't got it by noon tomorrow, I'll drive over to his house myself. It's only in Eastwood.
B: You'd do that?
A: It's my mistake, not yours. And I won't charge you for the cleaning, either way.
B: That's good of you. But I can't get away again tomorrow. I've already used up my lunch hour, and I've got clients all day.
A: Where's your office?
B: On Granger Street, above the bank. But I'm out of there by four thirty, and you're open until six, so I could swing by on my way home.
A: Do that. Then if there's still a problem, we've got all of Friday. And leave me your cell number. The one on the ticket is a land line.
B: That's my parents' place. I really should change that. If you'd called it, you'd have got my mother.
A: Then it's a good thing I sent a text to... Hang on. If that's a land line, how did you get a text?
B: It must have come from the first time I was here. You've got two of me in your computer.
A: Well, that's one more mystery solved. At this rate, I'll find your suit before dinner.""",
["Why does the man refuse the woman's first offer?|His mother would notice the difference.|He does not want an old suit ~ مدل قدیمی بودن رو بهانه نکرد|He has already rented one ~ برای عروسی اجاره کرده، ولی این دلیل رو نگفت|The suits have not been cleaned for a year ~ گفته شد کسی دنبالشون نیومده|my mother would spot it from across the street|«spot» یعنی متوجه شدن. مادرش روی اون راه‌راه حساسه.",
 "What will the man do tomorrow?|Stop by the shop after work|Meet the woman during his lunch hour ~ ناهارش رو امروز استفاده کرد، فردا وقت نداره|Drive with her to Eastwood ~ خودش تنها میره، اون هم فقط اگه لازم بشه|Wait for a call at his parents' house ~ شماره خونه پدر و مادرش اشتباهی ثبت شده بود|I could swing by on my way home|«swing by» یعنی سر زدن. چهار و نیم تعطیل میشه و مغازه تا شش بازه."])]),

dict(id="h5", title="The cooking class", intro="You will hear a conversation between a man and a woman at a cooking school. The woman wants to book a class.", A="am_liam", B="af_sarah", an="Coordinator", bn="Customer", secs=[
("""A: Hi. Welcome to the Copper Pot. Are you here for the bread workshop?
B: It smells like I should be! No, I wanted to ask about booking something for a group. It's a goodbye party for a woman I work with. She's been at our clinic for twenty-six years.
A: Oh, that's a lovely idea. How many of you?
B: That's where it gets complicated. There are fourteen of us in the office, but two are on holiday, and somebody has to answer the phones. So, eleven. Plus her husband, who doesn't know yet.
A: So twelve. That's exactly our limit for the big kitchen. And had you thought about a date?
B: Her last day's Friday the twenty-first. Everybody assumed we'd do it that evening, but it turns out her kids have already planned something. So we were thinking of the Thursday.
A: The twentieth. Let me look. We've got our pasta course on Thursdays, all through the month. I could do the Wednesday, or the following Monday.
B: By Monday, she'll be on a plane to New Zealand. She's going to see her grandson.
A: Wednesday, then?
B: I think it'll have to be. It's our late night at the clinic, though. We don't lock up until seven.
A: That's not a problem. We can start as late as seven thirty. After that, the neighbours get grumpy about the dishwasher.""",
["What is the purpose of the event?|To honour a co-worker who is leaving|To celebrate the clinic's twenty-sixth year ~ ۲۶ سال سابقه همکاره، نه عمر کلینیک|To welcome a new grandchild ~ نوه‌ای تو نیوزیلند داره که میره ببینتش|To surprise a woman's husband ~ شوهرش خبر نداره، ولی مهمونی برای اون نیست|It's a goodbye party for a woman I work with|مهمونی خداحافظی همکاره. «co-worker who is leaving» همون معنی رو میده.",
 "Why can't the party be on Friday?|The guest of honour has other plans.|The school offers a pasta course then ~ کلاس پاستا پنجشنبه‌هاست|She is flying to New Zealand that day ~ گفت تا دوشنبه تو هواپیماست|The clinic stays open late that night ~ شبی که دیر می‌بندن چهارشنبه‌ست|her kids have already planned something|بچه‌هاش جمعه برنامه دارن. هر گزینه غلط دلیل یه روز دیگه‌ست.",
 "What day do the speakers settle on?|Wednesday|Thursday ~ اول می‌خواست، ولی کلاس پاستاست|Friday ~ بچه‌های همکارش برنامه دارن|Monday ~ اون موقع مسافره|I think it'll have to be|پنج روز مطرح شد و همه رد شد جز چهارشنبه. «I think it'll have to be» یعنی همون باشه."]),
("""B: So what would we actually do? I should warn you, some of us can cook, and one of us set fire to a microwave.
A: Ha! We get all kinds. For groups, there are three choices. There's sushi, there's Thai, and there's what we call the market dinner, where you make three courses from whatever's fresh.
B: She loves Thai food. But a couple of the staff can't take any heat at all.
A: You can control that, to a point. We put the chilies in at the end.
B: Hm. And the sushi?
A: It's our most popular one, but to be honest, I'd steer you away from it. It's fussy, and everybody goes quiet and stares at their own rice. For a party, you want people talking.
B: That's a good point. What about the market dinner?
A: That one's done in teams, so your microwave person can chop the parsley. It's a bit more, though. It's eighty-five a head, and the other two are seventy.
B: We've been collecting money for a month, and we've got nine hundred.
A: So, twelve people. That's a little over for the market dinner, and well under for the Thai.
B: How much over?
A: A hundred and twenty. But hold on. Is the lady herself paying?
B: Of course not. Oh, I see. No, we still have to pay for her.
A: You don't, actually. With ten or more, one person's free.
B: Then we're nearly there. I'll put in the last bit myself. Let's do the teams.""",
["Why does the man advise against sushi?|It does not suit a social event.|It is not very popular ~ گفت «our most popular one»|It takes longer than the others ~ گفت پر جزئیاته، نه طولانی‌تر|It costs more than they have ~ هفتاد دلاره، از همه ارزون‌تر کنار تایلندی|For a party, you want people talking|همه ساکت سرشون تو کار خودشونه. «steer you away» یعنی منصرف کردن.",
 "Which event does the woman choose?|The market dinner|The Thai dinner ~ همکارش دوست داره، ولی چند نفر تند نمی‌تونن بخورن|The sushi class ~ مرد خودش منصرفش کرد|The bread workshop ~ کارگاهی که اول مرد فکر کرد برای اون اومده|Let's do the teams|اسمش رو نگفت، گفت «the teams». فقط market dinner تیمی بود.",
 "What does the man point out about the price?|One guest does not have to pay.|The group has more than enough money ~ برای تایلندی کافیه، برای این نه|The cost is lower for ten people ~ ده نفر شرط رایگان شدن یک نفره|The woman must pay the difference herself ~ خودش داوطلب شد|With ten or more, one person's free|با ده نفر به بالا یکی مجانیه: ۱۱ × ۸۵ = ۹۳۵."]),
("""A: Great choice. Now, I do need to know about allergies. You can tell me later, as long as it's a week ahead.
B: I can tell you now. There's one person who can't have shellfish, and I'm vegetarian. But don't change the whole menu for me. I'm happy with the vegetables.
A: We'd make you something proper. What about drinks? You're welcome to bring your own wine. We charge a flat fee of thirty dollars for the glasses.
B: I'd forgotten about that. Some of us will be driving. Let me ask around before I say yes.
A: No rush. You can even decide that night. The thing I can't leave until later is the deposit. It's two hundred, and without it, I can't block off the kitchen.
B: Is that refundable?
A: Up to seven days before. After that, we'd move it to another date, but you wouldn't get it back.
B: All right. Can I pay by cheque? The money's in an account at the clinic, and I'm not the one with the card.
A: A cheque's fine, but then I'd need it by Friday. I've had another call about that same evening.
B: Then I won't risk it. I'll use my own card, and pay myself back.
A: Perfect. Oh, and I meant to ask. Does she know about it?
B: She thinks we're taking her for a burger. So if you have to call, please, call my cell, not the clinic. She's the one who picks up the phone.
A: Got it. If a lady answers, I'm selling windows.""",
["What must the woman do today?|Pay to reserve the kitchen|Decide whether to bring wine ~ تا همون شب وقت داره|Send a list of allergies ~ تا یک هفته قبل وقت بود و همین الان هم گفت|Get a cheque from the clinic ~ به خاطر ریسک، از چک منصرف شد|The thing I can't leave until later is the deposit|بیعانه رو نمیشه عقب انداخت، پس با کارت خودش میده.",
 "Why should the man not call the clinic?|It could spoil the surprise.|The clinic closes before seven ~ هفت ساعت بسته شدنه، ربطی به تماس نداره|Nobody there answers the phone ~ برعکس، خود همکار جواب میده|The staff are not allowed personal calls ~ همچین چیزی گفته نشد|She's the one who picks up the phone|خود همکاری که سورپرایزه تلفن رو جواب میده."])]),
]
