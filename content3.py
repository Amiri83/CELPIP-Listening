# Same format as content.py
SETS = [
dict(id="s17", title="The cat next door", intro="You will hear a conversation between a man and a woman at an animal shelter. The man has found a cat.", A="af_aoede", B="am_michael", an="Shelter worker", bn="Visitor", secs=[
("""A: Hi there. Oh, who's this in the box?
B: I don't know her name. She's been sitting on my back step for five days. I think she's lost.
A: She's lovely. Has she got a collar?
B: No. And I asked at all the houses on my street. Nobody knows her.
A: She looks healthy, though. She's clean, and she's not thin.
B: Well, that might be my fault. I've been giving her tuna.
A: Ha! Then she isn't lost, she's on holiday. Okay, the first thing we do is check for a chip. It's a tiny thing under the skin, with a number that tells us who the owner is.
B: I've heard of those. Does every cat have one?
A: I wish. Maybe half of the ones we see. Hold her still for a second. There, did you hear that beep? She's got one.
B: Oh, great! So we can call the owner.
A: Let me look up the number. Hmm. It was registered in 2019, in Winnipeg.
B: Winnipeg? That's two thousand kilometres from here!
A: I don't think she walked. Somebody probably moved here, and forgot to update the address.""",
["Why has the man come to the shelter?|To get help with a cat he found|To choose a cat to take home|To report that his cat is missing|To give away his own cat|I think she's lost|گربه پنج روزه پشت در خونه‌شه و فکر می‌کنه گم شده.",
 "Why does the cat look healthy?|The man has been feeding her.|She belongs to a neighbour.|She has just seen a vet.|She has been in the shelter.|I've been giving her tuna|خودش بهش تن ماهی داده.",
 "What does the woman think about the Winnipeg address?|It is out of date.|It belongs to another cat.|It was typed incorrectly.|It proves the cat walked far.|forgot to update the address|احتمالاً صاحبش اسباب‌کشی کرده و آدرس رو عوض نکرده."]),
("""B: Is there a phone number, at least?
A: There is, but it's not in service any more. I just tried it. There's an email address, too, so I'll write to them now.
B: And what happens to her while we wait?
A: Normally, she'd stay here. We keep a found cat for seven days, and if nobody comes, she can be adopted.
B: Seven days in a cage? She's used to sleeping on my porch in the sun.
A: They're not bad cages, but I know what you mean. And we're really full this week. We've got nineteen kittens.
B: Could I just take her home again?
A: You could, actually. We call it fostering. You'd sign a form, and we'd give you some food. You'd just have to promise to bring her in if the owner turns up.
B: Of course. There's only one thing. I've got a dog.
A: What's he like with cats?
B: He's twelve, and he's half blind. I don't think he's noticed her yet.
A: Ha! Even so, I'd keep them in separate rooms for the first few days. Start with a closed door, and let them smell each other underneath it.""",
["What does the shelter usually do with a found cat?|Keep it for a week|Send it to another city|Give it away the same day|Return it to where it was found|We keep a found cat for seven days|هفت روز نگه می‌دارن، بعد قابل واگذاریه.",
 "Why would it be useful for the man to take the cat?|The shelter has very little space.|The cat needs special food.|The cat is afraid of kittens.|The shelter closes at noon.|we're really full this week|این هفته ۱۹ تا بچه‌گربه دارن و جا نیست.",
 "What does the man suggest about his dog?|He would not be a problem.|He is often aggressive.|He is afraid of strangers.|He has lived with cats before.|I don't think he's noticed her yet|سگش پیر و نیمه‌بیناست و اصلاً متوجه گربه نشده، پس خطری نداره."]),
("""A: Okay, I've sent the email. Oh! That was fast. Somebody's already answered.
B: You're kidding. What does it say?
A: It's from a woman called Beth. She did move here from Winnipeg, two years ago. The cat's name is Pickles. And she's been missing since the thirtieth of August.
B: That's three weeks! She must have been worried sick.
A: She says she put up posters all over the place, but she lives in East Hill. That's on the other side of the river.
B: How on earth did she get across the river?
A: Cats sometimes climb into cars, or delivery trucks. We'll never know.
B: Can Beth come and get her now?
A: She's at work until six, and we close at five. So she could come tomorrow at ten. Or, if you don't mind, I could give her your phone number, and she could pick Pickles up from your place tonight.
B: Yes, do that. I'd like to meet her. Though I have to admit, I'm a bit sad. I was getting used to having a cat.
A: Well, I did mention the nineteen kittens, didn't I?
B: You did. Let me talk to the dog first.""",
["When will the owner most likely get her cat back?|This evening|Tomorrow at ten|Before five o'clock|In seven days|she could pick Pickles up from your place tonight|مرد گفت «Yes, do that»، پس صاحبش امشب از خونه اون می‌بردش.",
 "What does the man imply at the end?|He may adopt a kitten.|He wants to keep Pickles.|He does not like cats.|He will buy another dog.|Let me talk to the dog first|به شوخی میگه با سگم مشورت کنم، یعنی شاید بچه‌گربه بگیره."])]),

dict(id="s18", title="Picking up a prescription", intro="You will hear a conversation between a woman and a man at a pharmacy. The woman wants to collect some medicine.", A="am_eric", B="af_nicole", an="Pharmacist", bn="Customer", secs=[
("""A: Good afternoon. Picking up or dropping off?
B: Picking up. It's for my father, George Whitman. The doctor's office was going to send it over this morning.
A: Whitman. W, H, I. Hmm. I've got nothing for a George Whitman today. When did he see the doctor?
B: Yesterday at three. It was a different doctor, though. His own is away until the end of the month.
A: Do you know which medicine it was for?
B: It's a cream, for a rash on his arm. It's not an emergency, but it's itchy, and he's complaining a lot. If you knew my father, you'd understand why I want to get this done.
A: Ha! I've met him. He tells me jokes. Okay, let me check whether it was sent to our other store. We've got one on Bay Street.
B: Oh, that's possible. He used to live near there, until he moved in with me in the spring.
A: That's it, then. Here it is. It went to Bay Street at nine forty this morning. His old pharmacy is still in the doctor's computer.
B: Oh, for goodness' sake. I told them about that at the front desk.""",
["Why can't the woman get the medicine right away?|It was sent to another store.|The doctor forgot to order it.|It has already been picked up.|The pharmacy has run out of it.|It went to Bay Street|نسخه به شعبه Bay Street رفته، چون آدرس قدیمی تو سیستم دکتر مونده.",
 "What does the woman suggest about her father?|He is hard to live with when he is unwell.|He often forgets his medicine.|He does not trust doctors.|He is too sick to leave the house.|he's complaining a lot|زیاد غر می‌زنه و می‌خواد زودتر تموم بشه. حالش اورژانسی نیست.",
 "What changed in the spring?|The father moved to the woman's home.|The father got a new doctor.|The pharmacy moved to Bay Street.|The woman changed her job.|until he moved in with me in the spring|بهار اومده با دخترش زندگی کنه."]),
("""B: So do I have to go all the way to Bay Street? I took the bus here.
A: No, no. I can move it over to us. It just takes a phone call. The problem is, this particular cream is one we have to mix ourselves, and I don't have everything I need today.
B: When would you have it?
A: My delivery comes tomorrow morning, so it would be ready by about two in the afternoon.
B: And at Bay Street?
A: Let me ask them. Hi, it's Raj, at Main. Have you done the Whitman cream yet? Oh, you have? Perfect. Thanks. It's sitting on their counter, ready to go.
B: So it's either a trip across town now, or wait until tomorrow.
A: There's a third way. One of our drivers goes between the two stores every evening. He could bring it here at about six, or he could take it straight to your house.
B: Does that cost anything?
A: It's free for anyone over sixty-five.
B: My father's eighty-one. He'll be thrilled. He loves getting something for free.
A: Then let me make sure we've got the new address.""",
["Why can't the man prepare the cream today?|He is missing some of the ingredients.|He is too busy with other orders.|He does not know how to mix it.|He needs to speak to the doctor.|I don't have everything I need today|کرم باید ترکیب بشه و مواد لازمش فردا میاد.",
 "Why is the delivery free?|The father is a senior.|The store made a mistake.|The woman lives close by.|The order is a large one.|It's free for anyone over sixty-five|برای بالای ۶۵ سال مجانیه و پدرش ۸۱ سالشه.",
 "What will most likely happen this evening?|A driver will bring the cream to the house.|The woman will travel to Bay Street.|The man will mix the cream.|The father will come to the store.|he could take it straight to your house|آدرس جدید رو می‌گیره، پس ارسال به خونه رو انتخاب کردن."]),
("""A: So it's three eighteen Linden Avenue, unit two. And should he ring the bell?
B: Yes, but tell him to be patient. It takes my father a while to get to the door, and he won't wear his hearing aid.
A: I'll put that on the note. Will you be there?
B: Not until eight. I've got a class tonight.
A: Then let me tell you how to use it, and you can pass it on. A thin layer, twice a day, morning and night. More is not better.
B: He'll want to use half the tube.
A: They always do. And he should wash his hands afterwards, and keep it away from his eyes.
B: Got it. For how long?
A: Up to two weeks. But if it isn't any better after five days, he should go back to the doctor.
B: Can he still take his other pills?
A: Yes, I checked those. There's no problem. But now that he lives with you, would you like us to move all of his prescriptions here? Then this won't happen again.
B: Yes, please! Do I need to sign anything?
A: I just need his permission. I'll give him a call this afternoon.
B: Good luck. You'll be there for half an hour. He's got a new joke about a parrot.""",
["What does the man say about using the cream?|A small amount is enough.|It should be used at bedtime only.|It cannot be used with other pills.|It works best after two weeks.|More is not better|لایه نازک، صبح و شب. زیاد زدن فایده نداره. با قرص‌های دیگه هم مشکلی نیست.",
 "Why will the man phone the father?|To ask if he can transfer his records|To explain how to use the cream|To find out what time he is home|To check his new address|I just need his permission|برای انتقال همه نسخه‌ها به این شعبه اجازه خود پدر لازمه."])]),

dict(id="s19", title="Tickets for a show", intro="You will hear a conversation between a man and a woman at a theatre box office. The man wants to change his tickets.", A="af_sarah", B="am_puck", an="Box office clerk", bn="Customer", secs=[
("""A: Hello. Are you here for tonight's show?
B: I wish I were. I have two tickets for tonight, but I can't use them. My wife's flight from Edmonton was cancelled because of the snow, and she won't be back until tomorrow evening.
A: Oh, what a shame. Is it a special occasion?
B: It's our anniversary. I bought them back in September. She doesn't even know about it. I told her we were going out for pizza.
A: So she has no idea what she's missing!
B: None. So I was hoping I could change them for another night.
A: Let me see the tickets. Row F, very nice. I'm afraid that normally, we can't exchange tickets on the day of the show. You have to do it at least forty-eight hours ahead.
B: I know. I read the back of the ticket. But I only found out an hour ago.
A: I understand. It's not like you could've planned for a snowstorm.
B: Is there anyone I could talk to? A manager, maybe?
A: You could, but she'd tell you the same thing. Let me think about this for a moment, though. There might be another way.""",
["Why can't the man use his tickets?|His wife is stuck in another city.|His wife does not like the theatre.|He bought them for the wrong date.|The show has been cancelled.|flight from Edmonton was cancelled because of the snow|پرواز همسرش کنسل شده، نه نمایش.",
 "What does the man's wife believe?|They were going to eat pizza.|They were going to see a show.|He forgot their anniversary.|He is meeting her in Edmonton.|I told her we were going out for pizza|برای سورپرایز بهش گفته بود میرن پیتزا بخورن.",
 "What rule does the woman explain?|Tickets must be changed two days ahead.|Tickets cannot be given to other people.|Only a manager can sell tickets.|Row F tickets cannot be changed.|at least forty-eight hours ahead|۴۸ ساعت یعنی دو روز. گزینه‌ها معمولاً عدد رو با بیان دیگه میگن."]),
("""A: Here's what I'm thinking. Tonight is sold out, and there's a waiting list. If I can sell your seats to someone on the list, I can give you a credit for the full price.
B: That would be fantastic. How likely is that?
A: There are eleven names on it, so I'd say very likely. But I can't promise. It opens at six thirty.
B: And with the credit, I could choose another night?
A: Yes. The show runs until the twenty-second. What works for you?
B: Any evening next week, except Wednesday. That's when I coach swimming.
A: Next week, let me see. Tuesday's gone. Thursday, I have two seats, but they're not together.
B: No, that's no good for an anniversary.
A: Friday, there are two together, but at the very back of the balcony. And Saturday afternoon, I have two in row D.
B: Row D! That's even better than the ones I had.
A: It is, but remember, it's the afternoon show, at two o'clock. Some people don't like that. It doesn't feel as special.
B: Actually, then we could have dinner afterwards. It might be even nicer.""",
["What will happen if the tickets are sold to someone else?|The man will receive a credit.|The man will get his cash back.|The man will pay a small fee.|The man will join a waiting list.|I can give you a credit for the full price|«credit» یعنی اعتبار برای خرید بعدی، نه پول نقد.",
 "Why doesn't the man want the Thursday seats?|They are not side by side.|They are at the back.|He is busy that evening.|They cost too much.|they're not together|پنجشنبه صندلی‌ها جدا از همن. ته بالکن مال جمعه‌ست.",
 "How does the man feel about the afternoon show?|He sees an advantage in it.|He thinks it is not special enough.|He is worried about being late.|He would prefer the balcony.|then we could have dinner afterwards|بعدش می‌تونن شام برن، پس براش بهتر هم هست."]),
("""A: So I'll hold the two seats in row D for you. But I can only keep them until eight o'clock tonight.
B: And you'll know about my old tickets before then?
A: Yes, by seven at the latest. Leave them here with me, and I'll give you a receipt.
B: Do I have to wait here?
A: No, I'll call you. Oh, there's one thing I forgot. Row D is a bit more expensive. You paid eighty-two each, and these are ninety-five.
B: So thirteen dollars more. Well, twenty-six for both. That's nothing, compared to losing the whole thing.
A: If they don't sell, though, you'd have to pay the full price for the new ones.
B: Hmm. A hundred and ninety. Then I might really have to take her for pizza.
A: Ha! I honestly don't think it'll come to that. People were calling all day about tonight.
B: Okay. Here are the tickets, and this is my number. You know, if nobody buys them, you should take them. Go and see the show.
A: That's very sweet, but I've seen it nine times. I could play all the parts myself.""",
["When will the woman know if the tickets have been sold?|By seven o'clock|By eight o'clock|At six thirty|Tomorrow afternoon|by seven at the latest|«at the latest» یعنی حداکثر تا ۷. صندلی‌های جدید تا ۸ نگه داشته میشن.",
 "How much extra will the man pay if his tickets are sold?|$26|$13|$82|$190|twenty-six for both|۱۳ دلار برای هر بلیت، دوتا میشه ۲۶. ۱۹۰ وقتیه که بلیت‌ها فروش نرن."])]),

dict(id="s20", title="Choosing a tent", intro="You will hear a conversation between a woman and a man in an outdoor equipment store. The woman is planning a camping trip.", A="am_liam", B="af_kore", an="Salesperson", bn="Customer", secs=[
("""A: Hi. Are you finding what you need?
B: I'm finding too much. I didn't know there were this many tents in the world.
A: It's a bit overwhelming, isn't it? Who's it for?
B: Me, my husband, and our two girls. They're seven and ten. We've never been camping before. Well, my husband went once, when he was a kid, and it rained the whole time.
A: So he's an expert.
B: That's what he says. A friend of mine offered to lend us her tent, but it only sleeps three.
A: And where are you going?
B: Golden Ears Park, on the long weekend in August. We've got a site for three nights.
A: Lucky you. Those sell out in minutes. Are you parking right beside the site, or do you have to walk in?
B: Right beside it. I made sure of that.
A: Good, then the weight doesn't matter. You can forget about this whole wall. These are for people who carry everything on their backs, and you'd be paying extra for something you don't need.
B: Oh, that helps. That's half the store gone already.""",
["Why can't the woman use her friend's tent?|It is not big enough.|It is not waterproof.|Her friend needs it in August.|It is too heavy to carry.|it only sleeps three|چهار نفرن و چادر دوستش سه‌نفره‌ست.",
 "Why does the man ask about parking?|To find out if the tent must be light|To give directions to the park|To suggest a different campsite|To see how big their car is|then the weight doesn't matter|اگه ماشین کنار چادر باشه، وزن چادر مهم نیست.",
 "What does the man say about the tents on the wall?|They cost more because they are light.|They are only for one person.|They are all sold out.|They are made for bad weather.|you'd be paying extra for something you don't need|سبکن و گرون‌تر، برای کوله‌گردها. اون لازمشون نداره."]),
("""A: Now, there are four of you, but don't buy a four-person tent.
B: No? Why not?
A: Because they measure it with everybody lying like sardines, and no bags. For four people, I'd get one for six.
B: Good to know. So, this one? It's on sale for a hundred and sixty.
A: It's all right for the backyard. But look at the top cover. It only comes halfway down. If you get rain and wind together, the water comes in at the sides.
B: My husband's nightmare. What else is there?
A: This blue one. The cover goes right down to the ground. And there's a little room at the front where you can leave wet shoes. It's two hundred and eighty.
B: Hmm. That's a big difference. And if we hate camping, it'll just sit in the garage.
A: That's a fair point. You know, we also rent them out. This same model is forty-five dollars for a long weekend.
B: You rent tents? I had no idea.
A: Not many people do. And if you like it and you buy one within a month, we take the forty-five off the price.
B: Now that's clever. Then we can find out if we're camping people or not.""",
["Why does the man recommend a six-person tent?|Four-person tents are very tight.|The girls want a separate room.|It costs less than a smaller one.|It is easier to put up.|they measure it with everybody lying like sardines|«like sardines» یعنی چسبیده به هم. چادر چهارنفره برای چهار نفر خیلی تنگه.",
 "What is wrong with the tent that is on sale?|It would let in rain.|It is too small for the family.|It has a tear in the side.|It is too heavy to carry.|the water comes in at the sides|روکشش تا نصفه میاد و با باد و بارون آب میاد تو.",
 "What does the woman like about renting?|She can see whether the family enjoys camping.|She can get a larger tent.|She can keep it for a month.|She will not have to clean it.|find out if we're camping people or not|بدون خرج زیاد می‌فهمن کمپینگ رو دوست دارن یا نه."]),
("""A: The long weekend is popular, so I'd reserve it now. I've only got two left for those dates.
B: Yes, let's do that. When would I pick it up?
A: Any time on the Thursday, and it's due back on Tuesday by noon.
B: Tuesday by noon. I'm at work, but my husband can bring it. What if it's still wet?
A: Just tell us. We'll hang it up to dry. Please don't leave it rolled up, though, because it starts to smell.
B: Okay. And how hard is it to put up?
A: About fifteen minutes, once you've done it before. The first time, more like an hour, and possibly an argument.
B: Ha! That sounds about right.
A: So here's my advice. Pick it up early on Thursday, and practise in your yard. You don't want to be reading the instructions in the dark.
B: Good idea. The girls would love that. They'd probably want to sleep in it that same night.
A: Then you'll know if anything's missing. Now, have you got sleeping bags?
B: We're borrowing those. But I do need something to sleep on. The ground's a bit hard for me.
A: Right this way. This is where you'll thank me.""",
["What does the man suggest the woman do before the trip?|Put up the tent at home|Read about the park online|Wash the tent carefully|Leave early on Thursday|practise in your yard|تو حیاط تمرین کنن که شب تو تاریکی گیر نیفتن.",
 "What will the speakers probably look at next?|Sleeping pads|Sleeping bags|Rain jackets|Camping stoves|I do need something to sleep on|کیسه‌خواب رو قرض می‌گیرن. چیزی می‌خواد که روش بخوابه، یعنی زیرانداز."])]),

dict(id="s21", title="A missed appointment", intro="You will hear a conversation between a man and a woman at a dental office. The man has arrived for an appointment.", A="af_jessica", B="am_fenrir", an="Receptionist", bn="Patient", secs=[
("""A: Good morning. Can I have your name, please?
B: It's Colin Marsh. I'm here for my ten fifteen with Dr. Yee.
A: Marsh. Hmm. I'm not seeing you on today's list. Let me look. Oh. Your appointment was yesterday, at ten fifteen.
B: Yesterday? No, it can't have been. I wrote it down. Thursday the seventeenth.
A: Today is Thursday, but it's the eighteenth.
B: Is it? Oh, no. So I wrote down the right number and the wrong day.
A: It happens more than you'd think. We did send you a text on Tuesday.
B: I changed my number in the spring. I guess I never told you.
A: That explains it. We tried to call yesterday, too, and a very confused lady answered.
B: How embarrassing. The thing is, I really do need to see someone. I've lost part of a filling, and it hurts whenever I drink something cold.
A: Ouch. When did that happen?
B: On the weekend. I was eating popcorn. It isn't terrible, but I'm flying to Mexico on Monday for a week, and I don't want to be looking for a dentist on a beach.""",
["What mistake did the man make?|He came on the wrong day.|He came at the wrong time.|He came to the wrong office.|He forgot to bring his card.|Your appointment was yesterday|وقتش دیروز، هفدهم بوده. ساعت رو درست اومده.",
 "Why didn't the man receive the reminder?|He has a new phone number.|He never reads his messages.|The office forgot to send it.|His phone was turned off.|I changed my number in the spring|بهار شماره‌ش رو عوض کرده و به مطب خبر نداده.",
 "Why does the man want to be seen soon?|He is about to travel.|He is in terrible pain.|He starts a new job on Monday.|He has not eaten for days.|I'm flying to Mexico on Monday|دوشنبه میره مکزیک. خودش گفت درد خیلی شدید نیست."]),
("""A: Okay, let's see what we can find. Dr. Yee is full today and tomorrow. She doesn't work on weekends.
B: What about another dentist? I don't mind who does it.
A: Dr. Brandt is here, but he only sees children.
B: I'll sit in a small chair.
A: Ha! I'd love to see that. No, wait. There is something tomorrow. Someone cancelled at eight in the morning, but it's only for twenty minutes. That isn't long enough for a filling.
B: Could she do something temporary?
A: That's what I was wondering. Let me ask her. One moment. Okay, she says yes. She can put in a temporary filling, and it should hold for about a month.
B: Perfect. That gets me through Mexico.
A: You'd have to come back for the real one when you're home, though. And you should avoid chewing on that side.
B: So no popcorn on the plane.
A: No popcorn, no nuts, and nothing sticky.
B: That's fine. Will I be charged for yesterday? I know some places do that.
A: We usually charge fifty dollars for a missed appointment. But it's your first time, and you did show up, sort of. I'll let it go.""",
["Why can't the man get a regular filling tomorrow?|There is not enough time.|The dentist sees only children.|The dentist does not have the material.|It costs too much.|That isn't long enough for a filling|فقط ۲۰ دقیقه خالیه، برای پر کردن کامل کافی نیست.",
 "What does the man mean when he offers to sit in a small chair?|He is willing to see the children's dentist.|He wants a more comfortable seat.|He thinks the office is crowded.|He would like to bring his child.|I'll sit in a small chair|شوخیه: حاضره پیش دندون‌پزشک بچه‌ها هم بره.",
 "What does the woman decide about the fee?|The man will not have to pay it.|The man will pay fifty dollars.|The man will pay it next month.|The man will pay half of it.|I'll let it go|«let it go» یعنی ازش می‌گذرم، پول نمی‌گیرم."]),
("""A: So, tomorrow at eight. That's Friday the nineteenth. I'm going to write that on a card for you.
B: In big letters, please.
A: Huge letters. And let's fix your phone number.
B: It's six oh four, five five five, oh one four two.
A: Oh one four two. Great. Now, when do you get back from your trip?
B: On the first. But I'll be jet-lagged. Well, no, I won't, it's Mexico. But I'll have a mountain of work.
A: How about the following week, then? I have Wednesday the tenth, at three thirty.
B: That's a bit tricky. I pick up my son at three. Is there anything earlier in the day?
A: The same day, at eleven. It would take about forty-five minutes.
B: Eleven's great. I'll take a long lunch.
A: You might not feel like eating. Your mouth will be frozen.
B: Good point. I'll eat before. So that's tomorrow at eight, and the tenth at eleven.
A: You've got it. I'll send you a text for both. To the right person this time.
B: And say sorry to that lady for me, if she ever picks up again.""",
["When is the man's second appointment?|At 11:00 on the 10th|At 3:30 on the 10th|At 8:00 on the 19th|At 3:00 on the 1st|the tenth at eleven|۳:۳۰ رو رد کرد، چون ساعت ۳ دنبال پسرش میره. وقت دوم دهم ساعت ۱۱ هست.",
 "Why does the woman mention lunch?|The man will not be able to eat easily.|The office closes in the middle of the day.|The appointment will take several hours.|The man should not eat beforehand.|Your mouth will be frozen|دهنش بی‌حس میشه و غذا خوردن سخته. «frozen» اینجا یعنی بی‌حس."])]),

dict(id="s22", title="A new winter coat", intro="You will hear a conversation between a woman and a man in a clothing store. The woman wants to return something.", A="am_onyx", B="af_bella", an="Clerk", bn="Customer", secs=[
("""A: Hi there. How can I help?
B: I'd like to return this coat, please. It was a gift from my mother-in-law.
A: Sure. Is there something wrong with it?
B: No, it's a beautiful coat. It's just huge on me. I think she bought the size I was when I was pregnant.
A: Ha! Well, better too big than too small, I suppose. Do you have a receipt?
B: I've got a gift receipt. It doesn't show the price.
A: That's all right. I can scan it. So this was bought on December the fifth, at our store in Victoria.
B: Yes, that's where she lives. Does it matter that it's a different store?
A: Not at all. The only thing is, with a gift receipt, I can't give you cash. I can give you a store credit, or you can exchange it.
B: An exchange would be ideal. I actually need a coat. My old one has a broken zipper, and I've been holding it shut with one hand since November.
A: Oh, that's no way to spend a winter. What size are you looking for?
B: A small, I think. Maybe a medium, if I want to wear a sweater under it.""",
["Why is the woman returning the coat?|It is the wrong size.|It has a broken zipper.|It is not her style.|It was too expensive.|It's just huge on me|برای خودش خیلی بزرگه. زیپ خراب مال پالتوی قدیمیشه.",
 "Who bought the coat?|A member of her family|The woman herself|A friend from work|A neighbour in Victoria|It was a gift from my mother-in-law|مادرشوهرش خریده.",
 "What can the woman NOT get with her receipt?|Cash|A store credit|A different size|A different coat|I can't give you cash|با رسید هدیه پول نقد نمیدن، فقط اعتبار یا تعویض."]),
("""A: Let me see. This one comes in black, navy, and red. In a small, I only have black. And there are no mediums left at all.
B: Oh, that's a pity. I loved the red. It's the reason I didn't just stay home and keep wearing the old one.
A: I can check the other stores. Okay, there's a medium in red in Kelowna. They could send it here in about five days.
B: And what if I want to try it on first?
A: You'd try it when it gets here. If it doesn't fit, I can still take it back.
B: Hmm. But then I'd be without a coat for another week. It's minus eight out there.
A: You could take the black one today.
B: I could, but I know myself. I'd be sorry every time I looked at it. My closet is all black already.
A: Well, how about this? It's a different style. It's a little longer, it's warmer, and it comes in a dark red. I have it in small and medium.
B: Oh, that is nice. Is it real down?
A: No, it's man-made, so you can wash it at home. The other one has to be dry-cleaned.
B: With a baby, that's a big plus. How much is it?""",
["What is the problem with the red coat in Kelowna?|It would take several days to arrive.|It is only available in small.|It cannot be returned.|It costs more than the first one.|They could send it here in about five days|پنج روز طول می‌کشه و بیرون منفی هشته.",
 "Why doesn't the woman want the black coat?|She owns many black clothes.|It is not warm enough.|It is too long for her.|It must be dry-cleaned.|My closet is all black already|کمدش پر از لباس مشکیه و دلش قرمز می‌خواد.",
 "Why does the woman mention her baby?|She likes that the coat is easy to clean.|She needs a coat for the baby.|She wants a coat with big pockets.|She is in a hurry to go home.|you can wash it at home|با بچه لباس زود کثیف میشه، پس شستن تو خونه مزیته."]),
("""A: It's a hundred and eighty-nine. The one you brought in was two hundred and twenty.
B: So it's cheaper. Do I get the difference back?
A: As a store credit, yes. Thirty-one dollars, and it never expires.
B: Okay, let me try it on. What do you think? This is the medium.
A: The shoulders look a bit wide. Lift your arms up. See, the sleeves should come down to here. I'd go with the small.
B: Even with a sweater?
A: I think so. Try it. There, that's much better.
B: You're right. I look like a person, and not a tent! I'll take it. I'm going to wear it out of the store.
A: I don't blame you. Let me cut the tags off. Do you want to use the thirty-one dollars today? We've got scarves and gloves at half price.
B: Not today. The baby's going to wake up any minute, and I'd like to be home before that. But maybe I'll buy something nice for my mother-in-law later on.
A: Does she know that you exchanged it?
B: Not yet. I'll send her a photo in the new one. She'll be happy as long as I'm warm.""",
["Which coat does the woman take?|A small, dark red coat|A medium, dark red coat|A small, black coat|A medium, bright red coat|I'd go with the small|اول مدیوم رو پوشید، ولی سرشونه‌هاش گشاد بود. اسمال زرشکی رو برداشت.",
 "Why doesn't the woman use her credit now?|She wants to get home quickly.|She does not need any gloves.|She has already spent it.|It is only good at another store.|I'd like to be home before that|بچه داره بیدار میشه و می‌خواد زود برسه خونه."])]),

dict(id="s23", title="Volunteering at the garden", intro="You will hear a conversation between a man and a woman at a community garden. The man would like to get a garden plot.", A="af_heart", B="am_echo", an="Coordinator", bn="Visitor", secs=[
("""A: Hello! Are you looking for someone?
B: I'm not sure. I'm hoping to rent a piece of this garden. I live in the building across the road, and I look down at it every day.
A: Oh, wonderful. I'm Ingrid. I look after the list. And I'm afraid there is a list.
B: How long is it?
A: At the moment, it's about two years.
B: Two years! For a few tomatoes?
A: I know. There are forty plots, and people don't give them up. One gentleman has had his since 1998.
B: I can't blame him. We moved here from a house with a big yard, and I miss it terribly. My wife says I've started talking to the plants on the balcony.
A: Do they answer?
B: Only the basil. The balcony faces north, you see, so nothing really grows there. I tried peppers last year. I got one, and it was the size of my thumb.
A: Oh dear. Well, put your name down, anyway. It costs nothing. And don't give up yet, because there are a couple of other things you could do in the meantime.""",
["What does the man want?|A place to grow vegetables|A house with a big yard|A job as a gardener|A plant for his balcony|I'm hoping to rent a piece of this garden|می‌خواد یه تکه از باغ اجاره کنه.",
 "Why is it hard to get a plot?|People keep them for a long time.|They cost too much to rent.|Only house owners can have one.|Many plots are being repaired.|people don't give them up|کسی زمینش رو ول نمی‌کنه، یکی از ۱۹۹۸ داره.",
 "What is the problem with the man's balcony?|It does not get enough sun.|It is too small for plants.|It is too windy.|It is above a busy road.|The balcony faces north|رو به شماله، یعنی آفتاب نداره."]),
("""B: What sort of things?
A: Well, first, some people share. Mrs. Abbott over there is eighty-four. She's got a double plot, and it's become too much for her. She's looking for someone to do the heavy digging, and she'd give you half of the space.
B: That sounds perfect! What's the catch?
A: She likes things done her way. The last helper left after three weeks.
B: I worked for the government for thirty years. I'm used to that.
A: Ha! Then you'll get along just fine. The other thing is that we have six shared beds, along the back fence. Volunteers look after them, and everything that grows there goes to the food bank.
B: So you do the work, but you don't take anything home.
A: That's right. But if you volunteer for twenty hours in a season, you move up the list. You could have your own plot by next spring, instead of the year after.
B: Oh, now I see. And how much time does it take each week?
A: About two hours. We meet on Saturday mornings, at nine. There's coffee, and my sister's banana bread.""",
["What kind of help does Mrs. Abbott need?|Someone to do hard physical work|Someone to drive her to the garden|Someone to sell her vegetables|Someone to pay half of the rent|She's looking for someone to do the heavy digging|کندن زمین براش سنگینه و در عوض نصف زمینش رو میده.",
 "What does the woman suggest about Mrs. Abbott?|She can be difficult to work with.|She is about to give up gardening.|She prefers to work alone.|She used to work for the government.|She likes things done her way|می‌خواد همه چی به روش خودش باشه و کمک قبلی سه هفته‌ای رفت.",
 "What happens to the food from the shared beds?|It is given to people in need.|It is shared among the volunteers.|It is sold on Saturday mornings.|It is used to make banana bread.|everything that grows there goes to the food bank|«food bank» جاییه که به نیازمندها غذای مجانی میدن."]),
("""B: You know what? I'm retired. I've got plenty of time. Could I do both?
A: You could, but let me give you some advice. Start with Mrs. Abbott, and see how it goes. Some people sign up for everything in April, and by June, we never see them again.
B: You don't know me. When I start something, I finish it.
A: All right, I believe you. Then come this Saturday at nine for the shared beds, and I'll introduce you to her afterwards. She usually comes around eleven.
B: This Saturday. Oh, I'm at my granddaughter's soccer game until noon. Next week would be better.
A: Then why don't we go over and say hello right now? She's just having her tea.
B: Right now? I'm wearing my good shoes.
A: She won't put you to work today. Well, she might. I'd stay off the soft ground.
B: Is there anything I should know before we go over there?
A: Yes. Say something nice about her roses. And whatever you do, don't mention tulips.
B: What's wrong with tulips?
A: Nobody knows. We've all been too scared to ask.""",
["Why can't the man come this Saturday?|He has a family event.|He has a doctor's appointment.|He is going to a flower show.|He does not have the right shoes.|I'm at my granddaughter's soccer game until noon|تا ظهر مسابقه فوتبال نوه‌شه.",
 "What will the speakers do now?|Go to talk to Mrs. Abbott|Start digging in a shared bed|Plant some roses together|Have tea at the man's home|why don't we go over and say hello right now|همین الان میرن با خانم Abbott سلام کنن."])]),
]
