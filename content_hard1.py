# Exam-level sets. Every wrong option reuses something said in the recording.
# Question: text | correct | wrong ~ why it is a trap | wrong ~ why | wrong ~ why | evidence | explanation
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
["What is the woman unhappy about?|The appearance of an item she bought|How the delivery was handled ~ The drivers were lovely and came on time.|The time it took for her order to arrive ~ She says they came right on time.|The way a salesperson spoke to her ~ The salesperson showed her a sample. She does not complain about him.|what's sitting in my living room is practically blue|The colour is the problem, not the delivery. \"I wouldn't call it an issue with the delivery\" removes the first trap.",
 "Why did the woman take a cushion outside?|To rule out one explanation|To show it to her sister ~ Her sister saw it too, but that was not the reason.|To put it in her car ~ The cushion is in her car now, but that came later.|To let it dry in the sun ~ Nobody says it was wet.|I thought of that, so I carried a cushion out to the balcony|She wanted to be sure the store lights were not the reason. \"Rule out\" means to show that something is not the cause.",
 "What does the man imply about the store?|It may be responsible for the problem|Its lights should be replaced ~ He mentions the lights as a possible reason, not as something to replace.|It rarely gets complaints like this ~ The opposite: \"We do hear that now and then.\"|It no longer sells that fabric ~ He gives the fabric code. He does not say it is gone.|that's on us|\"That's on us\" means it is our fault. He says \"if\", so the store \"may\" be responsible."]),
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
["Why does the woman not want a refund?|She would have no place to sit|She would have to wait a week for it ~ The money comes by the end of the week, but that is not her reason.|She still likes the blue one better ~ She only agrees to keep it for now.|She has already given it to her nephew ~ She gave away her old sofa, not this one.|And then I'm sitting on the floor|She gave her old sofa to her nephew, so she would have nothing to sit on.",
 "What changes the woman's mind about waiting?|Keeping the present sofa in the meantime|Getting the new one in three weeks ~ Her guests come in three weeks. The sofa takes five or six.|Not having to pay for the new cover ~ She must keep the cover on. It is not a cost.|Finding out the factory is not busy ~ He says six weeks if they are busy.|You could hang on to the blue one until the new one shows up|\"Hang on to\" means keep. She thought she had to return it right away.",
 "What does the woman suggest about her father-in-law?|He might spill something|He prefers sitting in an armchair ~ She will put him there. She does not say he likes it.|He would be hard to explain things to ~ \"A hard time explaining\" is about the head office.|He is not staying with them ~ He is one of the four guests.|You haven't met my father-in-law|She is answering his comment about wine. She jokes that her father-in-law is that kind of guest."]),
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
["What will the man send to the woman?|A sample for her to approve|A written promise about the colour ~ The factory will not promise the colour in writing.|A new cushion for her sofa ~ The cushion was in the first part.|A letter from the factory ~ The factory mails fabric, not a letter.|I'll have them mail me a piece of the actual fabric|He will send a piece of the real fabric, so she can say yes or no before they cut it.",
 "Until when can the woman cancel her order?|Until work on the sofa begins|Until the end of the six weeks ~ Six weeks is the time to make it.|Until ten days from today ~ Ten days is the time for the sample to arrive.|Until the sofa is delivered to her ~ After they cut the fabric, it is too late.|Up until they cut the fabric|\"Cut the fabric\" becomes \"work begins\". The condition comes at the end of what he says."])]),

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
["What problem is the man having with his new glasses?|He misjudges where things are|He cannot read small print ~ The opposite: he can read tiny print now.|He sees everything as blurry ~ She asks if things are blurry, and he says no.|He finds that they have cracked ~ His old glasses have a crack.|the floor isn't where I expect it to be|The floor is not where he expects it, so he judges distance badly.",
 "Why is the man unwilling to wait longer?|His job depends on his eyesight|His old glasses are broken ~ They have a crack, but he still uses them to drive.|He was hurt when he fell at the bank ~ Only his pride was hurt.|He was told to come back in a week ~ He was told to get used to them. Nobody said a week.|I drive a school bus|He drives a school bus, so he must see well.",
 "Why does the woman ask about progressives?|To find out if he is used to that type|To sell him a better type ~ She is not selling anything here.|To check if he has a reading problem ~ The \"reading part\" is a part of the lens.|To learn how old his last pair is ~ Six or seven years is how long he has used this type.|are these your first progressives|A first pair often causes headaches. He has used this type for years, so the glasses are the problem."]),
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
["What is wrong with the glasses?|The lenses were not positioned correctly|The lenses are not strong enough ~ She says \"The strength is right\".|The frames are too tight on his nose ~ That was a different pair, and he did not choose it.|The doctor wrote down the wrong numbers ~ The prescription is perfect.|the centres are off|\"Off\" means in the wrong place. The strength is right, but the centres are too low.",
 "What does the man say in defence of the employee?|The late change was his own decision|The first pair had also been comfortable ~ The opposite: they pinched his nose.|The paperwork had taken too long ~ He says the paperwork was already done.|The holidays made everyone busy ~ The woman says this about the first order.|I was the one who switched|\"To be fair\" means he wants to be honest: he changed the frames himself.",
 "What does the woman suggest about the five days?|It could be sooner|It might become three weeks ~ Three weeks was the last time, over the holidays.|It depends on the holidays ~ The holidays are finished.|It would cost extra ~ She says \"at no charge\".|I'd rather promise you that, and call you early|She gives a safe number and hopes to call him earlier."]),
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
["What will the man use for driving this week?|A borrowed pair made for him today|His old pair with a new lens ~ That lens is not made any more.|His new pair until they are remade ~ They are not safe for driving, and the lenses will be changed.|A pair from the hardware store ~ He only goes there while he waits.|I could lend you a plain pair|\"Lend\" means give for a short time. She makes them in an hour.",
 "What does the woman want the man to do when he returns?|Test the glasses before he leaves|Wait a week and then call her ~ The opposite: \"not a week later\".|Pay for the pair that he borrowed ~ She says \"Nothing. Just bring them back.\"|Have his eyes measured once more ~ She measures him right now.|walk up and down the stairs a few times|He must try them on and use the stairs before he leaves."])]),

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
["Why does the man have to move his things?|A relative is going to use the space|His garage is too small for thirty guitars ~ The garage is not too small. It will be used for something else.|His landlord does not allow repairs ~ That rule was at another storage company.|He has rented a studio downtown ~ He rented the bench because of the move, not the other way round.|we're turning that into a suite for my mother-in-law|His mother-in-law will live there. \"A relative\" replaces \"mother-in-law\".",
 "What does the man say about the rule against working there?|It is not a problem for him|It is the reason he left another place ~ He never rented there.|It is different from the other company's ~ She says \"We're the same.\"|It is unfair to small businesses ~ He does not say this.|I've already found a bench to rent in a shared studio|He has a place to work already. \"That's all right\" means no problem.",
 "What worries the man the most?|Being responsible for other people's property|Paying too much for the insurance ~ Insurance is the reason for the rule about work.|Losing the wood that he collected ~ He has wood, but it is not his main worry.|Finding enough time to finish all of his repairs ~ The time limit is for moving out.|which is what keeps me up at night|\"Keeps me up at night\" means it worries him. The guitars belong to customers."]),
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
["How much will the man most likely pay each month?|$139|$95 ~ This is the regular unit. It gets too hot for wood.|$199 ~ This is the bigger unit, over his limit.|$150 ~ This is his limit, not a price.|A five by ten is a hundred and thirty-nine a month|The small unit with climate control is $139. You hear four numbers, so note what each one is for.",
 "What mistake does the woman say people often make?|Paying for space they do not use|Choosing a unit that is too small ~ She says the mistake is the opposite.|Moving across the hall too often ~ Moving across the hall is her suggestion.|Forgetting to cancel their membership ~ The gym is the man's joke about himself.|They rent a big one, half fill it|They rent a big unit, fill half of it, and never change it.",
 "What does the woman advise the man to do?|Move his guitars before nine o'clock|Leave the building by eleven ~ Eleven is when the gate closes. Her advice is about the elevator.|Use the stairs to go down only ~ She says going down is even worse.|Arrive when the gate opens at six ~ Six is only the opening time.|I'd plan around it if I were you|The elevator stops at nine. \"Plan around it\" means plan your time with that in mind."]),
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
["What does the woman say about her company's insurance?|It would be of no use to him|It would cover up to $2,000 of guitars ~ The limit is $2,000, but instruments are not covered at all.|It must be bought with the unit ~ She tells him to call his own company.|It is cheaper than his own policy ~ She does not compare prices.|I'd be taking your money for nothing|Her insurance does not cover instruments. The $2,000 limit is the trap.",
 "What does the man decide to do?|Keep the instruments at home overnight|Start renting on the thirtieth ~ If he starts on the thirtieth, he loses the discount.|Ask his wife before he pays ~ He pays at once.|Think about the offer for a few days ~ He says \"I'm not thinking.\"|I could leave them in my living room for a night|To get the discount he starts on the first, so the guitars stay home for one night."])]),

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
["How does the man know the suit is not his?|By its pattern and its size|By the number on the ticket ~ The ticket number was right. That is the problem.|By its colour ~ Both suits are navy.|By the label with another name ~ The label showed the size, not a name.|mine's navy with a very thin stripe|His suit has a thin stripe, and these trousers are too small. The colour is the same, so colour is a trap.",
 "What does the woman think has happened?|Two orders were mixed up elsewhere|She gave him the wrong ticket on Monday ~ She says it happened at the plant, not in the shop.|Another customer ruined his suit ~ Nobody says it was ruined.|The suit has not been cleaned yet ~ He got a text that it was ready.|the tickets have been switched. It must have happened at the plant|The tickets were switched at the cleaning plant. \"Elsewhere\" means in another place.",
 "When does the man need the suit?|On Friday evening|On Saturday, for the wedding ~ He rented something for the wedding.|On Saturday, for his speech ~ The speech is at the wedding, and he has rented clothes for that.|On Wednesday, at lunch ~ Today is Wednesday.|there's a dinner the night before|The dinner is the night before Saturday, so it is Friday. You must work it out."]),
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
["What explains the mistake?|Two numbers looked alike|The woman's son misread a name ~ Her son was at the counter, but the numbers were the problem.|Two customers have the same suit ~ One suit has a stripe and one is plain.|A regular customer came too early ~ He came yesterday at closing time.|Six oh eight, six eighty|608 and 680 look alike. This is a typical number trap.",
 "How does the man feel when he says \"That's reassuring\"?|Worried|Comforted ~ This is the normal meaning of the word, but he means the opposite.|Amused ~ He is not joking. He is worried.|Grateful ~ Nobody has helped him yet.|That's reassuring|He is being sarcastic. She said people find out three weeks later, so he is not calm at all.",
 "Why does the woman doubt that the other customer is travelling?|He does his job at home|He would have packed another suit ~ Packing the suit was the man's idea.|He was in the store this morning ~ He was there yesterday, not this morning.|He always answers his phone ~ He did not answer just now.|He told me he works from home|He works from home, so he is probably not away."]),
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
["Why does the man refuse the woman's first offer?|His mother would notice the difference|He does not want an old suit ~ He does not mention age.|He has already rented one ~ He rented one for the wedding, but he does not use this as a reason.|The suits have not been cleaned for a year ~ She says nobody came back for them.|my mother would spot it from across the street|\"Spot\" means notice. His mother loves that stripe.",
 "What will the man do tomorrow?|Stop by the shop after work|Meet the woman during his lunch hour ~ He used his lunch today. Tomorrow he has clients.|Drive with her to Eastwood ~ She would go alone, and only if she needs to.|Wait for a call at his parents' house ~ That number was on the ticket by mistake.|I could swing by on my way home|\"Swing by\" means visit quickly. He finishes at 4:30 and the shop is open until six."])]),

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
["What is the purpose of the event?|To honour a co-worker who is leaving|To celebrate the clinic's twenty-sixth year ~ Twenty-six years is how long she has worked there.|To welcome a new grandchild ~ She has a grandson in New Zealand. She is going to visit him.|To surprise a woman's husband ~ Her husband does not know yet, but the party is not for him.|It's a goodbye party for a woman I work with|It is a goodbye party for a colleague.",
 "Why can't the party be on Friday?|The guest of honour has other plans|The school offers a pasta course then ~ The pasta course is on Thursdays.|She is flying to New Zealand that day ~ She will be on a plane by Monday.|The clinic stays open late that night ~ The late night at the clinic is Wednesday.|her kids have already planned something|Her children have planned something for Friday.",
 "What day do the speakers settle on?|Wednesday|Thursday ~ She wanted Thursday first, but there is a pasta course.|Friday ~ Her children have plans that day.|Monday ~ She will be on a plane.|I think it'll have to be|Every other day was rejected. \"I think it'll have to be\" means yes, Wednesday."]),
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
["Why does the man advise against sushi?|It does not suit a social event|It is not very popular ~ He says it is the most popular one.|It takes longer than the others ~ He says it is fussy. He does not say it is longer.|It costs more than they have ~ It is $70. That is cheaper than the market dinner.|For a party, you want people talking|Everybody goes quiet and looks at their rice. \"Steer you away\" means advise you not to.",
 "Which event does the woman choose?|The market dinner|The Thai dinner ~ Her colleague loves it, but some people can't eat spicy food.|The sushi class ~ The man told her not to choose it.|The bread workshop ~ That is the workshop he asked about at the start.|Let's do the teams|She does not say the name. \"The teams\" means the market dinner, because only that one is done in teams.",
 "What does the man point out about the price?|One guest does not have to pay|The group has more than enough money ~ It is enough for Thai food, not for this one.|The cost is lower for ten people ~ Ten is the number for one free person, not a lower price.|The woman must pay the difference herself ~ She offers to pay it herself.|With ten or more, one person's free|One person is free in a group of ten or more: 11 x $85 = $935."]),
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
["What must the woman do today?|Pay to reserve the kitchen|Decide whether to bring wine ~ She can decide that night.|Send a list of allergies ~ She has until a week before, and she already told him.|Get a cheque from the clinic ~ A cheque is too slow, so she changes her mind.|The thing I can't leave until later is the deposit|The deposit can't wait, so she pays now with her own card.",
 "Why should the man not call the clinic?|It could spoil the surprise|The clinic closes before seven ~ Seven is closing time. It is not about the phone.|Nobody there answers the phone ~ The opposite: the guest of honour answers it.|The staff are not allowed personal calls ~ Nobody says this.|She's the one who picks up the phone|The guest of honour answers the phone there."])]),
]
