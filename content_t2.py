# Task 2: Daily Life Conversation. One recording of 1.5-2 minutes, 5 questions. The speakers know each other.
TASK = 2
SETS = [
dict(id="b1", title="The office move", intro="You will hear a conversation between a man and a woman who work in the same office.", A="af_heart", B="am_michael", an="Priya", bn="Grant", secs=[
("""A: Grant, have you seen the new seating plan? It came around this morning.
B: I saw that there was an email. I haven't been brave enough to open it.
A: Well, you've lost your window.
B: I figured. After eleven years. Where have they put me?
A: Beside the kitchen. But before you say anything, I'm right across from you, so at least we can suffer together.
B: Beside the kitchen! I'm on the phone half the day. Every time somebody makes popcorn, my clients are going to hear it.
A: That's more or less what I told Elaine. She said the plan isn't final until Friday, and that she'd listen to anybody with a good reason. She did not want to hear about windows, though. Apparently, she's had nine emails about windows.
B: So it has to be about the phone.
A: That's what I'd lead with. And there's that small room next to the copier that nobody's claimed. It used to be for storage. It's got no window, but it's got a door.
B: Huh. I'd never have thought of that. Would they give it to me, though? I'm not a manager.
A: You bring in more business than two of them put together. Ask. The worst she can say is no.
B: You know what it is? I don't really mind the kitchen. It's finding out by email. I sit ten steps from her office.
A: I know. I said that, too. I think she felt bad, actually. She's been walking around with a box of muffins all morning.
B: So that's what the muffins were for. I had two.
A: Then you're in a weak position. Listen, do you want me to come with you? I could say I need quiet as well.
B: Do you?
A: Not at all. I love that kitchen. I was going to ask for the desk closest to the fridge.
B: Then let me do this on my own. You'll only make me laugh. I'll catch her after lunch, before I lose my nerve.""",
["What is the main topic of the conversation?|A change that affects the man's workspace|A complaint from the man's clients ~ مشتری‌ها هنوز شکایتی نکردن، نگرانی آینده‌ست|A plan to fix up the office kitchen ~ آشپزخونه فقط محل میز جدیده|A meeting that will be held on Friday ~ جمعه مهلت نهایی شدن نقشه‌ست|have you seen the new seating plan|نقشه جدید نشستنه و میز مرد عوض شده.",
 "What does the woman suggest the man should mention to Elaine?|The effect of noise on his job|How many years he has had his window ~ گفت Elaine نمی‌خواد چیزی درباره پنجره بشنوه|The fact that others have complained ~ نه ایمیل درباره پنجره اومده، نه دلیل خوب|His wish to become a manager ~ گفت مدیر نیستم، نه اینکه می‌خوام بشم|That's what I'd lead with|«lead with» یعنی با این شروع کن: تماس تلفنی و سروصدا.",
 "What bothers the man the most?|The way he was given the news|Being placed beside the kitchen ~ خودش گفت «I don't really mind the kitchen»|Losing his view after eleven years ~ ناراحته، ولی گفت اصل موضوع چیز دیگه‌ایه|Being passed over for a private office ~ اون اتاق تازه پیشنهاد شد|It's finding out by email|«You know what it is?» یعنی اصل موضوع اینه: با ایمیل خبردار شدن.",
 "What does the woman imply about the muffins?|They were a kind of apology.|They were left over from a meeting ~ گفته نشد|They were meant for the managers ~ به همه می‌داد|They were made in the office kitchen ~ گفته نشد|I think she felt bad, actually|Elaine عذاب وجدان داشت، برای همین مافین پخش می‌کرد.",
 "Why does the man turn down the woman's offer?|He would not be able to stay serious.|He knows she wants the same room ~ اون میز کنار یخچال رو می‌خواد|He has decided not to speak to Elaine ~ بعد از ناهار باهاش حرف می‌زنه|He thinks she talks too much ~ همچین چیزی نگفت|You'll only make me laugh|می‌ترسه خنده‌ش بگیره، پس تنها میره."])]),

dict(id="b2", title="The hockey trip", intro="You will hear a conversation between a woman and a man who help to run a children's hockey team.", A="am_eric", B="af_bella", an="Doug", bn="Carla", secs=[
("""A: Carla, I've got the final numbers for Kelowna. Have you got a minute?
B: As long as it's good news. I just finished counting forty-one hockey sticks.
A: It's mixed. Sixteen of the eighteen kids are coming. The Hendry twins have a family thing. But we've got twenty-two parents, and I only booked nineteen rooms.
B: How did we end up with more parents than children?
A: Grandparents. Don't get me started. The hotel says they can find us two more rooms, but on a different floor, and they won't hold them past tomorrow.
B: So we're one short. Well, Tim and I could stay with his brother. He's ten minutes from the rink, and he's been after us to visit since they redid the basement.
A: Are you sure? You're the one with the first aid kit.
B: I'll hand it over to Sanjay. He's an actual nurse. I just happen to own a lot of bandages.
A: That would solve it. All right, the other thing is the bus. The company called, and they've raised the price. It's fuel, they say. It works out to about eleven dollars a family.
B: That's not so bad. I thought you were going to say fifty.
A: No, but I promised everybody in September that there wouldn't be any surprises. I feel like I'm going back on my word.
B: Doug, nobody's going to hold you to eleven dollars. Haven't we still got the money from the bottle drive?
A: I was saving that for new jerseys.
B: The old ones will survive another season. They smell, but they'll survive. Use it for the bus, and don't even mention it.
A: You don't think people should know?
B: Fine, put it in the newsletter, down at the bottom. My point is, don't send out a separate email. If you make it sound like a big deal, it'll become one.
A: That's fair. I'll do that tonight. Oh, and we leave at six, not seven. The coach wants them on the ice by noon.
B: Six in the morning. Now that, you should put at the top.""",
["What problem do the speakers have with the hotel?|There are not enough rooms for the group.|Some rooms cost more than expected ~ گرون شدن مال اتوبوسه|The hotel is too far from the rink ~ خونه برادر شوهرش ده دقیقه فاصله داره|The rooms were booked for the wrong day ~ گفته نشد|I only booked nineteen rooms|۲۲ والد و ۱۹ اتاق. دو تا اضافه پیدا شد، یکی هنوز کمه.",
 "How does the woman help with this problem?|By arranging to sleep somewhere else|By calling the hotel about another floor ~ هتل خودش پیشنهاد داد|By asking Sanjay to give up his room ~ Sanjay فقط جعبه کمک‌های اولیه رو می‌گیره|By sharing a room with a grandparent ~ پدربزرگ‌ها دلیل شلوغی‌ان|Tim and I could stay with his brother|خودش و شوهرش پیش برادر شوهر می‌مونن.",
 "Why is the man upset about the bus price?|He had told people that costs would not change.|He thinks eleven dollars is far too much ~ خودش هم گفت «No»، مبلغ زیاد نیست|He does not believe the company's reason ~ «they say» گفت، ولی ناراحتیش از قولشه|He has already spent the bottle drive money ~ هنوز نگه داشته بود|I feel like I'm going back on my word|«going back on my word» یعنی زیر قول زدن.",
 "What does the woman suggest the man do with the news about the price?|Mention it briefly with other information|Keep it completely secret ~ اول گفت نگو، ولی بعد کوتاه اومد: بذار تو خبرنامه|Send an email to every family ~ دقیقاً گفت ایمیل جدا نفرست|Put it at the beginning of the newsletter ~ بالای خبرنامه مال ساعت حرکته، نه قیمت|put it in the newsletter, down at the bottom|نظرش رو عوض کرد: تو خبرنامه، پایین صفحه.",
 "What does the woman think parents will care about most?|The early departure|The change of buses ~ اتوبوس عوض نشده|The condition of the jerseys ~ گفت یه فصل دیگه دووم میارن|The coach's plans for the ice ~ دلیل زود رفتنه، نه نگرانی والدین|Now that, you should put at the top|ساعت شش صبح! این رو باید بالای خبرنامه بذاره."])]),

dict(id="b3", title="A weekend plan", intro="You will hear a conversation between a husband and a wife.", A="af_nova", B="am_puck", an="Renee", bn="Marcus", secs=[
("""A: Marcus, what are we doing about Saturday? Your cousin's just texted me again.
B: I thought we'd said yes.
A: You said yes. I said, let's see. There's the barbecue at his place at four, but I've also got my mother coming in on the two fifteen train.
B: On Saturday? I had her down for Sunday.
A: She changed it. I told you on Tuesday, while you were watching the game.
B: Ah. That's on me, then. Well, couldn't she come along? They've met her. She and Aunt Josie got on like a house on fire.
A: That was before Josie sold her the car.
B: Right. I'd forgotten about the car.
A: Mom hasn't. No, I don't want to put her through that. And she'll be tired. She's getting up at five to make the connection.
B: So we skip it?
A: I didn't say that. I know you've hardly seen Neil since he got back. Why don't you go, and I'll get her settled in, and make something simple? Take the kids with you. She'd love an hour of peace and quiet, and honestly, so would I.
B: You're sure? I don't want it to look as if I'm avoiding your mother.
A: You can make it up to her on Sunday. She wants to see the gardens, and I can't face that hill with my knee.
B: Deal. I like the gardens. What do I bring?
A: Neil said just ourselves, but nobody means that. There's a lemon cake in the freezer. Take it out on Friday night, or it'll be a brick.
B: And what do I say if Josie asks where you are?
A: Tell her the truth. My mother's visiting.
B: She'll want to come over and say hello!
A: Then tell her that I've got a cold.
B: So, not the truth.
A: It's true that I'll have one if she turns up.""",
["What did the man get wrong?|The day his mother-in-law is arriving|The time that the barbecue starts ~ ساعت چهار درست گفته شد|The number of people his cousin invited ~ گفته نشد|The station where the train will stop ~ فقط ساعت قطار گفته شد|I had her down for Sunday|فکر می‌کرد یکشنبه میاد، ولی عوض شده به شنبه.",
 "Why does the woman not want to bring her mother to the barbecue?|There is a problem between her and a relative.|She has never met the man's family ~ گفت «They've met her»|She does not enjoy being around children ~ یک ساعت آرامش می‌خواد، ولی دلیل اصلی این نیست|She must catch another train at five ~ پنج صبح بیدار میشه که به قطار برسه|That was before Josie sold her the car|Josie بهش یه ماشین فروخته که ظاهراً بد بوده. اولش با هم خوب بودن، بعد خراب شد.",
 "What do the speakers decide about Saturday?|The man will go without his wife.|The whole family will stay at home ~ مرد پرسید «So we skip it?»، ولی قبول نشد|The woman will go after her mother is settled ~ خودش خونه می‌مونه|The man will go alone, without the children ~ گفت بچه‌ها رو هم ببر|Why don't you go, and I'll get her settled in|مرد با بچه‌ها میره، زن پیش مادرش می‌مونه.",
 "What will the man do on Sunday?|Take his mother-in-law on an outing|Visit his cousin once more ~ دیدن پسرعمو شنبه‌ست|Drive his mother-in-law to the station ~ گفته نشد|Look after his wife's knee ~ زانوش دلیل نرفتن خودشه|She wants to see the gardens|زن به خاطر زانوش نمی‌تونه، پس مرد مادرش رو می‌بره باغ.",
 "What does the woman imply about Aunt Josie?|She would come over without being invited.|She has been ill recently ~ سرماخوردگی بهانه خود زنه|She will be offended if they do not bring a cake ~ کیک لیمویی برای Neil هست|She always tells the truth ~ «the truth» درباره بهانه بود|I'll have one if she turns up|«turns up» یعنی سر و کله‌ش پیدا بشه. شوخی می‌کنه که از دیدنش مریض میشه."])]),

dict(id="b4", title="The presentation", intro="You will hear a conversation between a man and a woman who are preparing a presentation together at work.", A="am_onyx", B="af_sarah", an="Kevin", bn="Lauren", secs=[
("""A: Okay, that was twenty-six minutes. They're giving us fifteen.
B: It didn't feel like twenty-six.
A: It never does to the person who's talking.
B: Ouch. Fair enough. So what goes?
A: I'd drop the history. Nobody needs to know what the website looked like in 2009.
B: But that's the funny part! It wakes them up. If you want to lose something, lose the survey. It's five slides of pie charts.
A: The survey's the reason they're listening to us, Lauren. It's the only bit with real numbers in it.
B: Then keep one chart. The one that says forty percent of people give up before they pay. That's the number that made me fall off my chair.
A: Just that one? Hm. And we could put the rest in the handout, in case somebody asks.
B: Somebody won't. But yes.
A: All right, I can live with that. And you keep one picture of the old site. One.
B: The orange one. Done. That gets us down to, what, eighteen?
A: About that. And if you don't tell the story about your uncle, we're there.
B: You timed my uncle?
A: Two minutes and ten seconds. It's a great story. It just isn't about the website.
B: I'll save him for the party. Now, what about questions? Helen always asks something impossible.
A: I've been thinking about that. She's going to want to know what it costs, and we haven't got a firm quote yet. I've called them twice.
B: Then let's say so. If we guess, she'll write it down, and we'll be hearing about it until Christmas.
A: You're right. I'd sooner look slow than look wrong. Can you be the one to say it, though? She likes you.
B: She likes my uncle.
A: Then I take it all back. Leave him in.
B: Ha! No, you've convinced me. Let's run it again, and this time, I'll hold the clock.""",
["What do the speakers need to do?|Make their talk shorter|Make their talk funnier ~ بخش خنده‌دار رو باید کم کنن|Collect more information ~ نظرسنجی قبلاً انجام شده|Redesign the company's website ~ موضوع ارائه سایته، نه کارشون الان|that was twenty-six minutes. They're giving us fifteen|۲۶ دقیقه شده و ۱۵ دقیقه وقت دارن.",
 "What do they agree to do with the survey?|Show a small part of it|Take it out completely ~ پیشنهاد اول زن بود، مرد مخالفت کرد|Present it at the very beginning ~ درباره ترتیب حرفی نشد|Repeat it with more people ~ گفته نشد|Then keep one chart|سازش کردن: فقط یک نمودار، بقیه تو جزوه.",
 "What does the woman think about the handout?|It probably will not be needed.|It should have more charts in it ~ نمودارهای اضافی قراره بره اونجا، نظر مرد بود|It will take too long to prepare ~ گفته نشد|It is the best way to answer Helen ~ Helen درباره هزینه می‌پرسه|Somebody won't. But yes|مرد گفت شاید کسی بپرسه. زن: کسی نمی‌پرسه، ولی باشه.",
 "How will the speakers handle a question about cost?|By admitting they do not know yet|By giving a careful estimate ~ گفت اگه حدس بزنیم گیر می‌افتیم|By calling the company during the talk ~ قبلاً دو بار زنگ زده|By asking Helen to wait until Christmas ~ کریسمس شوخی درباره عواقب حدس زدنه|Then let's say so|«let's say so» یعنی همین رو بگیم: هنوز قیمت قطعی نداریم.",
 "What does the woman suggest about Helen?|She enjoys the woman's stories.|She does not like the man ~ گفت «She likes you»، نه اینکه از مرد بدش میاد|She is related to the woman ~ «uncle» عموی زنه|She usually misses presentations ~ همیشه سؤال سخت می‌پرسه|She likes my uncle|یعنی Helen از داستان‌های عموش خوشش میاد، نه خود عمو."])]),

dict(id="b5", title="A shared garden", intro="You will hear a conversation between two neighbours, a woman and a man.", A="af_kore", B="am_fenrir", an="Judith", bn="Omar", secs=[
("""A: Omar! I was hoping I'd run into you. Have you noticed anything funny about the tomatoes?
B: Besides the fact that there aren't any?
A: So it isn't just me. There were nine red ones on Thursday. I was going to pick them for the weekend, and on Friday morning, they were gone. Every last one.
B: I thought you'd taken them!
A: I thought you had. I was being very grown-up about it.
B: Ha! No, I was in Seattle until last night. Raccoons?
A: That's what I assumed, but raccoons make a mess. They take one bite, and throw it over their shoulder. This was neat. Whoever it was even closed the gate.
B: Then it's somebody with thumbs. You don't think it's the new people at number six?
A: I don't want to go accusing anyone. They've got three little ones, and she's been so friendly. She brought me soup when I had the flu.
B: What was in the soup?
A: Omar!
B: I'm only asking. Look, did we ever tell them that it's ours? There's no sign. From their side, it just looks like it belongs to the building.
A: Oh. I hadn't thought of that. When we moved in, old Mr. Petrov told us to help ourselves.
B: Exactly. And we did. Maybe somebody told them the same.
A: Now I feel terrible. I've been giving that poor woman funny looks since Friday.
B: So let's put it right. There's a whole row at the back that we never use. We could offer it to them. The kids could grow pumpkins.
A: I'd like that. And it'd be a nicer way to bring it up than a lock on the gate, which is what I was about to go and buy.
B: Do you want to come with me? I'm heading over there now, to return their ladder.
A: Give me five minutes. I'll bring them some basil. It's the only thing we've got left.""",
["What are the speakers mainly discussing?|Some vegetables that have disappeared|A gate that was left open ~ برعکس، در رو هم بسته بودن|Some animals that damaged the garden ~ راکون فقط یه حدس بود و رد شد|Some food that made the woman ill ~ سوپ وقتی اومد که قبلاً آنفولانزا داشت|they were gone|گوجه‌ها غیب شدن.",
 "Why does the woman think an animal was not responsible?|There was no damage left behind.|She saw a person near the gate ~ کسی رو ندیده|Animals do not eat red tomatoes ~ گفته نشد|The garden is protected by a lock ~ قفلی نیست، می‌خواست بخره|raccoons make a mess|راکون‌ها همه جا رو به هم می‌ریزن، ولی اینجا مرتب بوده.",
 "What does the man say in defence of the new neighbours?|They may not know who owns the garden.|They were away in Seattle at the time ~ خود مرد سیاتل بود|They have been kind to the woman ~ این رو خود زن گفت|They already have a garden of their own ~ گفته نشد|did we ever tell them that it's ours|شاید فکر کردن مال کل ساختمونه، چون تابلویی نیست.",
 "How has the woman been behaving toward her new neighbour?|She has been acting suspicious of her.|She has been avoiding her completely ~ گفت نگاه‌های عجیب می‌کنم، نه فرار|She has been bringing her soup ~ همسایه برای اون سوپ آورده بود|She has been helping with her children ~ فقط گفت سه تا بچه دارن|I've been giving that poor woman funny looks|«funny looks» یعنی نگاه مشکوک، نه خنده‌دار.",
 "What do the speakers decide to do?|Share part of the garden|Put a lock on the gate ~ فکر قبلی زن بود که کنار گذاشت|Put up a sign with their names ~ فقط گفتن تابلو نیست|Ask for their tomatoes back ~ نمی‌خوان متهم کنن|We could offer it to them|یه ردیف خالی رو به همسایه‌های جدید میدن."])]),

dict(id="b6", title="Covering a shift", intro="You will hear a conversation between a woman and a man who work at the same restaurant.", A="am_liam", B="af_aoede", an="Ben", bn="Tasha", secs=[
("""A: Tasha, I need to ask you something, and you're allowed to say no.
B: That's what people say when I'm not.
A: Could you take my Friday? My sister's band is playing at the Orpheum. They're only the opening act, but still. It's the Orpheum.
B: This Friday? With the wedding party in the back room?
A: I know. Forty people. That's why I'm bribing you. I'd do your Sunday and your Monday.
B: You'd do two for one?
A: I'd do three, if you asked me. I missed her last show, and I heard about it all summer.
B: I'd like to help you. I really would. The trouble is, I've got an exam on Saturday at nine, and I was going to study on Friday night.
A: Oh. No, forget it, then. I didn't know.
B: Hang on, let me think. What time does she go on?
A: Seven thirty. They only play for forty minutes.
B: So you don't need the whole night. The wedding's sitting down at six, and by seven, they'll all be eating. If I came in at six thirty, and you were back by nine, I could be home by nine thirty.
A: I'd have to run out before the main band.
B: Do you want to see the main band?
A: I've never even heard of them. That'd be perfect. But what about your exam?
B: I'll study on the bus. And I'd be a wreck, anyway, sitting at home staring at the same page. It's biology. Either I know it by now, or I don't.
A: And I'll still take your Sunday.
B: I'd rather you took Monday. I'll be sleeping on Sunday no matter what. You'll have to clear it with Paulo, though. He doesn't like it when we fix things up behind his back.
A: I'll catch him before the lunch rush. He's always in a better mood when there's nobody here.
B: And Ben? Get me a T-shirt.
A: From my sister's band? They've got one kind, and it's hideous.
B: Even better.""",
["Why does the man want Friday off?|To see a family member perform|To go to a wedding ~ عروسی مراسم مشتری‌هاست تو رستوران|To hear a famous band ~ گروه اصلی رو حتی نمی‌شناسه|To prepare for an exam on Saturday ~ امتحان مال زنه|My sister's band is playing at the Orpheum|خواهرش اجرا داره.",
 "What does the man imply about his sister?|She was angry with him in the past.|She is a very well-known singer ~ گروهش فقط برنامه رو شروع می‌کنه|She asked him to bring friends ~ گفته نشد|She performs at the restaurant ~ اجرا تو Orpheum هست|I heard about it all summer|«I heard about it» یعنی کل تابستون سرزنشم کرد که نرفتم.",
 "What arrangement do the speakers make for Friday?|The woman will replace him for part of the evening.|The woman will work his entire shift ~ درخواست اول بود، ولی امتحان داره|The man will come back after the main band has played ~ قبل از گروه اصلی برمی‌گرده|The man will work until nine thirty ~ نه و نیم وقت رسیدن زن به خونه‌ست|So you don't need the whole night|از شش و نیم تا نه جاش میاد.",
 "What does the woman ask for in return?|That he work on Monday|That he work on Sunday ~ پیشنهاد مرد بود، ولی گفت دوشنبه رو ترجیح میدم|That he work both days ~ پیشنهاد اول مرد بود|That he help her study ~ گفت تو اتوبوس می‌خونم|I'd rather you took Monday|«I'd rather» یعنی ترجیح میدم. فقط دوشنبه.",
 "What must the man do next?|Get permission from Paulo|Buy a shirt from the band ~ بعداً، شب کنسرت|Speak to the wedding guests ~ گفته نشد|Call his sister about the time ~ ساعت رو می‌دونه|You'll have to clear it with Paulo|«clear it with» یعنی اجازه گرفتن از."])]),

dict(id="b7", title="The broken bike", intro="You will hear a conversation between a brother and a sister.", A="af_nicole", B="am_adam", an="Mia", bn="Jonah", secs=[
("""A: Jonah, before you hear it from Dad, I did something to your bike.
B: Define something.
A: I borrowed it on Tuesday to get to the pool, and the chain came off. I put it back on, but now it makes a clicking noise, and it won't go into the low gears.
B: Did you fall?
A: No. Well, I leaned on a hedge.
B: Okay. Honestly, Mia, that chain's been coming off since the spring. I've been meaning to have it looked at. The clicking's new, though.
A: So you're not mad?
B: I'm a bit mad that it's Friday, and you did it on Tuesday. I was going to ride it to work on Monday.
A: I know. I kept hoping it would heal.
B: It's a bike, not a knee. What does Dad say?
A: He says it's bent, that little arm at the back that the chain goes through. He thinks he can straighten it with a hammer.
B: Please tell me he hasn't got the hammer out.
A: He's looking for it. I hid it in the laundry.
B: That's the smartest thing you've done all week. All right. There's a place on Ninth that does repairs while you wait. It's probably sixty or seventy dollars.
A: I'll pay for it.
B: You don't have to pay for all of it. Half that chain was my fault. How about we split it?
A: I've got twenty-five. I get paid on the fifteenth.
B: Then give me the twenty-five, and we'll call it even. But you're coming with me. I'm not standing around there for an hour on my own.
A: Can we get tacos after?
B: You've got no money. You just gave it to me.
A: I was thinking that you could treat me. For saving it from the hammer.
B: Unbelievable. Fine. Get your shoes. And Mia? Next time you want it, just ask me. I'd have told you to take the bus.""",
["What did the girl do?|She damaged something that is not hers.|She fell off a bicycle at the pool ~ گفت نیفتادم، به بوته تکیه دادم|She lost a part of her brother's bicycle ~ قطعه خم شده، گم نشده|She took her father's tools without asking ~ چکش رو قایم کرد که پدر استفاده نکنه|I did something to your bike|دوچرخه برادرش رو خراب کرده.",
 "What is the brother most annoyed about?|She waited too long to tell him.|She used it without his permission ~ آخر گفت دفعه بعد بپرس، ولی ناراحتی اصلیش تأخیر بود|She tried to fix the chain by herself ~ از این ایرادی نگرفت|She told their father before him ~ پدر می‌دونه، ولی شکایتش این نیست|it's Friday, and you did it on Tuesday|سه‌شنبه خراب شده و تازه جمعه میگه.",
 "Why did the girl hide the hammer?|To stop her father from using it|To repair the bicycle herself ~ نه، می‌خواست نجاتش بده|To play a trick on her brother ~ برادرش خوشحال شد|To keep her brother from being angry ~ ربطی به عصبانیت نداره|Please tell me he hasn't got the hammer out|پدر می‌خواست با چکش صافش کنه و احتمالاً بدترش می‌کرد.",
 "Why does the brother offer to share the cost?|The bicycle already had a problem.|His sister has no job ~ گفت پونزدهم حقوق می‌گیرم، پس کار داره|The repair is not very expensive ~ شصت هفتاد دلاره، دلیلش این نبود|His father told him to do it ~ گفته نشد|Half that chain was my fault|زنجیر از بهار در می‌رفت و تقصیر خودش هم بوده.",
 "What are the speakers about to do?|Go to a repair shop together|Go out for tacos first ~ تاکو بعد از تعمیره|Look for the missing hammer ~ پدر دنبالشه|Wait until the fifteenth ~ روز حقوق خواهره، ولی منتظر نمی‌مونن|There's a place on Ninth that does repairs while you wait|الان با هم میرن مغازه خیابون نهم. «Get your shoes» یعنی راه بیفت."])]),

dict(id="b8", title="The book club", intro="You will hear a conversation between a man and a woman who belong to the same book club.", A="am_echo", B="af_heart", an="Walter", bn="Denise", secs=[
("""A: Denise, are you ready for tomorrow? Have you finished it?
B: I finished it at two in the morning. I haven't been able to put a book down like that in years. You?
A: I'm on page ninety.
B: Walter! It's four hundred pages.
A: I know how many pages it is. I've been carrying it around for a month. It's very good for my arms.
B: You don't like it.
A: I don't dislike it. It's just that there's a new character every five minutes, and they're all called Thomas.
B: There are two. It's a father and a son.
A: Well, that would have been useful to know on page twelve. I thought he was dead, and then he walked in and made breakfast.
B: Ha! Didn't you see the family tree? It's right inside the front cover.
A: I've got the library copy. There's a sticker over it.
B: Oh, no wonder. Listen, I'll photograph mine, and send it to you. You could get another hundred pages in tonight.
A: To be honest, I was thinking of skipping this one. I don't want to sit there nodding.
B: You can't skip it. You're bringing the cheese. And you know what happened last month, when everybody loved the book? We had nothing to say. We were done in twenty minutes, and then we talked about parking.
A: So I'd be there as the opposition.
B: You'd be there to say what you just said to me. I bet half of them got lost, too, and they won't admit it. Paula told me that she thought it was very rich. That's what she says when she's only read the back cover.
A: All right, I'll come. But you have to promise not to give away the ending.
B: Then you'd better leave the room for the last half-hour. That's all anybody's going to want to talk about.
A: Fine. I'll do the dishes. I always end up doing them, anyway.
B: And who gets to pick the next one?
A: It's my turn. And I'll tell you right now, it's going to be short.""",
["What does the woman think of the book?|She found it very exciting.|She found it too long ~ چهارصد صفحه رو به عنوان تعداد گفت، نه شکایت|She found it hard to follow ~ این مشکل مرده|She thought the ending was weak ~ گفت همه می‌خوان درباره پایانش حرف بزنن|I haven't been able to put a book down like that in years|«can't put it down» یعنی اونقدر جذابه که نمیشه ولش کرد.",
 "Why is the man confused by the story?|Two characters share a name.|He began reading in the middle ~ از اول خونده تا صفحه نود|Some of the pages are missing ~ صفحه‌ای کم نیست، برچسب روی شجره‌نامه‌ست|He keeps falling asleep over it ~ گفته نشد|they're all called Thomas|پدر و پسر هر دو Thomas ان. شجره‌نامه هم زیر برچسب کتابخونه‌ست.",
 "Why does the woman want the man to come to the meeting?|A different opinion would help the discussion.|Nobody else in the club is bringing any food ~ پنیر رو به شوخی گفت، دلیل اصلی بحثه|He could explain the family tree ~ خودش اصلاً ندیدتش|The others would be offended ~ گفته نشد|We were done in twenty minutes|ماه پیش همه موافق بودن و حرفی نموند. نظر مخالف لازمه.",
 "What does the woman suggest about Paula?|She has not really read the book.|She enjoyed the book very much ~ «very rich» ظاهراً تعریفه، ولی کنایه‌ست|She is a wealthy woman ~ «rich» اینجا درباره کتابه، نه پول|She has already told people the ending ~ گفته نشد|That's what she says when she's only read the back cover|وقتی فقط پشت جلد رو خونده میگه «very rich».",
 "What will the man do during the last half-hour?|Stay out of the discussion|Explain his choice for next month ~ انتخاب بعدی نوبت اونه، ولی این زمان نه|Finish reading the final pages ~ امشب صد صفحه می‌خونه، نه اونجا|Go home before the others ~ ظرف می‌شوره، خونه نمیره|you'd better leave the room for the last half-hour|برای اینکه پایان داستان لو نره، میره ظرف بشوره."])]),

dict(id="b9", title="The training run", intro="You will hear a conversation between a woman and a man who exercise together.", A="af_jessica", B="am_michael", an="Steph", bn="Paul", secs=[
("""A: You're early! I thought I'd be the one waiting for you.
B: I couldn't sleep. Listen, Steph, I've got to tell you something. I don't think I can do the half marathon.
A: What? It's in three weeks. Is it your ankle?
B: No, the ankle's fine. It's work. They want me in Halifax from the tenth to the fourteenth, and the race is on the thirteenth.
A: Oh, Paul. After all those mornings.
B: I know. I asked if somebody else could go, but it's my client, and I'd be crazy to hand them over now. I put it off for a week before I told you. I felt sick about it.
A: You could have told me. I'd have bought you a coffee, and called your boss some names.
B: You can still do that. The thing is, you're ready. I was only ever holding you back.
A: That's not true. You're the only reason I get out of bed. If I didn't know you'd be standing here in the cold, I'd never have made it past February.
B: Well, that's what I wanted to talk about. My neighbour's running it. Andrea. She's about your speed, and the friend she was training with has moved away. I could introduce you.
A: Is she a talker? I can't run with a talker.
B: She's a librarian.
A: Ha! That's promising. All right, bring her on Thursday, and we'll see. And what are you going to do with your entry? It was ninety dollars.
B: I looked it up. They won't refund it, but you can move it to another race, up until the end of the month. There's one in Victoria in October.
A: October! That's plenty of time. I'll do it with you.
B: You'd do two?
A: Ask me again on the fourteenth, when I can't walk down the stairs. But I think so, yes.
B: I feel so much better. I thought you'd be furious.
A: I am. We're doing the hill twice today.""",
["What news does the man give the woman?|He cannot take part in an event.|He has hurt his ankle ~ گفت «the ankle's fine»|He is moving to Halifax ~ فقط سفر کاری چند روزه‌ست|He has lost one of his clients ~ برعکس، نمی‌خواد مشتری رو از دست بده|I don't think I can do the half marathon|به خاطر سفر کاری نمی‌تونه تو مسابقه باشه.",
 "Why did the man wait before telling the woman?|He felt bad about it.|He hoped the date would be changed ~ درخواست کرد یکی دیگه بره، تاریخ نه|He was away on business ~ سفر هنوز نشده|He thought that she already knew ~ گفته نشد|I felt sick about it|«felt sick about it» یعنی عذاب وجدان داشتم، نه مریضی.",
 "What does the woman say about training with the man?|He gives her a reason to show up.|He has been slowing her down ~ این رو خود مرد گفت و زن رد کرد|He talks too much while running ~ درباره Andrea پرسید|He started training in February ~ گفت از فوریه جلوتر نمی‌رفتم|You're the only reason I get out of bed|چون اون منتظره، صبح بیدار میشه.",
 "Why does the woman say \"That's promising\"?|She expects Andrea to be quiet.|She thinks Andrea is a fast runner ~ سرعت رو مرد قبلاً گفته بود|She would like to borrow some books ~ «librarian» فقط نشونه ساکت بودنه|She has met Andrea at the library ~ تا حالا ندیدتش|She's a librarian|شوخی: کتابدارها ساکتن و اون با آدم پرحرف نمی‌تونه بدوه.",
 "What will the man most likely do with his race entry?|Use it for a later race|Give it to Andrea ~ Andrea خودش ثبت‌نام کرده|Get his ninety dollars back ~ گفت پس نمیدن|Sell it before the end of the month ~ آخر ماه مهلت انتقاله، نه فروش|you can move it to another race|منتقلش می‌کنه به مسابقه Victoria تو اکتبر."])]),

dict(id="b10", title="The retirement gift", intro="You will hear a conversation between a man and a woman who are teachers at the same school.", A="am_puck", B="af_bella", an="Neil", bn="Yvonne", secs=[
("""A: Yvonne, how are we doing with Mr. Abbott's present?
B: We've got three hundred and ten dollars. And seven different opinions.
A: That sounds about right for this staff room. What's in the lead?
B: A watch.
A: The man's retiring. The last thing he needs is to know what time it is.
B: That's what I said! Then somebody suggested a weekend at a hotel. But his wife isn't well, and I don't think they travel much these days.
A: No, you're right. I drove him home in the snow last month. He told me he hadn't been further than the grocery store since Thanksgiving.
B: Poor man. So I'm stuck. I even thought of a chair.
A: Hang on. You know what he talked about, the whole way? Birds. There's a feeder outside their kitchen, and he and his wife sit there and write them all down in a notebook.
B: Birds. In twelve years, he's never said a word to me about birds.
A: He's shy about it. He thinks the kids would laugh. What about binoculars? Really good ones.
B: Oh, Neil, that's it. They could both use them, and they wouldn't have to go anywhere. How much is a decent pair?
A: My father-in-law paid about two fifty. That leaves you sixty for a cake.
B: The parents' group is doing the cake. I'd rather put it toward a book. One with pictures of all the birds around here. And we could get the kids to sign it.
A: Then he'll know that we told them.
B: Hm. That's true. The staff, then. Let's leave the kids out of it.
A: When do you need them? I could go on Saturday. There's a shop on the island that my father-in-law swears by.
B: The party's on the twenty-fourth, so Saturday's fine. But don't tell anybody. If the watch people find out, we'll have to have another meeting.
A: I never saw you. We talked about the photocopier.
B: Good. It's broken, by the way.""",
["What are the speakers trying to decide?|What to give a colleague|How to raise more money ~ ۳۱۰ دلار جمع شده و کافیه|Where to hold a party ~ درباره جا حرفی نشد|Who will replace a teacher ~ گفته نشد|how are we doing with Mr. Abbott's present|هدیه بازنشستگی همکارشون.",
 "Why does the man dislike the idea of a watch?|It does not suit someone who has stopped working.|It would be too expensive to buy ~ قیمتش مطرح نشد|Mr. Abbott already owns one ~ گفته نشد|The other teachers would not agree to pay for it ~ برعکس، ساعت بیشترین رأی رو داره|The last thing he needs is to know what time it is|«The last thing he needs» یعنی اصلاً لازم نداره، چون بازنشسته میشه.",
 "How did the man learn about Mr. Abbott's hobby?|During a drive home|From Mr. Abbott's wife ~ با هم پرنده می‌بینن، ولی اون نگفت|From some of the students ~ بچه‌ها خبر ندارن|By reading his notebook ~ فقط ازش شنیده|I drove him home in the snow last month|تو راه خونه، کل مسیر از پرنده‌ها حرف زده.",
 "Why do the speakers decide not to involve the children?|Mr. Abbott wants to keep his hobby private.|The children do not know Mr. Abbott very well ~ معلمشونه|The children cannot keep a secret ~ نگرانی لو رفتن مهمونی نبود|The book would have no space left ~ گفته نشد|He's shy about it|خجالت می‌کشه و فکر می‌کنه بچه‌ها می‌خندن.",
 "Why does the woman ask the man to keep quiet?|To avoid more arguments among the staff|To make sure Mr. Abbott is surprised ~ منطقی به نظر میاد، ولی گفت «the watch people»|To hide the fact that the photocopier is broken ~ دستگاه کپی شوخی آخره|To stop the parents from buying a cake ~ والدین کیک رو می‌خرن و مشکلی نیست|we'll have to have another meeting|اگه طرفدارهای ساعت بفهمن، باز جلسه و بحث میشه."])]),
]
