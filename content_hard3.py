# Same format as content_hard1.py
SETS = [
dict(id="h11", title="A leaking ceiling", intro="You will hear a conversation between a woman and a man in a hardware store. The man has a problem at home.", A="af_nova", B="am_michael", an="Employee", bn="Customer", secs=[
("""A: Hi there. You've got the look of someone with a problem.
B: Is it that obvious? I need paint. There's a brown stain on my bathroom ceiling, about the size of a dinner plate, and I've got people coming on Saturday.
A: I can sell you paint. But can I ask what's causing it?
B: Well, that's the thing. I figured it was the roof, so I had a fellow go up there last week. He couldn't find anything. He charged me eighty dollars to tell me that my roof's in beautiful shape.
A: Is there a bathroom above that one?
B: No, it's the top floor. There's only the attic.
A: And does it get worse when it rains?
B: You know, I'd have said yes. But it hasn't rained in ten days, and this morning, it was wet again.
A: Then I don't think it's the roof, either. Do you have a fan in that bathroom?
B: I put one in at Christmas. I was quite proud of it. It took me a whole weekend.
A: And where does the air go?
B: What do you mean, where does it go? It goes up.
A: Up into the attic?
B: Oh. It's supposed to go outside, isn't it?
A: It is. You've been sending all that steam into a cold attic for months. It hits the wood, turns back into water, and drips down onto your ceiling. You haven't got a leak. You've got weather.""",
["Why did the man come to the store?|To cover up a mark before guests arrive|To complain about a fan he bought there ~ فن رو خودش نصب کرده، شکایتی نداره|To find someone to repair his roof ~ قبلاً یکی رفته بالا و سقف سالم بوده|To buy new plates for a dinner on Saturday ~ «dinner plate» فقط اندازه لکه رو میگه|There's a brown stain on my bathroom ceiling|رنگ می‌خواد که لکه رو قبل از اومدن مهمون‌ها بپوشونه.",
 "What does the man imply about the roofer?|His visit was a waste of money.|He did a beautiful job on the roof ~ «beautiful shape» وضع سقفه، کاری انجام نداد|He should come back when it rains ~ گفته نشد|He caused the stain on the ceiling ~ لکه از قبل بود|He charged me eighty dollars to tell me|با کنایه میگه ۸۰ دلار گرفت که بگه سقفت خیلی هم خوبه.",
 "What is the real cause of the problem?|Moist air is trapped above the room.|Rain is getting in through the attic ~ ده روزه بارون نیومده و باز خیس بوده|The pipes in the attic are leaking ~ گفت «You haven't got a leak»|The weather has been colder than usual ~ «weather» شوخیه، یعنی بخار تو اتاقک|You've been sending all that steam into a cold attic|بخار حموم به جای بیرون میره زیر شیروونی و آب میشه."]),
("""B: I feel like an idiot. So what do I do? Take the fan out?
A: No, the fan's fine. It just needs somewhere to blow. You run a hose from the top of the fan to the outside of the house.
B: Through the roof? I'm not cutting a hole in the one thing that works.
A: You don't have to. Most people go out through the side wall. It's a ten-centimetre hole, and there's a cover with a little flap, so the birds don't move in.
B: And is that something I can do, or do I need somebody?
A: You put in a fan. You're most of the way there. The only awkward bit is lying on your stomach in the attic. You want the kind of hose that's already wrapped, by the way. If you buy the plain one, the steam will turn to water inside the hose, and you'll be right back here.
B: Wrapped. Okay. How much is that?
A: It's thirty-eight for three metres. The plain one's fourteen, and I can see you looking at it.
B: I was only looking.
A: How far is the fan from the wall?
B: Two metres, maybe. Two and a half.
A: Then one's enough. Keep it as straight as you can, and don't leave any extra lying around in loops. Water collects in the low spots.
B: And the drill? I haven't got anything that'll make a hole that size.
A: You can rent one from us. It's twenty-two for half a day. Don't buy it. You'll use it once, and then you'll trip over it for the rest of your life.""",
["Where will the hose most likely go?|Through a wall of the house|Through the roof ~ نمی‌خواد سقف سالم رو سوراخ کنه|Down into the bathroom ~ از بالای فن به بیرون میره|Around the inside of the attic ~ گفت حلقه نکن، صاف باشه|Most people go out through the side wall|از دیوار کناری، با درپوشی که پرنده نیاد تو.",
 "Why does the woman recommend the more expensive hose?|It will keep the problem from returning.|It is easier to bend around corners ~ گفت صاف بمونه|It is longer than the cheaper one ~ سه متر، تفاوت طول مطرح نشد|It comes with a cover for the birds ~ درپوش جداست|you'll be right back here|شلنگ ساده باعث میشه بخار دوباره آب بشه و برگردی همین‌جا.",
 "What does the woman say about the drill?|It is not worth owning one.|It is dangerous for beginners ~ گفت از پسش برمیای|It costs $22 to buy ~ ۲۲ دلار کرایه نصف روزه|It will take a whole day to use ~ نصف روز کرایه‌ست|Don't buy it. You'll use it once|یک بار لازم میشه، بعد فقط جا می‌گیره."]),
("""B: So that's the hose, the cover, and the drill. And I still need paint.
A: You do, but not today. If you paint it now, you'll seal the water in, and it'll bubble by Sunday. It has to be bone dry.
B: How long is that going to take? I've got fourteen people coming.
A: Once the hose is in, give it four or five days with the door open.
B: Today's Tuesday. That takes me past the party.
A: Then live with it for now. Honestly, who looks up in a bathroom?
B: You haven't met my sister. She'll be up there with a flashlight.
A: Then tell her the truth. Say that you found the problem, and you're letting it dry. That's more than most people can say.
B: I suppose it does sound better than it looks. And when I do paint it, do I just use ordinary white?
A: No, and I'm glad you asked. A water stain comes right through ordinary paint. You could put on six coats. You need one coat of this, from the blue can, and then your white on top.
B: I'd have been up there all night. All right, I'll take the blue one now, so I don't forget.
A: I'd leave it, to be honest. It's on sale from the first. It'll be nine dollars less, and you can't use it before then, anyway.
B: You're a terrible saleswoman. I came in here with two hundred dollars, and you won't let me spend it.
A: Come back in the spring. I'll sell you a barbecue.""",
["Why shouldn't the man paint the ceiling right away?|The surface is still damp.|The right paint is not in stock ~ رنگ هست، قوطی آبی|The paint would smell during the party ~ گفته نشد|The work would take six days ~ شش لایه گفت، نه شش روز|you'll seal the water in|آب زیر رنگ حبس میشه و باد می‌کنه.",
 "What will the man most likely buy today?|Only the things he needs for the fan|A can of special paint and some white ~ رنگ آبی از اول ماه حراج میشه|Nothing until the first of the month ~ شلنگ و درپوش رو الان لازم داره|A drill and a barbecue ~ مته کرایه‌ایه، باربیکیو شوخی|I'd leave it, to be honest|شلنگ و درپوش رو می‌خره و مته رو کرایه می‌کنه. رنگ بمونه برای بعد."])]),

dict(id="h12", title="The language school refund", intro="You will hear a conversation between a man and a woman at a language school. The woman wants to change her registration.", A="am_puck", B="af_sarah", an="Registrar", bn="Student", secs=[
("""A: Good morning. Are you here for the placement test?
B: I've already taken it. Twice, sort of. I'm in Spanish Level Three, on Wednesday nights, and I don't think I should be.
A: Is it too difficult?
B: It's the other way around. We spent the whole of last week on the weather. I lived in Chile for a year. I was married in Spanish.
A: Oh! Then how did you end up in Three?
B: I did the test online, late at night, and I didn't notice that there was a second page. So I got half of it right, because I only did half of it.
A: Ah. You wouldn't believe how often that happens. We've asked them to put an arrow at the bottom.
B: The teacher's wonderful, I want to say that. She's the one who told me to come and see you. She said I was making the others nervous.
A: That sounds like Lucia. All right, so you'd want Five, I imagine. Maybe Six.
B: I can talk all day. It's my writing that's terrible. I learned it all in kitchens and on buses. I couldn't write a letter to save my life.
A: That's useful to know. Five has a lot of writing in it. Six is mostly conversation. So the higher one would be easier for you, and it wouldn't do you any good.
B: Then I'll take the one that hurts.""",
["What is the woman's problem with her class?|She already knows the material.|She finds the lessons too hard ~ گفت «It's the other way around»|She does not get along with the teacher ~ گفت معلم عالیه|She cannot come on Wednesday nights ~ روز مشکلی نداره، سطح داره|It's the other way around|برعکسه: کلاس براش آسونه. یک سال تو شیلی زندگی کرده.",
 "Why was the woman placed in Level Three?|She did not complete the test.|She had forgotten most of her Spanish ~ برعکس، روان حرف می‌زنه|She guessed at half of the answers ~ نصفش رو درست زد چون فقط نصفش رو دید|She took the test for the wrong language ~ گفته نشد|I didn't notice that there was a second page|صفحه دوم رو ندید و فقط نصف امتحان رو داد.",
 "Why does the woman choose Level Five?|It will improve her weakest skill.|It is easier than Level Six ~ مرد گفت Six برای اون راحت‌تره|It has more conversation ~ مکالمه مال Six هست|It is taught by the same teacher ~ گفته نشد|I'll take the one that hurts|«the one that hurts» یعنی همونی که سخته: نوشتن."]),
("""A: Let's see. Level Five meets on Mondays at six, or on Saturdays at ten.
B: Mondays are out. I coach my daughter's volleyball team. Is there space on Saturday?
A: There is, but it began two weeks ago, so you'd be coming in late. And it's a longer class. It's three hours, instead of two.
B: So it costs more.
A: It's three hundred and forty. You paid two sixty for this one. But you've had two lessons, so I'd have to take off fifty-two for those.
B: Hold on. You'd charge me for lessons about the weather?
A: I know how it sounds. The rule is that after the first class, whatever you've attended is gone. If you'd come to me after one, it would have been free.
B: After one, I thought it might get harder!
A: Look, I can't change the rule, but there's a form for special cases. If Lucia writes that you were in the wrong level, my director signs it, and you'd only pay the difference.
B: So, eighty dollars. Would she do that?
A: Lucia? She'd do it in Spanish and English. The director's away until Monday, though.
B: And the next class is this Saturday. So I'd miss another one.
A: No, no. I'll put you in the class now, and we'll sort out the money afterwards. If he says no, which he won't, you'd owe us the fifty-two.
B: I'll take that chance.""",
["Why is the Saturday class more expensive?|Each lesson lasts longer.|It is at a higher level ~ منطقیه، ولی دلیل قیمت ساعت بیشتره|It began two weeks ago ~ دیر شروع کردن قیمت رو بالا نمی‌بره|It has fewer students ~ گفته نشد|It's three hours, instead of two|سه ساعت به جای دو ساعت.",
 "What annoys the woman?|Paying for classes that were no use to her|Having to miss her daughter's volleyball ~ برای همین دوشنبه رو رد کرد|Paying eighty dollars more ~ این رو راحت قبول کرد|Waiting for the director to come back ~ مرد همین الان ثبت‌نامش می‌کنه|You'd charge me for lessons about the weather?|لحن سؤالی یعنی اعتراض: ۵۲ دلار برای درس‌هایی که بلد بود.",
 "What does the man offer to do?|Register her before the form is signed|Change the rule for her ~ گفت «I can't change the rule»|Write a letter in Spanish ~ Lucia می‌نویسه|Give her the first class at no charge ~ فقط اگه بعد از جلسه اول میومد|I'll put you in the class now|اول ثبت‌نام، پول بعداً حل میشه."]),
("""A: Now, you'll need the book for Five. It's forty-five dollars. Did you write in the one that you've got?
B: I haven't even opened it. It's still in the plastic.
A: Then bring it back, and I'll swap it. You'd pay nothing.
B: Finally, a reward for not doing my homework.
A: Ha! There are two weeks to catch up on, by the way. The teacher's name is Andres. He gives a page of writing every week, and he hands it back covered in green ink.
B: Green?
A: He thinks red's unfriendly. It's just as many corrections. I'd email him before Saturday, and ask for the first two topics.
B: I'll do that tonight. What's the building? Is it the same as this one?
A: No, and that catches people. On weekends, this one's locked. You go across the courtyard, to the building with the clock. Third floor.
B: Clock, third floor. And is there parking?
A: Not on Saturdays. There's a farmers' market in the lot until two. I'd take the bus, or come early and walk from the hill.
B: Or buy some vegetables, and pretend I'm a customer.
A: You wouldn't be the first. Oh, before you go. Would you be interested in helping at our conversation evenings? It's once a month, and we'd take ten percent off your next course.
B: What would I have to do?
A: Just talk. In Spanish. To nervous people.
B: Nothing about the weather?
A: I can't promise that.
B: Oh, go on, then. Put me down. My husband will be thrilled that I'm talking to somebody else.""",
["What does the woman have to do with her old book?|Exchange it at no cost|Pay forty-five dollars for a new one ~ اگه توش ننوشته باشه رایگان عوض میشه|Give it to the new teacher ~ گفته نشد|Finish the homework in it ~ اصلاً بازش نکرده|bring it back, and I'll swap it|«swap» یعنی عوض کردن. هنوز تو پلاستیکه.",
 "What does the man warn the woman about?|The Saturday class is in another building.|The teacher is unfriendly to new students ~ جوهر سبز رو انتخاب کرده که مهربون‌تر باشه|The market closes the main street ~ فقط پارکینگ رو گرفته|The conversation evenings are difficult ~ فقط حرف زدنه|On weekends, this one's locked|آخر هفته این ساختمون بسته‌ست. باید بره ساختمون ساعت‌دار، طبقه سوم."])]),

dict(id="h13", title="A dead car battery", intro="You will hear a conversation between a woman and a man in an auto parts store. The man's car will not start.", A="af_bella", B="am_eric", an="Clerk", bn="Customer", secs=[
("""A: Hello. What can I get you?
B: A battery, I think. My car wouldn't start this morning. I got a jump from a neighbour, and I drove straight here.
A: And it started right up with the cables?
B: First try. It sounded perfect. But I didn't dare turn it off, so it's running outside, with my wife in it.
A: Smart. How old is the battery that's in there?
B: That's what's bugging me. I bought it here, not even two years ago. So either I got a bad one, or I'm doing something wrong.
A: Could be neither. Do you drive it much?
B: I used to. I've been working from home since the spring, so it sits there from one weekend to the next.
A: That'll do it. A short drive to the grocery store takes more out of a battery than it puts back. Was anything left on? A light, a phone charger?
B: I'd love to blame my son, but no. I checked.
A: Well, before you spend any money, let me test it. It takes two minutes, and it's free. If it's failing, it's under warranty for three years, and you'll walk out with a new one. If it's only low, you don't need a battery at all.
B: You could have just sold me one.
A: I could have. And you'd be back in six months with the same problem, and in a worse mood.""",
["Why does the man not turn off his engine?|He is afraid it will not start again.|His wife is cold in the car ~ زنش تو ماشینه، ولی دلیلش این نیست|The woman asked him to keep it running ~ گفت «Smart»، ولی خودش تصمیم گرفته بود|He expects to leave in two minutes ~ دو دقیقه زمان تسته|I didn't dare turn it off|«didn't dare» یعنی جرئت نکردم. می‌ترسه دیگه روشن نشه.",
 "What does the woman think is the likely reason for the problem?|The car is not driven enough.|The battery was faulty when he bought it ~ حدس خود مرد بود، زن گفت «Could be neither»|His son left a light on ~ چک کرده، چیزی روشن نبوده|The neighbour used the cables incorrectly ~ با کابل راحت روشن شد|it sits there from one weekend to the next|«That'll do it» یعنی همین باعثش شده: ماشین کل هفته پارکه.",
 "What does the woman say about replacing the battery?|It may not be necessary.|It should be done every two years ~ دو سال سن باتریه|It would solve the problem for good ~ برعکس، شش ماه دیگه برمی‌گرده|It is no longer covered by the warranty ~ سه سال گارانتی داره|If it's only low, you don't need a battery at all|اول تست، شاید فقط شارژش کم باشه."]),
("""A: Okay, it's not the battery. It's holding up fine. It's just been run down.
B: So I don't get a free one. My wife's going to be disappointed.
A: It needs a proper charge. You've got a couple of ways to go. You can drive it for an hour on the highway, and that'll bring it most of the way back. Or you can buy a charger, and plug it in overnight.
B: How much is a charger?
A: The basic one is fifty-five. That's fine for once in a while. But for somebody in your situation, I'd look at this little one. You leave it plugged in all week, and it keeps the battery topped up. It's seventy.
B: All week? It wouldn't burn the house down?
A: It shuts itself off when it's full. People use them on boats all winter. Do you have a garage?
B: I've got a carport. There's no outlet.
A: Oh. That's a problem. You can run a cord from the house for one night, but not all week. Not in the rain.
B: So that lets out the good one.
A: It does, unless you want to pay an electrician. What about the simplest thing? Take it out twice a week, for half an hour. Not around the block. Somewhere you can go eighty.
B: My mother-in-law's in Abbotsford. That's about half an hour.
A: Well, then. The car would love it.
B: The car would.""",
["What does the test show?|The battery only needs to be charged.|The battery is covered by the warranty ~ گارانتی فقط اگه خراب باشه|The battery will last six more months ~ گفته نشد|The battery is too small for the car ~ گفته نشد|It's just been run down|«run down» یعنی شارژش خالی شده، خراب نیست.",
 "Why won't the man buy the $70 charger?|He has nowhere suitable to plug it in.|He thinks it could start a fire at night ~ پرسید، ولی زن خیالش رو راحت کرد|He would only use it on a boat ~ قایق مثال بود|He prefers the cheaper one ~ مشکل قیمت نبود|There's no outlet|پارکینگش سایبونه و پریز نداره، سیم هم تو بارون نمیشه.",
 "What does the man imply when he says \"The car would\"?|He does not enjoy visiting his mother-in-law.|He agrees that the drive is a good idea ~ ظاهرش موافقته، ولی تأکید روی «car» کنایه‌ست|He thinks his car is too old for the trip ~ گفته نشد|He would prefer to go to Abbotsford by bus ~ گفته نشد|The car would.|تأکید روی car یعنی ماشین خوشش میاد، ولی خودم نه."]),
("""A: Now, for today. Don't drive home and park it. You'd be stuck again tomorrow. Go out on the highway for an hour.
B: I've got a dentist's appointment at eleven, and it's half past ten. It's in the opposite direction.
A: How far?
B: Twenty minutes, in traffic.
A: That won't be enough. You might get it started afterwards, and you might not.
B: And I'll have a frozen mouth, trying to explain it to somebody.
A: Here's a thought. I've got a booster pack. It's about the size of a brick, and you keep it in the trunk. If the car won't start, you clip it on, and off you go. You don't need another car, and you don't need a neighbour.
B: Now that sounds like something I'd use. How much?
A: They're normally ninety-five. I've got one here that somebody opened and returned. There's nothing wrong with it, but I can't sell it as new. I could let you have it for sixty.
B: What's the catch?
A: There's no box, and the instructions are in French.
B: My wife's from Quebec. Sold.
A: Then keep it charged. That's the one thing. It loses a bit every month, and I've had people pull it out after a year, and it's as dead as the car.
B: So now I've got two batteries to worry about.
A: Plug it in on the first of the month, when you pay your rent.
B: That's actually a good system. Okay, I'd better go. She's making faces at me through the window.""",
["Why does the woman suggest the booster pack?|He may have trouble leaving his appointment.|It charges the battery faster than driving ~ فقط برای روشن کردنه، نه شارژ کامل|He cannot find his cables ~ کابل مال همسایه بود|It would let him skip the highway for good ~ گفته نشد|You might get it started afterwards, and you might not|بیست دقیقه رانندگی کافی نیست و شاید بعد از دندون‌پزشکی روشن نشه.",
 "Why is the booster pack cheaper than usual?|It was returned by another customer.|It is an older model ~ گفته نشد|It has a small defect ~ گفت «There's nothing wrong with it»|It does not come with a charger ~ فقط جعبه نداره|somebody opened and returned|یکی بازش کرده و پس داده، پس نو حساب نمیشه."])]),

dict(id="h14", title="The band rehearsal", intro="You will hear a conversation between a man and a woman at a music rehearsal studio. The woman has a booking.", A="am_fenrir", B="af_kore", an="Studio manager", bn="Musician", secs=[
("""A: Evening. Are you with the brass band?
B: I'm afraid we're the other ones. Four of us. We've got Room B from seven to ten.
A: Hm. I've got the brass band in Room B from seven.
B: That can't be right. We've been in there every Tuesday since January.
A: I know you have. I recognize the drummer. But your booking ran out last week. It was for ten weeks, and that was the tenth.
B: Ten? I thought we'd paid for twelve.
A: Twelve was what you asked about. If I remember rightly, somebody was going to call back and confirm the last two.
B: That would be Simon. He plays bass, and he doesn't do phones.
A: Well, he didn't do this one.
B: Oh, this is awful timing. We've got a show on Friday, and it's the first time that we're playing the new songs. We're not ready. I mean, we're really not ready.
A: And the brass band's paid, so I can't very well throw them out. There are nineteen of them, anyway. I'd lose.
B: Is there nothing else? We'd play in the hallway.
A: You would, too. Let me look. Room D's empty, but it's empty for a reason. The heat's broken in there. It's about twelve degrees.
B: Is it dry?
A: It's dry. It's just miserable.
B: Miserable's fine. We're a folk group.""",
["Why can't the woman's group use Room B?|Their reservation has ended.|They arrived too late ~ سر وقت اومدن|They have not paid for the last ten weeks ~ برای ده هفته پول دادن و تموم شد|Their group is too large for it ~ نوزده نفره گروه دیگه‌ست، اینا چهار نفرن|your booking ran out last week|«ran out» یعنی تموم شد. ده هفته بود، نه دوازده.",
 "Who does the woman blame for the mistake?|A member of her own group|The man at the studio ~ مرد فقط گزارش داد|The leader of the brass band ~ اونا درست رزرو کردن|The drummer ~ مرد فقط شناختش|That would be Simon|Simon، نوازنده بیس، قرار بود زنگ بزنه و نزد.",
 "What does the woman suggest about Room D?|She is willing to put up with it.|She thinks it is too cold to play in ~ سرده، ولی قبولش کرد|She is worried that it is damp ~ پرسید، جواب این بود که خشکه|She would prefer to use the hallway ~ راهرو برای نشون دادن ناچاری بود|Miserable's fine|با شوخی میگه مشکلی نیست."]),
("""A: I've got a couple of electric heaters in the office. You can have those. But not with all your amplifiers going, or you'll blow the fuse.
B: We've only got one amp. The rest of it is just wood and strings. Oh, but that's the trouble, isn't it? The cold.
A: You're worried about the tuning.
B: The violin will go flat in ten minutes. And the cello isn't even mine. It's on loan from the college. If it cracks, I'll be paying for it until I'm sixty.
A: Then don't bring it in from the van until the room's warm. Give the heaters half an hour first.
B: That leaves us two and a half hours.
A: Nobody's in there after you. I lock up at eleven, so you could run over. I won't be looking at my watch.
B: You're an angel. And what do we owe you? It's forty-five an hour, usually.
A: That's for B. D's thirty at the best of times, and these aren't the best of times. Give me fifty for the night.
B: For the whole night? Are you sure?
A: I can't charge people to be cold. Just do me a favour. If you smell anything funny from those heaters, pull the plug. They're older than your drummer.
B: Everything's older than our drummer. Can we leave the van where it is?
A: You're blocking the tuba, I think. Move it around to the side.""",
["What concerns the woman the most about the cold?|Damage to an instrument she has borrowed|The effect of the cold on the players' hands ~ منطقیه، ولی گفته نشد|The sound of the amplifier ~ آمپلی‌فایر موضوع فیوز بود|Having to tune the violin again ~ گفت، ولی بدترش ویولن‌سله|If it cracks, I'll be paying for it until I'm sixty|ویولن‌سل مال کالجه و اگه ترک بخوره باید پولش رو بده.",
 "How does the man make up for the lost time?|By allowing them to stay late|By letting them start without paying ~ پنجاه دلار می‌گیره|By warming the room before they came ~ هنوز سرده|By giving them his own watch ~ اصطلاحه: به ساعتم نگاه نمی‌کنم|I won't be looking at my watch|تا یازده می‌تونن بمونن و سخت نمی‌گیره.",
 "How much will the group pay tonight?|$50|$45 ~ ساعتی اتاق B|$30 ~ ساعتی اتاق D در حالت عادی|$90 ~ سه ساعت اتاق D میشد نود، ولی تخفیف داد|Give me fifty for the night|پنجاه برای کل شب."]),
("""A: Now, what about the next few weeks? Do you want to go on with Tuesdays?
B: I'd like to. But I'm guessing that the brass band is there to stay.
A: Until the end of June. They're getting ready for a parade. I could give you Room B on Thursdays.
B: Thursday's no good for our singer. She teaches a night class. What about Sundays?
A: Sundays, I've got the afternoon. One to four.
B: Hm. Simon's got his kids on Sundays. Mind you, Simon's the reason that we're standing here. He can bring them.
A: Ha! There's a room upstairs with a table and some crayons. They'd be fine.
B: Then let's say Sunday. Starting this week?
A: This Sunday I'm closed. It's the fourteenth, and my mother's turning ninety. The one after.
B: Happy birthday to her. So, the twenty-first. And this time, can we do it properly? I'll pay for twelve weeks, and I'll put my own number on it.
A: Not Simon's.
B: Never again Simon's. Is there a discount if I do it all at once?
A: Over ten weeks, the last one's free. You'd have had that before, if somebody had called.
B: Please don't tell me things like that. I've got to play music with him in half an hour.
A: Then I'll keep quiet. There you go, that's your receipt. And good luck on Friday. Where is it?
B: It's at the Anchor. You should come. We'll be the ones who are shivering.""",
["Why do they not choose Thursday?|One of the members has to work.|The room is used by the brass band ~ گروه برنجی سه‌شنبه‌هاست|Simon has to look after his children ~ مال یکشنبه‌ست، و قبول کردن|The man will be at a birthday party ~ تولد یکشنبه چهاردهمه|She teaches a night class|خواننده‌شون پنجشنبه‌ها درس میده.",
 "What does the woman learn about the previous booking?|Her group missed out on a free session.|Her group paid too much for Room B ~ قیمت درست بود|Her group was given the wrong receipt ~ گفته نشد|Her group used the room for twelve weeks ~ ده هفته بود|You'd have had that before, if somebody had called|بالای ده هفته، آخری مجانیه. اگه Simon زنگ زده بود، گرفته بودن."])]),

dict(id="h15", title="The wrong wallpaper", intro="You will hear a conversation between a woman and a man in a decorating shop. The man bought some wallpaper there.", A="af_aoede", B="am_adam", an="Assistant", bn="Customer", secs=[
("""A: Hi. Can I help you, or are you happy browsing?
B: I'm not browsing, I'm hiding. My wife's at home, holding up a strip of wallpaper, and I've run out.
A: Oh, no! How much more do you need?
B: One roll. Half a roll, really. I bought eight. The lady said eight would do it, and I measured everything three times.
A: Did you tell her about the pattern?
B: What about it?
A: Which one is it?
B: It's got herons on it. Big ones.
A: Ah. That's the thing. With a big pattern, you've got to line up the birds from one strip to the next, so you throw away a piece every time. It's not your measuring. You'd need about ten.
B: I wish somebody had mentioned that. We've been cutting the heads off herons since Saturday, and I thought we were just bad at it.
A: Everyone thinks that. Now, before I get you another one, I need to know the number on the label. Not the pattern number, the other one. The batch.
B: I threw out the labels. Is it important?
A: The blue isn't always exactly the same. If you put a different batch beside it, you'll see a line down the wall. And if you see it, you'll never see anything else.""",
["What does the man need?|More of the same wallpaper|A different pattern of wallpaper ~ می‌خواد همون رو ادامه بده|Help with putting up the wallpaper ~ زنش کمک می‌کنه|His money back for eight rolls ~ پس نمیده|I've run out|«run out» یعنی تموم کردم. یک رول دیگه می‌خواد.",
 "Why did the man run short?|Some paper is lost when matching the design.|He measured the walls incorrectly ~ زن گفت «It's not your measuring»|He made mistakes when cutting it ~ خودش فکر می‌کرد بد بریده، ولی طبیعیه|He was sold fewer rolls than he ordered ~ هشت تا خرید و هشت تا گرفت|you throw away a piece every time|برای جور شدن طرح پرنده‌ها هر بار یه تیکه دور ریخته میشه.",
 "Why does the woman ask about the batch number?|To be certain the colours will match|To check the price that he paid ~ گفته نشد|To find out who sold it to him ~ گفته نشد|To see if the pattern is still made ~ شماره طرح جداست|The blue isn't always exactly the same|آبی هر سری کمی فرق داره و خط روی دیوار می‌افته."]),
("""B: Can't you look it up? I paid by card, about two weeks ago. The seventh, or the eighth.
A: I can see the sale, but it only gives me the pattern. Is there anything written on the back of the paper itself?
B: I don't know. It's on the wall.
A: All of it?
B: Well, there's what my wife's holding.
A: Could you call her?
B: I could, but she's got both her hands full. Hang on, I've got a photo that I took to show my brother. Can you make that out?
A: Let me zoom in. No, that's the front. Lovely birds, though. Is that your ceiling? It's not straight, is it?
B: Nothing's straight. The house is from 1920. That's another reason that we ran out.
A: Okay. Let me think. We got a delivery on the third, and nothing since. So if you bought it on the seventh, it has to have come from that one. And I put two rolls aside in the back, because the wrapping was torn.
B: You're joking.
A: Don't get excited yet. I need to see if they're still there. Yes! Here they are. Batch forty-one. I can't swear to it, but I'd be very surprised if it wasn't the same.
B: I could kiss that torn wrapping. How much?
A: They're sixty-two each. But since I can't sell them as perfect, let's say forty.
B: I'll take them both. I don't trust that ceiling.""",
["Why can't the woman see the number on the man's photo?|The photo shows the wrong side.|The photo is too blurry ~ زوم کرد و پرنده‌ها رو دید|The photo was taken by his brother ~ برای نشون دادن به برادرش گرفته بود|The photo shows only the ceiling ~ سقف هم معلومه، ولی مشکل این نبود|No, that's the front|شماره پشت کاغذه و عکس از روئه.",
 "How does the woman work out which batch the man has?|By comparing two dates|By phoning the man's wife ~ پیشنهاد داد، ولی دستش بند بود|By reading it on his receipt ~ فروش فقط شماره طرح رو نشون میده|By looking at the torn wrapping ~ بسته‌بندی پاره دلیل کنار گذاشتنه|We got a delivery on the third, and nothing since|بار سوم رسیده و بعدش چیزی نیومده، خرید هم هفتم بوده.",
 "Why does the man buy both rolls?|He wants to be safe.|They are cheaper as a pair ~ هر کدوم چهل|His brother wants one ~ گفته نشد|He plans to cover the ceiling ~ سقف کجه، نمی‌خواد کاغذش کنه|I don't trust that ceiling|سقف کجه و شاید بیشتر لازم بشه."]),
("""A: Now, can I give you some advice? Don't put the new one right in the middle of the wall. Use it behind the door, or in a corner. Then if there is a tiny difference, nobody will ever know.
B: That's brilliant. But the gap's over the fireplace. It's the first thing you see.
A: Then take a strip down from the corner, and move it.
B: It's glued!
A: When did you put up that corner?
B: This morning. About nine.
A: It's a quarter to twelve. If you hurry, it'll still slide off. That paste takes about four hours to set. After that, you'd tear it.
B: Four hours. So I've got until one. And I'm twenty-five minutes away.
A: You'd better call her now, hands or no hands. Tell her to wet the edges with a sponge. Warm water, not hot.
B: Warm, not hot. And then we put the good strip over the fireplace, and the new one in the corner.
A: Exactly. And buy yourself ten more minutes. Close the curtains. If the sun's on that wall, it'll dry faster.
B: I don't suppose that you do house calls.
A: Not since 2015. A couple got into such a fight over a border of sunflowers that I had to drive the husband home.
B: Ha! We're not there yet. But she did say that if I came back without a roll, I shouldn't come back.
A: Then you're coming back a hero. With two.""",
["What does the woman suggest the man do with the new roll?|Use it where it will not be noticed|Use it above the fireplace ~ اونجا جای خالیه، ولی جلوی چشمه|Keep it in case there is more damage ~ رول رو لازم داره|Let it dry for four hours ~ چهار ساعت زمان خشک شدن چسبه|Use it behind the door, or in a corner|یه نوار خوب از گوشه میره بالای شومینه و رول جدید میره گوشه.",
 "Why does the man need to hurry?|The glue will soon be too dry.|The shop closes at noon ~ ساعت یک ربع به دوازدهه، ولی حرف بسته شدن نشد|His wife is about to leave ~ گفته نشد|The sun will damage the colours ~ آفتاب فقط خشک شدن رو سریع‌تر می‌کنه|That paste takes about four hours to set|از نه صبح تا یک. بعدش کاغذ پاره میشه."])]),
]
