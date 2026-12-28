# Task 3: Listening for Information. One recording of 2-2.5 minutes, 6 questions. One speaker knows something the other needs.
TASK = 3
SETS = [
dict(id="c1", title="Renting a party tent", intro="You will hear a conversation between a woman who works at an event rental company and a man who is planning a party.", A="af_sarah", B="am_eric", an="Agent", bn="Customer", secs=[
("""A: Good morning, Parkside Rentals.
B: Oh, hi. I'm standing right here, actually. I think your phone rang at the same time.
A: So you are! Sorry. What can I help you with?
B: I need a tent. We're having about sixty people in our backyard for my parents' anniversary, and I don't trust the weather in June.
A: Nobody should. Will they be sitting at tables, or standing around?
B: Sitting, for dinner. And then I was hoping for a bit of space to dance.
A: Then you're looking at a twenty by forty. A twenty by thirty holds sixty for dinner, but the moment somebody wants to dance, you're moving furniture.
B: And what kind of space does that need? Our yard's long, but there's a big maple in one corner.
A: You want five feet clear on every side, for the ropes. And you can't tie anything to a tree. People ask me that every week. If the branch goes, the tent goes with it.
B: Good to know. So how much are we talking about?
A: The tent's four hundred and eighty for the weekend, and that includes putting it up and taking it down. Tables are nine dollars each, and chairs are two fifty.
B: Do you need anything from the city? My neighbour said something about a permit.
A: Only over a certain size. You're just under it. What you do need is to call the gas company, at least three days ahead. We put metal stakes in the ground, almost a metre deep, and they'll come and mark where the lines are. It's free, but it has to be the homeowner who calls.
B: I'd never have thought of that. What if I forget?
A: Then the crew won't unload. I've had to send them home, and you'd still be paying for the day.
B: I'm writing it down. What about walls, if it rains?
A: They're sixty for the set, and here's what I tell everyone. Reserve them, and don't put them up. If it stays dry, we don't charge you. You decide that morning.
B: That's very reasonable. What's the catch?
A: No catch. It's just that when it does rain, everybody phones at once, and I've only got eleven sets.
B: Then put me down for one. And to hold all this?
A: A quarter of the total today, and the rest a week before. If you cancel, you lose the deposit, but you could use it toward another date within the year.
B: My parents have made it to fifty years. I think we'll go ahead.""",
["Why does the woman recommend the larger tent?|The guests plan to do more than eat|The smaller one does not hold sixty people ~ The smaller tent holds sixty for dinner.|The yard has a tree in the corner ~ The tree is a limit. It is not why she wants a bigger tent.|The smaller one is already reserved ~ Nobody says this.|the moment somebody wants to dance, you're moving furniture|They also want to dance, and dancing needs space.",
 "What does the woman warn the man about?|Using a tree for support|Letting guests stand near the ropes ~ The ropes only need space.|Putting the tent on the grass ~ Nobody says this.|Having the party in June ~ \"Nobody should\" is about trusting the weather.|you can't tie anything to a tree|Ropes on a tree are dangerous. If the branch falls, the tent falls.",
 "What must the man do before the tent is put up?|Contact the gas company|Get a permit from the city ~ She says the tent is just under the size limit.|Dig some holes for the stakes ~ The crew puts in the stakes.|Ask his neighbour for permission ~ His neighbour only talked about a permit.|What you do need is to call the gas company|\"What you do need\" is stressed: no permit, but yes, call the gas company.",
 "What will happen if the man forgets this step?|He will pay without getting a tent that day|He will have to pay for damage to the lines ~ It sounds possible, but she does not say it.|He will lose only his deposit ~ The deposit is about cancelling.|He will have to unload the truck himself ~ The crew will not unload the truck.|you'd still be paying for the day|The crew goes home, but he still pays for the day.",
 "What does the woman suggest about the walls?|He should book them just in case|He should put them up the night before ~ She says to decide that morning.|He should pay the sixty dollars now ~ He pays only if he uses them.|He should bring his own ~ Nobody says this.|Reserve them, and don't put them up|Reserve them, and use them only if it rains.",
 "What do we learn about the deposit?|It can be applied to a future booking|It is returned if he cancels early ~ She says you lose the deposit.|It covers half of the total cost ~ It is a quarter of the total.|It must be paid a week before the party ~ The rest is due a week before.|you could use it toward another date within the year|It is not returned, but he can use it for another date within the year."])]),

dict(id="c2", title="The new coffee machine", intro="You will hear a conversation between an experienced employee and a new employee at a café.", A="am_michael", B="af_nova", an="Trainer", bn="New employee", secs=[
("""A: All right, this is the machine. Everybody's scared of it for a week, and then you'll dream about it.
B: I had a dream about it last night, and I hadn't even met it.
A: Ha! Okay. First thing in the morning, before you make anything, you turn it on and leave it alone for twenty-five minutes. The light goes green after ten, and that light is a liar. The water's hot, but the metal isn't.
B: So what happens if I start at ten?
A: You'll get coffee. It'll just taste sour, and somebody will send it back. Now, the grinder. It's set for the beans we've got today. When it rains, you may have to make it a little coarser.
B: Because of rain? Seriously?
A: Damp air. The coffee swells up, and the water can't get through. You don't guess, though. You time it. From when you press the button, it should take twenty-five to thirty seconds to fill the cup.
B: And if it's quicker than that?
A: Then it's too coarse, so you go finer. Slower, you go the other way. One notch at a time, and throw away the first cup after you change it.
B: Finer, coarser. I'll make myself a little card.
A: I've still got mine. Now, the milk. This is where people get hurt. The steam's hotter than boiling water, so you always wipe the pipe with this blue cloth, folded over twice. Never the white one. The white one's for the counter.
B: Blue for steam, white for counter.
A: And you blow out a bit of steam before and after. Before, to get the water out. After, so the milk doesn't dry inside. If I could get people to remember one thing, it's the after. We had a repair in March that cost us eight hundred dollars.
B: Because of old milk?
A: A thimble of it. Now, at closing, there's a powder you put through. That's in the locked cupboard, and only a shift leader does that. Don't let anybody talk you into it, even if we're busy.
B: Got it. And how do I know if the coffee's any good? I don't really drink it.
A: You don't?
B: I'm more of a tea person. Should I have said that in the interview?
A: Probably not. No, it's actually fine. You just taste, and spit it out. If it makes your face go like this, it's sour. If it's like chewing on an aspirin, it's bitter. In between, you serve it.
B: And this morning's?
A: You tell me. Go on. Trust your face.""",
["What does the man say about the green light?|It comes on before the machine is ready|It means the machine can be used ~ This is what it seems to mean, but it is not true.|It goes off after twenty-five minutes ~ 25 minutes is the time to wait.|It shows that there is a problem ~ It is not a warning light.|that light is a liar|\"That light is a liar.\" It is green after ten minutes, but the metal is still cold.",
 "What should the woman do if the cup fills in fifteen seconds?|Make the grind finer|Make the grind coarser ~ This is for coffee that is too slow.|Wait for the metal to heat up ~ This has nothing to do with the speed.|Wait for the rain to stop ~ Rain only changes the setting.|it's too coarse, so you go finer|You must work it out: 15 seconds is less than 25, so it is too fast. Go finer.",
 "What is the blue cloth used for?|Cleaning the steam pipe|Wiping the counter ~ The white cloth is for the counter.|Drying the cups ~ Nobody says this.|Holding the hot metal parts ~ It is only for the steam pipe.|you always wipe the pipe with this blue cloth|Blue is for steam, and white is for the counter.",
 "According to the man, what do people most often forget?|To release steam after using the milk|To release steam before using the milk ~ Both are necessary, but he stresses \"after\".|To fold the cloth over twice ~ He says it, but it is not the main point.|To throw away the first cup ~ That is after you change the grinder.|it's the after|\"It's the after\" means the second time: blow out steam after the milk.",
 "What is the woman not allowed to do?|Clean the machine with the powder|Change the setting of the grinder ~ She must learn to do this.|Close the café with a shift leader ~ Nobody says this.|Taste the coffee before serving it ~ The opposite: she must taste it.|only a shift leader does that|Only a shift leader uses the powder.",
 "What does the woman admit?|She rarely drinks coffee|She did badly in the interview ~ She only asks if she should have said it.|She has broken a machine before ~ The $800 repair was before her time.|She has written notes about the job ~ She says she will make a card.|I'm more of a tea person|\"I'm more of a tea person\": she does not really drink coffee."])]),

dict(id="c3", title="Learning to drive", intro="You will hear a conversation between a man who works at a driving school and a woman who is asking about lessons.", A="am_fenrir", B="af_kore", an="Instructor", bn="Student", secs=[
("""A: Hi. Come on in. Are you here about lessons?
B: Yes. I should explain. I've been driving for fifteen years, just not here. I'm from Brazil. I arrived in August.
A: Welcome! And do you have your licence from home with you?
B: I do, and I had it translated. But when I went to exchange it, they said that Brazil isn't on the list.
A: No, only certain countries are. So you'd have to take the tests. The good news is that you don't start from zero. If you can prove you've driven for more than two years, they let you skip the waiting period. Most new drivers have to wait a full year between the first test and the road test.
B: How do I prove it? It says on the licence that I got it in 2011.
A: That'll do, as long as the date's in the translation, too. Is it?
B: I think so. I'll check. So the first test is on the computer?
A: That's right. It's fifty questions, and you need forty to pass. It isn't hard, but don't walk in without studying. People with experience fail it more often than teenagers do.
B: Really? Why?
A: Because they answer from habit. What do you do at a flashing green light? In most places, it means you can turn left, and everyone else has a red. In this province, it doesn't. It just means that a person on foot can change it.
B: Oh! I'd have got that one wrong. And I might have hit somebody.
A: Exactly. The book's free online. Now, once you've got that, you can book the road test. Right now, the wait is about seven weeks, but people cancel. If you look at the website at seven in the morning, you'll often find something for that same week.
B: And how many lessons would I need?
A: I'd suggest starting with one. It's ninety minutes, and I'd charge you a hundred and ten. I'll tell you honestly if you need another. With someone like you, it's usually two or three, and most of it is getting rid of bad habits.
B: What sort of bad habits?
A: Rolling through stop signs. Driving with one hand. And not turning your head. The examiner has to see you look. A quick glance in the mirror isn't enough, even if you saw everything.
B: My husband says I drive like I'm being chased.
A: Then maybe three. Do you have a car for the test?
B: Not yet. That's sort of the point.
A: You can use ours. It's eighty-five, and that includes half an hour of practice just before. I'd recommend it, even if you find one. If a friend's car has a brake light out, they'll cancel your test on the spot, and you lose the fee.""",
["Why couldn't the woman exchange her licence?|It is from a country that does not qualify|It had not been translated ~ She had it translated.|It was too old to be accepted ~ 2011 is good for her. It proves her experience.|She has not lived here for a full year ~ One year is the time between the two tests.|Brazil isn't on the list|Only some countries are on the list, and Brazil is not.",
 "What advantage does the woman have over most new drivers?|She does not have to wait between tests|She does not have to take the computer test ~ She must take both tests.|She can take the road test the same day ~ The wait is about seven weeks.|She needs fewer correct answers to pass ~ Everybody needs forty correct answers.|they let you skip the waiting period|Others wait a year, but she does not have to.",
 "According to the man, why do experienced drivers fail the first test?|They rely on what they already know|They find computers hard to use ~ Nobody says this.|They cannot see the lights clearly ~ The flashing green light is only an example.|They are nervous after so many years ~ Nobody says this.|they answer from habit|They answer from habit.",
 "What does the man recommend for getting an earlier road test?|Checking the website early in the day|Calling the office every morning ~ It is the website, not the phone.|Booking seven weeks in advance ~ Seven weeks is the normal wait.|Coming to the school at seven o'clock ~ Seven o'clock is for the website.|look at the website at seven in the morning|Cancelled tests appear on the website at seven in the morning.",
 "What does the man say about looking around while driving?|It must be obvious to the examiner|It should be done with a quick glance ~ He says a quick glance is not enough.|It is less important than using both hands ~ He does not compare them.|It matters only at stop signs ~ Stop signs are another bad habit.|The examiner has to see you look|You must turn your head, so that the examiner sees it.",
 "Why should the woman use the school's car for the test?|A fault in another car could end the test|It is cheaper than using a friend's car ~ It costs $85.|It is the only car the examiner accepts ~ Nobody says this.|It comes with a ninety-minute lesson ~ It comes with half an hour of practice.|they'll cancel your test on the spot|If a friend's car has a broken light, the test is cancelled."])]),

dict(id="c4", title="Adopting a hive", intro="You will hear a conversation between a woman who keeps bees and a man who would like to start.", A="af_heart", B="am_onyx", an="Beekeeper", bn="Visitor", secs=[
("""A: Hello, are you Martin? You're the one who emailed about bees.
B: That's me. I hope this isn't a bad time. I've read three books, and I'm more confused than when I started.
A: That's normal. If you ask two beekeepers a question, you'll get four answers. What would you like to know?
B: Well, first of all, whether I'm crazy. I live in the city. My yard's about the size of a parking space.
A: That's plenty. City bees often do better than country ones, because there's something in flower from March to October. Out here, after the clover's finished, there's nothing but corn. No, what matters is the neighbours. By law, the hive has to be three metres from the fence.
B: I've got three and a half, if I put it by the shed.
A: Then face it toward the shed. They come out like little airplanes, and if there's something in the way, they go straight up, over everybody's heads.
B: That's clever. And how much time does it take?
A: In the summer, half an hour a week. In the winter, almost nothing. The mistake beginners make is opening it up too often. They're so excited. But every time you lift that lid, it takes the bees a day to put everything right again.
B: I can see myself doing that. And the cost?
A: For one hive, the clothing, and the bees, count on about six hundred dollars. And I'm going to make it worse. I'd get two hives.
B: Two? I thought you'd tell me to start small.
A: With one, you've got nothing to compare it to. If it's quiet, is that good or bad? With two, you can tell. And if one loses its queen, you can borrow from the other.
B: Hm. My wife agreed to one.
A: Then start with one, and let her taste the honey. But I should warn you, there won't be any the first year. Well, there will be, but it's theirs. They need it for the winter. If you take it, you'll have a jar in September, and an empty box in March.
B: So it's the second summer.
A: If all goes well. And about one in four doesn't make it through the first winter, even when you do everything right. I tell people that at the beginning, because it hurts.
B: I appreciate that. When should I start? I was going to order everything now.
A: Order the boxes now, and paint them. But the bees come in April, and you have to reserve them by January. I know a good man in Chilliwack.
B: Would I be able to come and watch you, before then?
A: I was just about to suggest it. We've got a club, on the first Sunday of the month. And next time, don't wear black. They think you're a bear.""",
["What does the woman say about keeping bees in a city?|There are flowers for a longer time|There is not enough space for a hive ~ She says \"That's plenty.\"|There is less corn, which bees prefer ~ Corn is no use to bees.|There are fewer laws about fences ~ There is a law: three metres from the fence.|there's something in flower from March to October|City bees have flowers from March to October.",
 "Why should the hive face the shed?|To make the bees fly upward|To keep it out of the wind ~ It sounds logical, but nobody says it.|To hide it from the neighbours ~ The reason is how they fly, not hiding it.|To follow the law about distance ~ The law is about the fence.|they go straight up, over everybody's heads|With something in front of them, they fly straight up over people's heads.",
 "What mistake do beginners often make?|They disturb the bees too often|They spend too little time with the bees ~ The opposite.|They leave the lid open overnight ~ A day is the time the bees need to fix things.|They buy the clothing too early ~ Nobody says this.|opening it up too often|Beginners open the hive too often.",
 "Why does the woman recommend two hives?|One helps you understand the other|Two would cost about six hundred dollars ~ Six hundred dollars is for one hive.|Two would produce honey in the first year ~ In the first year the honey is for the bees.|One is not allowed in small yards ~ Nobody says this.|With one, you've got nothing to compare it to|With two hives you can compare, and one can help the other.",
 "What does the woman say about honey in the first year?|It should be left for the bees|It has a weaker taste ~ Nobody says this.|It can be collected in September ~ If you take it, the box will be empty in March.|There will not be any in the hive ~ She corrects this: \"Well, there will be, but it's theirs.\"|it's theirs. They need it for the winter|There is honey, but the bees need it for the winter. She corrects herself.",
 "What does the man need to do by January?|Reserve his bees|Paint the boxes ~ He can do that now.|Join the club ~ The club meets every month. There is no limit.|Bring the bees home ~ They come in April.|you have to reserve them by January|The bees come in April, but he must reserve them by January."])]),

dict(id="c5", title="Shipping a painting", intro="You will hear a conversation between a man who works at a shipping store and a woman who wants to send something.", A="am_adam", B="af_aoede", an="Clerk", bn="Customer", secs=[
("""A: Next, please. Oh, that's a good size. What have we got?
B: It's a painting. I sold it online, which I still can't believe, and it has to go to Boston.
A: Congratulations! Is there glass on it?
B: No, it's just canvas, on a wooden frame. I've wrapped it in a blanket.
A: The blanket's lovely, but it won't make it past the first truck. You've got three choices. We can sell you the materials, and you pack it at home. We can pack it here in a double box. Or, for something valuable, we build a wooden case.
B: I got nine hundred for it. Is that valuable?
A: It's in between. I'd say the double box. A case is about two hundred and fifty, and it adds so much weight that your shipping nearly doubles.
B: And the box?
A: Seventy-five. The important part isn't the box, though. It's what touches the paint. You never put bubble wrap right against it. In a warm truck, the bubbles leave little circles.
B: Oh, my goodness. That's exactly what I was going to do.
A: Everybody does. We put special paper on first, and then the bubbles face out. Now, how quickly does it have to get there?
B: I told him two weeks.
A: Then you don't need the air service. Ground takes six to eight business days, and it's ninety-four. Air is two days, and it's three times as much. But I'd avoid sending it today.
B: Why's that?
A: It's Thursday. If I send it now, it sits in a warehouse all weekend, and nobody there can tell me if it's hot or cold. If it leaves on Monday, it keeps moving.
B: That makes sense. Could I leave it with you until then?
A: You could. I'd pack it tomorrow. Now, since it's crossing the border, there's a form. You need to say what it is, what it's worth, and that you made it yourself. Original art doesn't get taxed, but only if you write down the word original. If you just put painting, they may think that it's a print from a store, and your customer gets a bill.
B: One word. I'd have never known. And insurance?
A: The first hundred dollars is included. For nine hundred, it'd be another sixteen. But listen to this part. They only pay if we've packed it. That's the other reason not to do it at home.
B: Then I'd be silly not to. Do I need anything for that?
A: Take photographs, front and back, and one of the corners, while it's still out of the box. And keep the page that shows what he paid.
B: I'll do that right now, on your counter, if you don't mind.
A: Go ahead. It's really beautiful, by the way. Is that the harbour?
B: It's my grandmother's kitchen.
A: Ah. I'll just get the paper.""",
["Which packing method does the man recommend?|A double box prepared at the store|A wooden case ~ It costs $250 and is very heavy.|Materials for packing it herself at home ~ The insurance pays only if they pack it.|The blanket she brought ~ He says it will not survive the first truck.|I'd say the double box|$900 is \"in between\", so he says the double box.",
 "Why shouldn't bubble wrap touch the painting?|It can leave marks on the surface|It makes the package too warm ~ The truck is warm, not the bubble wrap.|It adds too much weight ~ Weight is the problem with the wooden case.|It can tear the canvas ~ Nobody says this.|the bubbles leave little circles|The bubbles leave small circles on the paint.",
 "Why does the man suggest waiting until Monday?|The painting would not sit in storage|The price is lower at the start of the week ~ He does not talk about the price.|The store is too busy on Thursdays ~ Nobody says this.|The buyer will be home by then ~ The buyer can wait two weeks.|it sits in a warehouse all weekend|It would sit in a warehouse all weekend.",
 "Why is the word \"original\" important on the form?|It prevents an extra charge|It raises the value of the painting ~ She writes the value in another place.|It proves who bought the painting ~ It is about who made it, not who bought it.|It makes the delivery faster ~ Nobody says this.|your customer gets a bill|Original art is not taxed. Without this word, the buyer may get a bill.",
 "When would the insurance NOT pay?|If the woman had packed it herself|If the painting were worth over $100 ~ The first $100 is free, and more costs $16.|If the package were sent by ground ~ Nobody says this.|If the painting had no glass on it ~ He asked about glass at the start.|They only pay if we've packed it|They pay only if the store packed it.",
 "What can we infer from the end of the conversation?|The man misunderstood the painting|The man has visited the harbour ~ He only guessed.|The man no longer likes the painting ~ He says it is beautiful.|The woman painted it in her kitchen ~ The kitchen is in the painting. It is her grandmother's.|It's my grandmother's kitchen|He thinks it is the harbour, but it is a kitchen. He is embarrassed."])]),

dict(id="c6", title="A tour of the archive", intro="You will hear a conversation between a woman who works at a city archive and a man who is researching his house.", A="af_aoede", B="am_echo", an="Archivist", bn="Visitor", secs=[
("""A: Good afternoon. Is this your first time at the archive?
B: It is. I bought an old house on Pender Hill, and I'd love to know who lived there. The agent told me that it was built in 1912, and that a sea captain owned it.
A: I'm afraid that there's a sea captain in every house on that hill. If they were all true, there'd have been nobody left to sail the ships.
B: Ha! I wondered. So how do I find out what's real?
A: You start with the directories. They're like old phone books, but they go back to the 1890s, before most people had a phone. They're arranged by street, so you look up your address, and it gives you the name of the person, and their job.
B: By street! That's perfect. I only have the address.
A: Now, here's the thing that trips people up. The city changed a lot of the house numbers in 1928. So if yours is, say, 415 today, it may have been 309 back then. There's a chart on the wall that'll tell you.
B: Otherwise I'd be reading about my neighbours.
A: People have. One lady wrote a whole book. Now, once you've got a name, you can go to the building permits. Those tell you when it really went up, and who paid for it. They're on film, on that machine over there.
B: Can I take pictures of what I find?
A: With your phone, yes, as long as there's no flash. If you'd like proper copies, they're fifty cents a page, and we'd have them ready the next day.
B: And what about photographs of the house itself?
A: Ah. We've got about two hundred thousand, and only a third of them are online. But don't look under your address. Nobody took pictures of houses. They took pictures of parades, and fires, and floods. Look for something that happened on your street, and see what's in the background.
B: I love that. Is there a limit to how long I can stay?
A: We're open until five, but we stop bringing things up from the basement at four. So if you want something from downstairs, ask for it first, and read the directories while you wait. It takes about half an hour.
B: And it's a quarter after three now. Then I'd better get going. Do I leave my bag here?
A: In a locker, please. And your coffee. You can bring in a pencil, but not a pen.
B: Not even a pen?
A: You'd be amazed what people underline. Oh, and you'll need a reader's card. It's free, but I have to see something with your current address on it.
B: Would the papers from the house do? They're in my bag.
A: They'd be perfect. And if you do find a captain, come and tell me. I've been here for nineteen years, and I'm still waiting for the first one.""",
["What does the woman think about the story of the sea captain?|It is probably not true|It is very well documented ~ She has waited nineteen years for the first captain.|It is about a different house ~ She says it is told about every house.|It was in a book she read ~ The book was written by another woman.|there's a sea captain in every house on that hill|She jokes that every house on that hill has this story.",
 "Why are the directories useful for the man?|They can be searched by address|They list people's phone numbers ~ They look like phone books, but they are older than phones.|They show pictures of each street ~ The photographs are somewhere else.|They explain how houses were built ~ The building permits show that.|They're arranged by street|He has only the address, and they are arranged by street.",
 "What mistake do visitors often make?|Using the present house number|Looking up the wrong year ~ 1928 is when the numbers changed.|Forgetting to look at the permits ~ The permits are the next step.|Talking to their neighbours first ~ \"Neighbours\" is a joke about using the wrong number.|The city changed a lot of the house numbers in 1928|The house numbers changed in 1928.",
 "How should the man search for photographs?|By looking for events on his street|By typing in his address ~ She says not to look under his address.|By asking for pictures of captains ~ The captain is a joke.|By going through the building permits ~ The permits have no photographs.|Look for something that happened on your street|People took pictures of parades, fires and floods, and the house may be behind them.",
 "What does the woman advise the man to do first?|Request items from the basement|Read through the directories ~ He reads them while he waits.|Make copies of the film ~ Copies are ready the next day.|Have a coffee and wait ~ Coffee is not allowed inside.|if you want something from downstairs, ask for it first|After four they do not bring anything up, so he should ask first.",
 "What will the man use to get his card?|The documents from his purchase|His driver's licence ~ Nobody says this.|His library card ~ Nobody says this.|A letter from his real estate agent ~ The agent only told him the story.|Would the papers from the house do|The papers from the house show his address."])]),

dict(id="c7", title="Choosing a mattress", intro="You will hear a conversation between a man who sells mattresses and a woman who is shopping for one.", A="am_liam", B="af_jessica", an="Salesman", bn="Customer", secs=[
("""A: Hi there. Lie down on anything you like. Shoes on, shoes off, I don't mind.
B: Thanks. I've been to two other stores, and I've lain on so many of these that I can't tell them apart any more.
A: That's because you're doing what everyone does. You lie on your back for thirty seconds, and you look at the ceiling. How do you actually sleep?
B: On my side. And my husband sleeps on his stomach, like something that fell off a roof.
A: Ha! Then you two want opposite things. On your side, you need something that gives a little at the shoulder. He needs it firm, or his back will bend like a hammock.
B: So which of us wins?
A: Nobody has to. We've got one where each half is different. It costs a bit more, but it's cheaper than a divorce. What are you sleeping on now?
B: It's a spring one. We got it when we were married. So, fourteen years.
A: That's a good long run. After about ten, it's not doing much for you. Do you wake up sore?
B: He does. I just wake up hot. That's my real complaint.
A: Then I'd keep you away from foam. It's very comfortable, but it holds the heat. There's a newer kind with a gel in it that's supposed to stay cool. It does, for about an hour.
B: You're not selling that one very hard.
A: I've got one at home. No, for you, I'd go with springs, and a layer of wool on top. It sounds warm, but it's the opposite. It lets the air through.
B: Wool. That's the last thing I'd have picked. Can I try it?
A: It's this one. Now, do it properly. On your side, and stay there for ten minutes. I'll go away.
B: Ten minutes! I might fall asleep.
A: Then it's a sale. Seriously, though, even that's only a rough idea. That's why you get a hundred nights at home. If you don't like it, we'll take it back.
B: For a full refund?
A: Less the pickup, which is eighty. But don't return it in the first three weeks. Your body's used to the old one, and it'll complain. I won't even talk to people before day twenty-one.
B: And after the hundred nights?
A: There's a ten-year guarantee, for things like broken springs. But there's one rule. You have to have a cover on it. If there's a stain, even a small one, it's finished. They won't look at it.
B: We've got two kids and a dog.
A: Then get two covers. I'll give you the first one. And could I ask you to bring your husband in? I've had people choose for each other. It never ends well.
B: He'll say that he can sleep on anything.
A: They all say that. And then I get the phone call.""",
["What does the man say about the way most people test mattresses?|It does not match how they sleep|It takes much too long ~ It takes only thirty seconds.|It damages the mattresses in the store ~ He says shoes are fine.|It works only for couples ~ Nobody says this.|How do you actually sleep?|People lie on their backs and look up, but they do not sleep that way.",
 "What is the woman's main problem with her old mattress?|She gets too warm at night|She wakes up with a sore back ~ Her husband wakes up sore.|She finds it too firm ~ Nobody says this.|She thinks it is too old ~ It is fourteen years old, but heat is her complaint.|I just wake up hot|\"That's my real complaint\" means her main problem: she gets hot.",
 "What does the man suggest about the gel mattress?|It does not work as well as claimed|It is the best one for the woman ~ He tells her not to buy it.|It is too expensive for most people ~ He does not give a price.|It is more comfortable than wool ~ He does not compare them.|It does, for about an hour|It stays cool for only about an hour.",
 "What surprises the woman about the mattress he recommends?|The material on top of it|The number of springs in it ~ Nobody says this.|The length of its guarantee ~ It is ten years, and she is not surprised.|The price of each half ~ That is the one with two different halves.|That's the last thing I'd have picked|Wool! She thought it was too hot, but it lets the air through.",
 "Why should customers wait three weeks before returning a mattress?|They need time to get used to it|They will get a larger refund ~ The pickup always costs $80.|They have to pay for the pickup ~ They always pay it. It is not the reason.|They must try it for a hundred nights ~ A hundred nights is the total time.|Your body's used to the old one|The body is used to the old one, so it needs time.",
 "What could cause the guarantee to be refused?|A mark on the surface|A broken spring ~ The guarantee is for problems like this.|Having a dog in the house ~ The dog is not the problem. A stain is.|Using more than one cover ~ He tells her to get two.|If there's a stain, even a small one, it's finished|Even a small stain ends the guarantee."])]),

dict(id="c8", title="Joining a car-share", intro="You will hear a conversation between a woman who works for a car-sharing service and a man who is thinking of joining.", A="af_bella", B="am_puck", an="Representative", bn="Customer", secs=[
("""A: Hi! Have you used a car-share before?
B: No, but I'm about to sell my car. Or rather, my mechanic's about to buy it from me for parts. So I'm looking at my options.
A: Well, you've come at a good time. How often do you drive?
B: To be honest, hardly ever. Groceries on the weekend, and I take my dad to his appointments every second Wednesday. I take the train to work.
A: Then you're just the person we had in mind. There are two kinds of cars, and it's worth knowing the difference. The blue ones, you pick up and leave anywhere in the zone. You pay by the minute. The white ones have a home. You book them by the hour, and you bring them back to the same spot.
B: So blue for one way, and white for there and back.
A: Pretty much. For your dad's appointments, I'd take a white one. If you leave a blue one outside the clinic, somebody else can drive off in it.
B: And then I'm standing there with my father. Right. And what does it cost to join?
A: It's a one-time fee of thirty-five dollars. There's no monthly charge, unless you drive more than about ten hours a month. Then there's a plan that saves you money. You wouldn't need it.
B: What about gas?
A: It's included. There's a card in the glove box. If it gets below a quarter of a tank, we ask you to fill it up, and we give you twenty minutes free for your trouble.
B: And insurance?
A: Also included, but there's a thousand dollars that you'd be responsible for if there's an accident. You can bring that down to zero for a dollar a trip. I always tell people to do it. I backed into a pole in my first week.
B: You did?
A: In the company parking lot. In front of my boss. Anyway, the thing that catches people out isn't accidents. It's being late. If you've booked a white one until three, and you turn up at three twenty, there might be someone standing there in the rain. So it's a fifty-dollar charge, and that goes to the person who was waiting.
B: That seems fair, actually. Can you extend it, if you're stuck?
A: In the app, up until the last minute, as long as nobody's booked it after you. With a doctor, I'd just add an extra hour at the beginning. If you bring it back early, you only pay for half of what's left.
B: That's good to know. They're never on time. Now, my dad uses a walker. Would that fit?
A: In the white ones, easily. In the blue ones, you'd have to put a seat down. And if he ever needs a wheelchair, there are two vans, but you have to ask for those three days ahead.
B: Okay, I'm convinced. What do you need from me?
A: Your licence, and permission to look at your driving record. If there's nothing serious on it for the last two years, you'd be approved by tomorrow.
B: I got a parking ticket in the spring.
A: Parking doesn't count. If it did, I'd have to fire myself.""",
["Why is the man interested in car-sharing?|He will soon be without a car|He drives to work every day ~ He takes the train.|His mechanic recommended it ~ The mechanic is buying the car for parts.|He wants to earn money from his car ~ Nobody says this.|I'm about to sell my car|He is selling his old car.",
 "Why does the woman recommend a white car for the appointments?|It will still be there when he returns|It can be left anywhere in the zone ~ That is a blue car.|It is cheaper than a blue one ~ She does not compare the prices.|It is the only kind that has insurance ~ Both kinds have insurance.|somebody else can drive off in it|Another person can drive away in a blue one.",
 "What does the man have to pay to become a member?|A single payment of $35|A payment of $35 every month ~ She says there is no monthly charge.|A dollar for every trip ~ A dollar is for extra insurance, if you want it.|A deposit of a thousand dollars ~ That is what you pay after an accident.|It's a one-time fee of thirty-five dollars|\"One-time fee\" means one payment.",
 "According to the woman, what causes trouble for most members?|Returning a car late|Having an accident ~ She says accidents are not the main problem.|Forgetting to buy gas ~ If the tank is low, you get free minutes.|Backing into poles ~ That is her own story.|It's being late|\"The thing that catches people out isn't accidents. It's being late.\" The \"not\" part is a trap.",
 "What does the woman suggest for medical appointments?|Booking more time than he expects to need|Extending the booking at the last minute ~ It works only if nobody has booked after you.|Asking for a van three days ahead ~ The van is for a wheelchair.|Leaving an hour earlier than usual ~ The extra hour is in the booking.|I'd just add an extra hour at the beginning|Doctors are often late, so book an extra hour.",
 "What does the woman imply at the end?|She has had many parking tickets|She checks people's parking records ~ She says parking does not count.|She might lose her job ~ This is a joke.|She thinks the man will not be approved ~ The opposite: he will probably be approved.|If it did, I'd have to fire myself|\"I'd have to fire myself\" means she has many parking tickets."])]),

dict(id="c9", title="Preparing for a cooking contest", intro="You will hear a conversation between a man who organizes a food fair and a woman who wants to enter a contest.", A="am_onyx", B="af_nova", an="Organizer", bn="Contestant", secs=[
("""A: Hello! Are you here to enter, or to eat?
B: To enter, I think. My friends have been pushing me to do it for years. It's for the pie contest.
A: Wonderful. We've had fifty-two sign up so far. Do you know which group you'd be in?
B: I didn't know there were groups.
A: There are three. Fruit, cream, and what we call open, which is everything else. Last year, a man won it with a pie made of green tomatoes.
B: Mine's apple. But it has cheese in the crust. Does that make it open?
A: No, it goes by the filling. So you're in fruit. I should tell you, that's the crowded one. More than half of them are in there.
B: Oh, dear. And half of those are apple, I suppose.
A: Fewer than you'd think. People are scared of apple, because everyone's grandmother made one. If yours is good, the judges will remember it.
B: So what are they actually looking for?
A: It's out of a hundred. Taste is forty. The crust is thirty, and people forget that. They put all their love into the filling, and it's soggy underneath. Then there's twenty for how it looks when it's cut, not before. And ten for the name.
B: Ten points for the name?
A: It's a fair. We like to have fun. Last year's winner was called Pie of the Storm.
B: That's awful. I'd better start thinking. Now, do I bring it already baked?
A: Yes, baked that same morning, and you bring two. One's for the judges, and the other gets sold by the slice, for the food bank. They have to be the same, because people will ask for the winner.
B: Two. I've only got one good dish.
A: Use the foil kind. In fact, we insist on it. We used to get beautiful old dishes, and half of them went home with the wrong person. There were tears.
B: I can imagine. And what time?
A: Between nine and ten thirty, at the back door of the hall. The judging's at eleven, and it's closed. No family, no phones. The doors open to everyone at one, and the prizes are at three.
B: So I could go home in between.
A: You could, but I'd stay. The judges write a comment on each one, and they put them out at one o'clock. For a lot of people, that's worth more than the ribbon.
B: I'd be terrified to read it.
A: They're kind. They're also honest. Now, I need a list of what's in it. Everything, even the butter. If you leave something out, and somebody gets sick, I'm in real trouble. We had to take out a very good pie last year, because she forgot to mention the walnuts.
B: There's a spoon of rum in mine.
A: Then write down rum, and I'll put a little star beside it, so that nobody gives it to a child. The entry's ten dollars, and today's the last day for that. From tomorrow on, it's twenty.
B: Then here's ten. And could you write down a name for now, and let me change it?
A: Up until the day before. What shall I put?
B: Put, Don't Tell My Grandmother.
A: I wouldn't change a thing.""",
["Why will the woman's pie be in the fruit group?|The filling is made with apples|The crust contains cheese ~ The cheese in the crust does not matter.|The open group is already full ~ Nobody says this.|It is the smallest group ~ It is the biggest group.|it goes by the filling|The group depends on the filling, not the crust.",
 "What does the man say about apple pies?|They can do well because few people enter them|They are the most common kind in the contest ~ \"Fewer than you'd think.\"|They are usually too much like Grandmother's ~ That is why people are afraid.|They have never won the contest ~ Nobody says this.|Fewer than you'd think|People are afraid of apple, so a good one is remembered.",
 "What part of the score do people often overlook?|The quality of the crust|The taste of the filling ~ The opposite: everybody thinks about the filling.|The name of the pie ~ It is ten points, but he does not say people forget it.|The look of the whole pie ~ The look counts when the pie is cut.|The crust is thirty, and people forget that|The crust is thirty points, and people forget it.",
 "Why must contestants use foil dishes?|Good dishes were often lost|They are easier to clean ~ Nobody says this.|They keep the crust from getting soggy ~ A soggy crust is a different problem.|They hold enough for two pies ~ She needs two separate pies.|half of them went home with the wrong person|Good dishes went home with the wrong person.",
 "Why does the man advise the woman to stay after dropping off her pies?|She could read the judges' opinions|She could watch the judging ~ The judging is closed.|She has to be there for the prizes at one ~ The prizes are at three.|She must help to sell the slices ~ Nobody says this.|The judges write a comment on each one|The judges' comments come out at one o'clock.",
 "What does the man think of the name the woman gives?|He likes it very much|He thinks it is too long ~ Nobody says this.|He thinks she should change it ~ He means do not change it.|He finds it awful ~ She said \"awful\" about last year's name.|I wouldn't change a thing|\"I wouldn't change a thing\" means it is perfect."])]),

dict(id="c10", title="The heating system", intro="You will hear a conversation between a building manager and a tenant who has just moved in.", A="af_kore", B="am_michael", an="Manager", bn="Tenant", secs=[
("""A: Hi, it's Colette, from downstairs. You left a message about the heat?
B: Yes, thanks for coming up. I can't figure it out. The living room's like an oven, and I can see my breath in the bedroom.
A: That's this building, I'm afraid. It was built in 1964, and it hasn't changed its mind since. Let me show you how it works. You see the dial on the wall?
B: I've had it up to twenty-eight.
A: Turn that down. That only controls the living room. There's a thermometer in it, and when this room's warm enough, it shuts off everything. So the higher you set it here, the more you cook in here, and the bedroom never catches up.
B: But if I turn it down, won't the bedroom get even colder?
A: You'd think so. But look at the heaters themselves. Each one's got a little lever on the end. Open means the heat comes out, and closed means it goes on to the next room. Yours is wide open here, so nothing's left by the time it gets to the bedroom.
B: So I should close this one.
A: Halfway. If you close it all the way, the pipes start banging, and I'll get a call from the lady below you. She's lovely, but she calls.
B: Halfway. And the bedroom, all the way open.
A: That's it. And then leave it alone for a day. It's hot water, not electricity, so it takes hours to change. People fiddle with it every ten minutes, and it drives them crazy.
B: That's exactly what I've been doing. What about this? There's a kind of a gurgling sound at night.
A: That's air in the pipe. It'll keep the heater from filling up, so that could be part of your trouble. There's a tiny valve on the side. You put a cloth under it, and you turn it with this key until it hisses. When water comes out, you close it.
B: Do I do that, or do you?
A: I'll do this one, and you watch. After that, you can do it yourself. Once, in the fall, is enough. Keep the key in the kitchen drawer. I've given out nine of them this year.
B: Understood. And is the heat included in the rent? The last place charged me separately.
A: It's included, but it's only on from the first of October to the end of April. If there's a cold week in May, you're on your own.
B: Could I use one of those little electric heaters?
A: One, yes. Not two. The wiring's as old as the pipes. If you plug one in, don't run the kettle on the same side of the kitchen.
B: What happens?
A: The lights go out on the whole floor, and everybody finds out who the new person is.
B: Ha! Good to know. And the windows? There's a bit of a draft in here.
A: I'm glad you mentioned it. Don't put plastic over them. The landlord's replacing them in the spring, floor by floor, and he wants to see what they're like. I've got some heavy curtains in storage that you could have until then.
B: Really? That'd be great.
A: They're brown. They're very brown. But they work. I'll bring them up after supper.""",
["What had the man been doing wrong?|Setting the living room too high|Leaving the bedroom window open ~ There is a draft, but no window was open.|Turning off the heat at night ~ The noise at night is air in the pipe.|Closing the lever in the living room ~ The opposite: it was wide open.|Turn that down. That only controls the living room|At 28, the living room gets hot and the heat stops everywhere.",
 "Why shouldn't the man close the living room heater completely?|It would make a noise|It would freeze the pipes ~ Nobody says this.|It would make the bedroom colder ~ The opposite: more heat would go to the bedroom.|It would use more electricity ~ It is hot water, not electricity.|the pipes start banging|The pipes would bang, and the lady below would call.",
 "What should the man do after adjusting the levers?|Wait a day before changing anything|Check the temperature every ten minutes ~ This is what makes people crazy.|Turn the dial back up to twenty-eight ~ She tells him to turn it down.|Call the manager the next morning ~ Nobody says this.|leave it alone for a day|Hot water needs many hours, so wait a day.",
 "What does the gurgling sound tell them?|There is air inside the pipe|There is a leak behind the wall ~ Nobody says this.|The water is too hot ~ Nobody says this.|The key has been lost ~ She has a key for him.|That's air in the pipe|It is air in the pipe, and you let it out with the key.",
 "What does the woman say about electric heaters?|Only one should be used at a time|They are not allowed in the building ~ One is allowed.|They must be plugged in near the kettle ~ The opposite: not on the same side as the kettle.|They are included in the rent ~ The building's heat is included.|One, yes. Not two|One is fine. With two, the lights go out.",
 "What does the woman offer the man?|Something to cover the windows|Some plastic for the windows ~ She says not to use plastic.|New windows before the winter ~ The new windows come in the spring.|A better heater from storage ~ She brings curtains from storage, not a heater.|I've got some heavy curtains in storage|She has heavy brown curtains for him."])]),
]
