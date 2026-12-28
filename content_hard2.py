# Same format as content_hard1.py
SETS = [
dict(id="h6", title="Airport parking", intro="You will hear a conversation between a man and a woman at an airport parking office. The man has just returned from a trip.", A="af_jessica", B="am_onyx", an="Attendant", bn="Traveller", secs=[
("""A: Good evening. Did you have a good trip?
B: I did, until about ten minutes ago. The machine at the exit wants a hundred and ninety-six dollars, and I booked a space online for eighty-four.
A: Okay. Have you got the booking with you?
B: It's right here. Economy lot, seven days, paid in advance.
A: And how long were you actually away?
B: Eight days, because they cancelled my flight home last night. So I was expecting to pay a bit more. I'm not trying to get out of that. But that's a day. That's not a hundred and twelve dollars.
A: No, it isn't. Where did you leave the car?
B: In the lot, by a pole with a four on it. A blue four.
A: Ah. Economy is the green signs. Blue is the daily lot.
B: But I followed the arrows! It was five in the morning, it was pouring rain, and the entrance said economy, clear as day.
A: Was that the one by the gas station? They've had it closed off since the beginning of the month. They're repaving. I bet they sent you around to the next gate, and nobody told you that it wasn't the same lot.
B: There was a man in an orange vest, waving a flashlight. I went where he waved.
A: That'd be it. You're not the first, and I don't suppose you'll be the last.""",
["What does the man think is unfair?|The amount he is being charged|Having to pay for an extra day ~ He says \"I'm not trying to get out of that.\"|Paying for parking in advance ~ He only says that he paid in advance.|Being charged for a cancelled flight ~ His flight was cancelled, but he is not complaining about that.|That's not a hundred and twelve dollars|He agrees to pay for one more day, but not $112 more.",
 "Why was the man charged more than he expected?|He parked in a different area|He stayed eight days instead of seven ~ He did stay one more day, but that is only $12.|He lost his online booking ~ He has the booking with him.|He arrived before the lot had opened ~ He came at five in the morning, but that is not the reason.|Economy is the green signs. Blue is the daily lot|He parked in the daily lot (blue), not in economy (green).",
 "What does the woman suggest about the man in the vest?|He caused other drivers the same trouble|He was not an airport employee ~ She does not say this.|He told drivers which lot they were entering ~ The opposite: nobody told the drivers.|He should have closed the gate ~ The gate was closed for repaving.|You're not the first|\"You're not the first\" means other drivers had the same problem."]),
("""B: So can you just charge me the economy rate?
A: I'd like to. The trouble is, the daily lot's run by a separate company. We share the booth, but we don't share the money. I can take off your eighty-four, since that was never used. That'd bring it down to a hundred and twelve.
B: So I'd still be paying double, more or less, because of somebody else's roadwork.
A: Let me finish. That's what I can do on my own. For anything more, I need a supervisor, and she's gone home. What I'd do, in your shoes, is pay the one twelve now, and put in a claim.
B: And how often do those work?
A: For this? I've sent in about a dozen this month, and I haven't heard of one being turned down. You'd get it back on your card, less the one extra day. That's twelve dollars.
B: And if I refuse to pay?
A: Then I can't raise the gate, and you're sleeping in your car.
B: It's been that kind of a week. All right. How long does it take?
A: They say up to thirty days. It's usually more like ten.
B: And I suppose there's a form.
A: There's always a form. But I'll fill in most of it for you. All I need is your booking number, and something that shows when you got here. The ticket you took at the gate would do.
B: That's still in the car. On the dashboard, if my wife hasn't cleaned.""",
["Why can't the woman charge the economy rate?|Another business operates that lot|Her supervisor told her not to ~ Her supervisor has gone home and said nothing.|The man did not use his booking ~ That is why she takes off the $84.|The roadwork has raised the price ~ The roadwork caused the mistake, not the price.|the daily lot's run by a separate company|\"Run by\" means managed by. The daily lot belongs to another company.",
 "If the claim is accepted, how much will the extra day cost the man?|$12|$84 ~ This was the first booking.|$112 ~ He pays this now, and gets most of it back.|$100 ~ This is what he gets back (112 - 12).|less the one extra day. That's twelve dollars|\"Less\" means minus. He pays only $12 for the extra day.",
 "What does the woman say about claims like the man's?|They have a good chance of success|They normally take a full month ~ Officially up to 30 days, but usually about ten.|They are too much trouble for most people ~ She fills in most of the form for him.|They are often turned down at first ~ She says none was turned down.|I haven't heard of one being turned down|She has not heard of one being refused, so his chance is good."]),
("""A: While you're getting that, could you take a picture of the pole, too? With the number. It helps them see which row you were in.
B: Sure. Though it's pitch dark out there.
A: Use your flash. It doesn't have to be pretty.
B: Okay, here's the ticket. Five oh six in the morning, on the ninth. And here's the photo. You can sort of see my thumb.
A: That's fine. Now, sign at the bottom. And put down an email address you actually check. They only write once, and if you don't answer in fourteen days, they close the file.
B: Really? Then I'd better give you my wife's. I've got four thousand unread messages.
A: Whatever works. I'll scan it tonight, and send it off with the others.
B: Thank you. I came in here ready to bang on the counter, you know.
A: You'd have been the third one today. The last one did bang on it. He hurt his hand.
B: Ha! Well, I'd rather fill out a form. So I pay you, and then the machine will let me out?
A: Don't go back to the machine. It'll ask you for the whole amount again. I'll give you a paper pass, and you show it to the camera at the far gate. That's the one on the left.
B: The left. And there's nobody there in an orange vest?
A: Not at this hour. Oh, and next time, when you book, there's a box you can tick for text alerts. They'd have told you about the closure.
B: I saw that box. I thought it was just advertising.""",
["Why does the man give his wife's email address?|He might miss a message sent to his|She made the original booking ~ Nobody says this.|She will fill out the rest of the form ~ The woman fills in the form.|He does not have an email account ~ He has an account, but it is full of unread mail.|I've got four thousand unread messages|He has 4,000 unread messages, so he could miss the email.",
 "How will the man leave the parking lot?|By showing a pass at a different gate|By paying again at the machine ~ She says \"Don't go back to the machine.\"|By following a man with a flashlight ~ Nobody is there at this hour.|By entering his booking number ~ The booking number is for the form.|you show it to the camera at the far gate|He shows a paper pass to the camera at the far gate, on the left."])]),

dict(id="h7", title="The moving truck", intro="You will hear a conversation between a woman and a man at a truck rental company. The woman is moving to a new home.", A="am_adam", B="af_aoede", an="Clerk", bn="Customer", secs=[
("""A: Morning. Picking up?
B: Yes. It's under Kowalski. A twenty-foot truck, for the day.
A: Kowalski. I've got you. Except that it says here a fifteen-foot.
B: No, that can't be right. I talked to somebody on the phone, and we went through it room by room. He said a fifteen would never hold a three-bedroom house.
A: He's right about that. When was this?
B: Two weeks ago. And then I called back a few days later to change the time, because I'd put down nine, and the movers could only come at eight.
A: That might be where it went wrong. If they cancelled the first one and made a new one, somebody could have clicked on the wrong size. I'm not saying that's an excuse.
B: So do you have a twenty?
A: I did. It drove off about fifteen minutes ago. It's the last weekend of the month, so everything's spoken for.
B: Oh, this is a nightmare. I've got two men sitting in my driveway, and they charge by the hour, whether they're lifting anything or not.
A: I understand. Let me see what I've got out in the yard. When do you have to be out of the house?
B: The new owners get their keys at four. But I promised I'd have the floors washed before that, so I really want the last box gone by two.""",
["What is the problem with the woman's reservation?|It is for a smaller vehicle|It is for the wrong time ~ She changed the time herself, and it is correct.|It was cancelled two weeks ago ~ She made the booking two weeks ago.|It is under a different name ~ He finds her name: Kowalski.|it says here a fifteen-foot|She asked for a 20-foot truck, but the booking says 15.",
 "When did the error most likely happen?|When she phoned to make a change|When she described the size of her house ~ That man gave her good advice.|When another customer took her truck ~ The last 20-foot truck left 15 minutes ago, but the mistake was earlier.|When she arrived this morning ~ This morning they only found the mistake.|That might be where it went wrong|When she called to change the time, somebody made a new booking with the wrong size.",
 "Why is the delay costing the woman money?|She has to pay people who are waiting|She must pay the new owners after four ~ Four is when the new owners get the keys.|She has hired someone to wash the floors ~ She promised to wash the floors herself.|She has to rent the truck by the hour ~ The truck is for the day. The movers are by the hour.|they charge by the hour, whether they're lifting anything or not|The movers are paid by the hour, even when they wait."]),
("""A: Okay, here's where we are. I could give you the fifteen, and you'd do it in two trips. How far is it?
B: It's in Squamish. About an hour each way.
A: Then forget it. You'd be driving until midnight. The other thing I've got is a twenty-six.
B: Feet? I've never driven anything bigger than a station wagon!
A: It's an automatic, and you don't need a special licence. But I won't lie to you. It's a big truck, and that's a winding road.
B: My stomach's turning just thinking about it. What if one of the movers drove it?
A: He could, as long as he's over twenty-five, and I put him on the contract. I'd need to see his licence, though. The real one, not a photo.
B: He's twenty minutes away. Is there no other branch that has a twenty?
A: I just checked. There's one in Burnaby. They'd hold it for you, but in this traffic, you'd lose an hour getting there and back.
B: And that's another hour of paying two men to drink my coffee.
A: Right. Now, what if I drove the twenty-six over to your place? I'd get the fellow's licence there, he'd sign, and I'd get a ride back with our other driver.
B: You could leave the counter?
A: My partner's in at eight thirty. That's five minutes from now.
B: I could kiss you. Is it a lot more expensive?
A: It is, normally. You're getting it for what you were quoted. It was our slip.""",
["Why do the speakers reject using the fifteen-foot truck?|The distance makes two trips impractical|The road to Squamish is too winding ~ The winding road is a problem for the big truck.|The truck needs a special licence ~ He says no special licence is needed.|The movers refuse to drive it ~ Nobody says this about the movers.|You'd be driving until midnight|One hour each way, twice: she would drive until midnight.",
 "How does the woman feel about driving the larger truck?|Nervous|Excited ~ She is happy about his help, not about driving.|Insulted ~ Nobody insulted her.|Confident ~ She has never driven anything bigger than a station wagon.|My stomach's turning just thinking about it|\"My stomach's turning\" means she feels sick with worry.",
 "What does the man offer to do?|Bring the truck to her house|Give her a lower price than she was quoted ~ She pays what she was quoted, not less.|Drive the truck to Squamish for her ~ He brings it to her house. The mover drives it to Squamish.|Pick up a truck from Burnaby ~ He checked, but it would take an hour.|what if I drove the twenty-six over to your place|He offers to drive the truck to her house and check the licence there."]),
("""A: While we wait for my partner, let me go over a few things. It takes diesel, not regular gas. That's the mistake that ruins engines, so tell your driver twice.
B: Diesel. Twice. And do I have to bring it back full?
A: The same as when you got it, which is about half. If you fill it right up, that's a gift to us.
B: Got it. Now, the plan was to return it here tonight. But by the time we've unloaded, it'll be late, and then he's got to drive all the way back.
A: There's a dealer in Squamish, right off the highway. You could leave it there. We'd usually charge ninety dollars for that.
B: And today?
A: Today I'd have to think about it. All right, I've thought about it. No charge. But drop it off before six, because the lot gets locked.
B: And if we're not finished by six?
A: Then keep it overnight, and take it in tomorrow by ten. I'll make a note. Just don't leave it on the street with the keys in it. You'd be amazed.
B: I don't think I'd be amazed by anything any more. What about blankets, for the furniture?
A: There's a dozen in the back already. The boxes and tape you'd have to buy, but I'm guessing you're past that stage.
B: I ran out of tape at two in the morning. I finished with ribbon.
A: Ha! That'll be the prettiest load we've had all year. Here's my partner. Shall we?""",
["What does the man say about fuel?|She only needs to replace what is used|She has to return the truck full ~ He says filling it is \"a gift to us\", so it is not necessary.|She should put in regular gas ~ It takes diesel, not regular gas.|She will be charged for half a tank ~ Half a tank is the level now, not a charge.|The same as when you got it|She must return it with the same amount, about half.",
 "What can the woman do if she finishes late?|Return the truck the following morning|Leave the truck on the street ~ He tells her not to do this.|Pay ninety dollars for extra time ~ Ninety dollars is for leaving it in another town, and he does not charge it.|Bring the truck back to this office tonight ~ That was the first plan, but it changed.|keep it overnight, and take it in tomorrow by ten|She can keep it overnight and return it by ten."])]),

dict(id="h8", title="Rejected passport photos", intro="You will hear a conversation between a man and a woman in a photo studio. The man's application was returned to him.", A="af_sarah", B="am_echo", an="Photographer", bn="Customer", secs=[
("""A: Hi there. Do you have an appointment, or are you just dropping in?
B: Dropping in, I guess. My passport application got sent back, and they've circled the photos. In red.
A: Ouch. Did we take them?
B: No, a drugstore near my work did. I'd like to say I went there because it was cheap, but I was just early for the bus.
A: Let me see. Well, the size is right, and the background's fine. What did the letter say?
B: Something about shadows. I can't see any. I've been staring at it since breakfast.
A: It's here, under the chin, and a bit behind the ear. They're very strict about that. And if I'm honest, that's not the only thing. You're smiling.
B: That's not a smile. That's just my face.
A: The corner of your mouth's up. If they'd let the shadow go, they'd have got you for that. And you've got your glasses on.
B: They told me glasses were fine!
A: They're allowed, as long as there's no reflection. But it's much safer without them. I tell everybody to take them off, and I've never had one sent back.
B: Never? I wish I'd come here in the first place. That was nineteen dollars, and five weeks, down the drain.
A: Five weeks. Oh, I'm sorry. Are you travelling soon?
B: My daughter's getting married in Portugal, on the fourteenth of next month.""",
["Why did the man use the drugstore for his photos?|It was convenient at the time|It had a very low price ~ He says he would like to give this reason, but it is not true.|It was recommended by a co-worker ~ It is near his work. Nobody recommended it.|It had better reviews than the studio ~ He does not say this.|I was just early for the bus|\"I'd like to say..., but...\" cancels the first reason. He was just early for his bus.",
 "What reason was given for returning the application?|The lighting in the pictures|The man's expression ~ The photographer noticed this. The letter did not say it.|The man's glasses ~ Glasses are allowed. This was her opinion.|The size of the pictures ~ She says \"the size is right\".|Something about shadows|The question asks about the letter, not the photographer's opinion. The letter said shadows.",
 "What does the woman say about wearing glasses?|It is permitted but not wise|It is against the rules ~ She says \"They're allowed\".|It causes most of the rejections ~ She does not say this.|It is fine if there is a doctor's note ~ The rule is about reflection, not a doctor.|it's much safer without them|Glasses are allowed, but photos are safer without them."]),
("""A: The fourteenth? That's less than four weeks. You can't mail it in again.
B: That's what I've been trying not to think about. They say twenty business days, and that's if nothing goes wrong.
A: You need to go in person. There's an office downtown where you can get it in two to nine days. You pay a little extra.
B: How little?
A: I believe it's fifty dollars for the nine-day one. And there's a faster one, two days, for a hundred and ten. But for that, they want to see proof that you're travelling.
B: I haven't bought the ticket yet. I was waiting for the passport.
A: Then I'd go for the nine days. You'd still have more than a week to spare. And you don't have to prove anything.
B: You seem to know a lot about this.
A: I take about forty of these a day. People talk. Now, do you still have the form? Was that okay?
B: They didn't circle anything on it. But my neighbour signed the back of one of the photos, to say that it's really me. I suppose that's no good now.
A: No. He'd have to sign a new one.
B: That's going to be a problem. He left for Mexico on Sunday.
A: It doesn't have to be the same person. It just has to be someone who's known you for two years, and isn't family.
B: Well, that lets out my wife. And she knows me far too well, anyway.""",
["Why does the woman recommend the nine-day service?|He does not have a ticket to show|It is the only one offered downtown ~ Both services are at the same office.|It costs nothing extra ~ It costs $50 more.|It would arrive just before the wedding ~ She says he would have more than a week to spare.|they want to see proof that you're travelling|The two-day service needs proof of travel, and he has no ticket yet.",
 "How does the woman know so much about passports?|She hears about it from customers|She used to work in a passport office ~ Nobody says this.|She recently renewed her own ~ Nobody says this.|She reads the rules every day ~ She takes forty photos a day. She does not read rules.|I take about forty of these a day. People talk|\"People talk\" means that her customers tell her things.",
 "Who could sign the man's new photo?|A long-time friend|His wife ~ Family can't sign.|His neighbour ~ He is in Mexico.|Someone he met last year ~ It must be two years or more.|someone who's known you for two years, and isn't family|Two conditions: known him for two years, and not family."]),
("""A: Okay, sit up straight. Chin down a little. No, that's too much. And try to think about nothing.
B: My wife says I'm good at that.
A: Don't make me laugh, or the picture will shake. There. And one more. Come and have a look.
B: I look like I'm about to be arrested.
A: Then it's perfect. That's exactly what they want. Do you need two, or four?
B: Two for the passport. But I need one for my transit pass as well, so four, I guess.
A: Four's the same price, so you may as well. It'll be about ten minutes. And I stamp the date and our address on the back. The drugstore didn't do that, you know. That's another thing they'd have sent it back for.
B: Good grief. Did they do anything right?
A: The background. Now, who's going to sign it for you?
B: I was thinking about my dentist. He's had his hands in my mouth since 2015. And his office is on the way downtown.
A: That's clever. But call first. A lot of dentists are closed on Fridays.
B: It's Friday today, isn't it? Hm. My boss is in, though. She's known me for eleven years, and she owes me a favour.
A: There you go. Then get her to sign it right away, and you could still make it to the passport office. They take the last people at three thirty.
B: It's ten after one now. I'd better call a cab. I'm done with waiting for buses.""",
["What was another problem with the drugstore's photos?|Some information was missing from them|The background was the wrong colour ~ The background was the only good thing.|There were only two of them ~ Two are enough for a passport.|The date on the back was wrong ~ There was no date at all.|I stamp the date and our address on the back. The drugstore didn't do that|The date and the address were not on the back.",
 "What will the man probably do next?|Go to see his boss|Go to see his dentist ~ This was his first idea, but dentists are often closed on Fridays.|Go straight to the passport office ~ Someone must sign the photo first.|Go home by bus ~ He says he is done with buses.|get her to sign it right away|His boss is at work and has known him for 11 years. First the signature, then the passport office."])]),

dict(id="h9", title="Dog daycare", intro="You will hear a conversation between a woman and a man at a dog daycare centre. The man is there to pick up his dog.", A="af_sarah", B="am_michael", an="Manager", bn="Dog owner", secs=[
("""A: Hi, Mr. Doyle. Have you got a second before you take Biscuit home?
B: Uh-oh. That sounds like the principal's office. What did he do?
A: Nothing terrible. He's a sweetheart with the staff, and he's great with the big dogs. It's the small ones. He's started taking their toys, and today he wouldn't let a little terrier near the water bowl.
B: Biscuit? He gives up his own bed to the cat!
A: I believe you. They're often different here. It started about two weeks ago. Has anything changed at home?
B: Not really. We moved in the summer, but that was months ago. Oh, well, my son went off to university. That would be about two weeks now. He's the one who used to walk him in the morning.
A: And who does it now?
B: Nobody, to be honest. I leave at six thirty. I let him out in the yard, and I thought, well, he's got all day to run around here.
A: That could be it. He arrives with all that energy, and he misses his person. I'm not a vet, but I see it every September.
B: So he's acting up because he's sad. Now I feel awful.
A: Please don't. I'm telling you now because it's small, and I'd like to keep it that way. If somebody gets bitten, I don't have a choice any more. I have to send him home for good.""",
["What is the woman concerned about?|The dog's behaviour with smaller dogs|The dog's behaviour with the staff ~ He is \"a sweetheart\" with the staff.|The dog drinking too much water ~ He keeps others away from the water. He does not drink too much.|The dog having bitten a terrier ~ He has not bitten anyone. She is warning him early.|It's the small ones|\"It's the small ones\" means the problem is with small dogs.",
 "What does the woman think is the cause?|A change in the dog's morning routine|The family's move to a new house ~ They moved months ago.|Living in the same home as a cat ~ He is good with the cat.|Spending too much time at daycare ~ The opposite: he arrives with too much energy.|He arrives with all that energy, and he misses his person|His son used to walk the dog every morning, and now nobody does.",
 "Why is the woman bringing this up now?|To prevent something more serious|To tell the man to find another daycare ~ This would happen only if he bites.|To make the man feel sorry ~ She says \"Please don't\".|To ask him to see a vet ~ She says she is not a vet.|it's small, and I'd like to keep it that way|The problem is small, and she wants to stop it now."]),
("""B: No, I understand. What can we do about it?
A: The first thing I'd try is a proper walk before he gets here. Even twenty minutes would take the edge off.
B: I'd have to get up at five. I'd do it for a week, and then I'd hate you.
A: Ha! That's honest. Well, we have a walker. Her name's Tess. She could pick him up at your place at seven, walk him for half an hour, and bring him here.
B: Oh, I like the sound of that. What does it cost?
A: It's eighteen dollars a day. Or seventy-five for the whole week.
B: On top of the thirty-eight I'm paying now. Hm. He comes in every day, so that adds up.
A: It does. Here's another idea. Does he need to come every day? A lot of dogs do better with three. They get tired of each other, like anybody.
B: So Tess on the days he's here, and what about the other two? He'd be on his own from six thirty until five.
A: Is there anybody at home at all?
B: My wife works from home on Tuesdays and Thursdays. She'd say yes in a heartbeat. She's the one who thought five days was too much in the first place.
A: There you go. So Monday, Wednesday, Friday with us, with Tess. And you'd come out ahead. That's fifty-six times three, and right now, you're paying a hundred and ninety a week.
B: You're the first business that's ever talked me into spending less.""",
["Why does the man not want to walk the dog himself?|He knows he would not keep it up|He does not have time after work ~ He is talking about the morning.|He thinks it would not help the dog ~ He agrees that it would help.|He finds twenty minutes too short ~ The problem is getting up at five.|I'd do it for a week, and then I'd hate you|He knows himself: he would stop after a week.",
 "What do the speakers agree on?|Fewer days at daycare, with a walker|A walker every day of the week ~ Every day would cost too much.|Three days at daycare, without a walker ~ She says \"with Tess\".|The same five days, at a lower price ~ He pays less because there are fewer days.|So Monday, Wednesday, Friday with us, with Tess|Three days at daycare with Tess, and two days at home with his wife.",
 "What do we learn about the man's wife?|She would be pleased with the plan|She works at home every day ~ Only on Tuesdays and Thursdays.|She wanted the dog to go more often ~ The opposite: she thought five days was too much.|She needs time to decide ~ She would say yes at once.|She'd say yes in a heartbeat|\"In a heartbeat\" means right away."]),
("""A: I'd like to try it for a month, and then we'll talk. In the meantime, I'll keep him in the big yard, and I'll put away the toys that he's fond of.
B: That sounds sensible. Is there anything I should be doing at home?
A: Feed him after his walk, not before. And if he takes something, don't chase him. That's a game, as far as he's concerned. Offer him something better.
B: Like what?
A: Cheese. I've never met a dog who could think straight around cheese.
B: He's not the only one. When could Tess start?
A: She's full this week. Next Monday, I think, but she'd want to meet him first. She's here until six today, if you can hang on. Otherwise, tomorrow morning.
B: I've got to be at my daughter's recital by six. Tomorrow's Saturday, isn't it? Are you open?
A: From nine to noon. She does the training class at ten, so I'd come right at nine.
B: Nine it is. She'll need a key to our place, won't she?
A: If you're comfortable with that. We keep them in a safe, with a number on them, not a name. And she sends you a photo from every walk.
B: A photo! My son's going to want those. He calls every night, and he doesn't even pretend that it's to talk to me.
A: Then send him the pictures. Who knows, maybe you'll get a hello as well.
B: Let's not get carried away. Come on, Biscuit. Say goodbye. And give the lady back her glove.""",
["What does the woman advise the man to do if the dog takes something?|Distract him with a treat|Run after him and take it back ~ She says not to chase him. For the dog it is a game.|Take him out for a walk ~ The walk is before his food.|Put his favourite toys away ~ She will do this at the daycare.|Offer him something better|Give him something better, like cheese.",
 "When will the man meet Tess?|Tomorrow at nine|Tomorrow at ten ~ Ten is her training class.|Today at six ~ He must be at the recital at six.|Next Monday ~ On Monday she starts the walks.|Nine it is|\"Nine it is\" means they agree on nine. Tomorrow is Saturday, before the class at ten."])]),

dict(id="h10", title="A banner for the festival", intro="You will hear a conversation between a man and a woman in a print shop. The woman needs something for an event.", A="am_puck", B="af_kore", an="Printer", bn="Customer", secs=[
("""A: Hi. What can we make for you?
B: Remake, actually. I picked up a banner here yesterday. It's for the Harvest Festival. And it's gorgeous. The colours are better than I'd hoped.
A: I'm waiting for the but.
B: But it says Saturday, October the third. The third's a Sunday.
A: Oh, no. Let me look up the file. Okay, this is the one you sent us. It says Saturday, October the third.
B: I know. I checked before I came. It's entirely my fault. I copied it from last year, and I changed the number and not the day. Four people on the committee looked at it, and nobody saw it.
A: Nobody ever does. We had a school that spelled its own name wrong, and it hung over the door for a month. So, is the festival on the Saturday, or on the third?
B: On the Saturday. The second. The farmers wouldn't come on a Sunday.
A: So it's the number that's wrong, not the day.
B: Right. I'd been going around telling everybody it was the other way. You see what I mean? I'm not cut out for this. I only joined because they needed someone to bring sandwiches.
A: And when does it have to go up?
B: The city's hanging it over Main Street on Thursday morning. They bring in a special truck. If I miss that, there isn't another one until the week after.""",
["What is wrong with the banner?|The date is incorrect|The colours are not what she wanted ~ She says the colours are better than she hoped.|The name of the festival is misspelled ~ The spelling mistake was at a school.|The day of the week is incorrect ~ It sounds like this at first, but Saturday is right.|So it's the number that's wrong, not the day|The festival is on Saturday the second. The day is right and the number is wrong. The start of the talk makes you think the opposite.",
 "How did the mistake happen?|The woman reused an old design|The printer misread her file ~ The printer used her file.|The committee gave her the wrong date ~ The committee just did not notice.|The city changed the day of the event ~ The city only hangs it up.|I copied it from last year|She copied last year's banner and did not change everything.",
 "What does the woman say about her role on the committee?|She does not feel suited to it|She was hoping to be in charge of it ~ She only came to bring sandwiches.|She has done it for several years ~ Nobody says this.|She is responsible only for the food ~ She joined for that, but now she does more.|I'm not cut out for this|\"Not cut out for\" means not the right person for a job."]),
("""A: So we've got today and tomorrow. A new one takes a day to print, and it has to dry overnight before I can put the metal rings in. If I started this minute, you'd have it on Thursday at noon.
B: That's three hours too late.
A: Then I don't think we should print a new one. It'd be another two hundred and sixty dollars, too. What if we fix the one you've got?
B: Can you do that? I thought about paint, but I was afraid I'd make it worse.
A: Please, no paint. I'd print a patch. Just the number, on the same material, with the same orange behind it, and I'd stick it on. From the street, you'd never know.
B: What about the rain? They're calling for rain on Friday.
A: It's outdoor glue. We use it on trucks. It'll outlive the banner.
B: And up close?
A: Up close, you'd see the edge, if you were looking for it. But it's going to be six metres in the air.
B: That's true. Unless you're a pigeon. What would that cost?
A: Forty dollars. I'd do it for less, but the glue comes in one size.
B: Forty dollars is a bargain. I was going to pay for the whole thing out of my own pocket, so nobody would find out.
A: I'd tell them. It'll be the best story of the festival. Now, have you got the banner with you?
B: It's folded up in the back of my car.
A: Folded? Oh. I wish you'd rolled it.""",
["Why don't the speakers choose to print a new banner?|It would not be finished in time|It would not survive the rain ~ The rain question is about the glue.|It would need a different colour ~ The colour is fine.|It would be too heavy for the truck ~ The truck is only for hanging it.|That's three hours too late|It would be ready on Thursday at noon, but the city hangs it in the morning.",
 "What does the man say about the patch?|It will hardly be noticeable|It will have to be painted ~ He says \"Please, no paint.\"|It will last only until Friday ~ The glue will last longer than the banner.|It will look the same up close ~ Up close, you can see the edge.|From the street, you'd never know|From the street nobody can see it. Only up close can you see the edge.",
 "What had the woman planned to do?|Keep the mistake a secret|Ask the committee for more money ~ She wanted to use her own money.|Fix the banner with paint herself ~ She thought about it, but she was afraid.|Tell everyone a funny story about it ~ That was the man's idea.|so nobody would find out|She wanted to pay herself, so nobody would find out."]),
("""A: Okay, it's not too bad. There's a crease right through the pumpkin, but that'll come out if it hangs overnight.
B: Thank goodness. So when should I come back?
A: I'll do the patch this afternoon, and let it set. Come in tomorrow, any time after ten.
B: Tomorrow I'm in Whistler until the evening. What time do you close?
A: Five thirty. But I'm usually here until seven, doing the accounts. Knock on the side door.
B: You're a lifesaver. Could I ask you for one more thing? We've got two hundred posters, and I'm now terrified to look at them.
A: Did we print those?
B: No, my nephew did them, at his school. He used my text.
A: Then I think you already know the answer.
B: Oh, I feel sick. They're all over town. In every shop window.
A: Are they paper? Then it's easy. I can run off a sheet of little stickers that say, Saturday the second. You go around and stick them on. It'd take you an hour.
B: Two hundred stickers.
A: Get the committee to help. All four of them looked at it, didn't they?
B: They did! You're absolutely right. That's exactly what I'm going to say.
A: The stickers I'll throw in. They'll be ready in ten minutes, if you want to wait.
B: I'll wait. And before you print them, could you please read them out loud to me? Twice.""",
["When will the woman probably pick up the banner?|Tomorrow, after the shop has closed|Tomorrow, just after ten ~ It is ready then, but she is in Whistler.|Tomorrow, at five thirty ~ That is closing time, and she will not be back yet.|This afternoon, when the patch is dry ~ He makes the patch today, and it needs time to set.|I'm usually here until seven|She is away until the evening, so she will come after closing and use the side door.",
 "What does the man imply about the posters?|They contain the same error|They were badly printed by the school ~ Print quality is not the topic.|They should be taken down ~ He says to put stickers on them.|They cost more than the banner ~ They do not talk about the price.|Then I think you already know the answer|Her nephew used the same text, so the posters have the same mistake."])]),
]
