# Task 3, same format as content_t3.py. c11-c13 are about finding the way.
TASK = 3
SETS = [
dict(id="c11", title="At the tourist office", intro="You will hear a conversation between a man who works at a tourist information office and a woman who is visiting the city.", A="am_michael", B="af_bella", an="Clerk", bn="Tourist", secs=[
("""A: Good morning! What can I help you find?
B: Hi. I've got one day, and I'd like to see the old harbour, the market, and the lighthouse. Is that crazy?
A: Not at all, but you've got them in the wrong order. Do the market first. By noon, you can't move in there.
B: All right. How do I get to it?
A: Go out of this door, and turn left. Not right, whatever your phone tells you. The phone thinks that you can walk through the bank. Go two blocks, and you'll come to a square with a fountain. The market's the long brick building on the far side.
B: Left, two blocks, far side of the fountain.
A: Then for the harbour, don't go back the way you came. There's a door at the other end of the market, by the fish stalls. Go out there, and you'll see a set of stairs going down. It's a hundred and four steps, and it brings you out right at the water.
B: That's a lot of steps. My knees are all right going down, but not up.
A: Then you're fine. You won't be coming back up. There's a little ferry from the harbour. It's at the third dock, not the first. The first one's for the islands, and people end up spending the night there.
B: The third dock. And that goes to the lighthouse?
A: It goes across the bay. When you get off, the lighthouse looks as if it's right in front of you, but there's a fence. You go around to the right, along the beach. It's about fifteen minutes.
B: And can you go up inside it?
A: Only until three. They let twelve people up at a time, so I'd be there by two thirty.
B: And how do I get back here?
A: The number six bus. It stops behind the lighthouse, by the ice cream place. The last ferry's at four, but the bus goes until ten. So if I were you, I'd take my time, and have an ice cream.
B: You've thought of everything. Do I need to buy tickets for all this?
A: This card's eighteen dollars, and it covers the ferry and the bus for the whole day. The lighthouse is five, and they only take cash.
B: Then I'll have one card, please. And could you draw it on the map for me? I'll never remember about the bank.
A: I'll put a big X on the bank.""",
["Why should the woman visit the market first?|It becomes too crowded later|It is the closest to the office ~ It is close, but that is not the reason.|It closes at noon ~ At noon it is crowded, not closed.|It has a door to the harbour ~ This is true, but it is not why she should go first.|By noon, you can't move in there|By noon it is too crowded to move.",
 "What does the man say about using a phone for directions?|It would send her the wrong way|It does not work near the bank ~ The phone works, but the route is wrong.|It would lead her to the fountain ~ His own route goes to the fountain.|It is easier than using a map ~ The opposite: he draws it on a map.|The phone thinks that you can walk through the bank|The phone thinks you can walk through the bank. She must go left.",
 "How should the woman leave the market?|Through a door near the fish stalls|Through the door by the fountain ~ That is where she comes in.|By going back toward the office ~ He says not to go back that way.|By climbing a set of stairs ~ The stairs go down.|There's a door at the other end of the market, by the fish stalls|The door is at the other end, by the fish stalls.",
 "What could happen if the woman goes to the first dock?|She could end up on an island|She could miss the last bus ~ The bus runs until ten.|She would have to climb back up ~ The stairs are not about the ferry.|She would need to pay more ~ Nobody says this.|The first one's for the islands|The first dock is for the islands. She needs the third.",
 "What does the woman have to do after she gets off the ferry?|Walk along the shore|Climb over a fence ~ There is a fence, and she must go around it.|Take the number six bus ~ The bus is for going back.|Wait with twelve other people ~ Twelve people can go up at a time.|You go around to the right, along the beach|She goes around to the right, along the beach.",
 "What is NOT covered by the $18 card?|Going up the lighthouse|The ferry across the bay ~ It is included.|The bus back to the city ~ It is included.|A second trip on the bus ~ The card is good for the whole day.|The lighthouse is five, and they only take cash|The lighthouse is $5 more, and only cash."])]),

dict(id="c12", title="Finding a lab on campus", intro="You will hear a conversation between a woman who works at a university information desk and a man who is starting a course there.", A="af_heart", B="am_eric", an="Staff member", bn="Student", secs=[
("""A: Hello. You're looking at that map as if it's upside down.
B: It might be! I've got a chemistry lab at one, in a building called M C two. I can find an M C, but there's only one of it.
A: That's because it's underneath. M C two isn't a second building. It's the second level down.
B: Underground? It doesn't say that anywhere.
A: It used to. Somebody took the sign. Now, from here, you go out through the glass doors, and follow the red line on the pavement. There's a blue one as well. Blue takes you to the residences.
B: Red line. How far?
A: Until you come to a statue of a man with a book. The line goes off to the left, but you don't. Go straight on, between the two tall buildings. It's very windy, so hold on to your hat.
B: Straight on at the statue.
A: And the building at the end's M C. But the front door won't help you. From there, you can only go up. There's a ramp on the right-hand side, where the trucks go in, and halfway down it, there's a grey door. That's yours.
B: That doesn't sound like a place where I should be.
A: Everybody says that. There's a keypad. Did they send you a code?
B: They sent me a number for the locker.
A: It's the same number, but backwards. I know. Don't ask. If it doesn't work, there's a phone on the wall. Press seven, and somebody'll come up.
B: Okay. And do I need anything? It's my first one.
A: Closed shoes. Those are fine. Long trousers. And glasses, the kind that go all the way around. They'll lend you a pair today, but only once. After that, you buy them at the bookstore. They're fourteen dollars.
B: And a coat?
A: The coats are there. They're terrible, but they're there. The one thing they're really strict about is the time. The door locks at five past, and it doesn't matter how far you've come. If you miss the first lab, they'll give your place to somebody on the waiting list.
B: It's twenty to one now. How long's the walk?
A: Ten minutes. But give yourself five to argue with the keypad.
B: Then I'd better move. Thank you. Red line, statue, straight on, ramp, grey door.
A: You're going to do very well in chemistry.""",
["What confused the man about the location?|He thought it was a separate building|He was given an old map ~ Somebody took the sign. The map is not the problem.|He had the wrong letters ~ The letters are right.|He was looking on the wrong campus ~ Nobody says this.|It's the second level down|M C two is the second level down, not a second building.",
 "What should the man do when he reaches the statue?|Leave the red line and continue ahead|Follow the red line to the left ~ The line goes left, \"but you don't\".|Change to the blue line ~ Blue goes to the residences.|Go into the tall building on the left ~ He walks between two buildings.|The line goes off to the left, but you don't|The line goes left, but he must go straight on.",
 "Why is the front door of the building not useful?|It does not lead to the lower floors|It is always locked at one o'clock ~ The lab door locks at 1:05.|It is only for trucks ~ The trucks use the ramp.|It needs a different code ~ Nobody says this.|From there, you can only go up|From the front door you can only go up.",
 "How can the man open the grey door?|By entering his locker number in reverse|By pressing seven on the keypad ~ Seven is for the phone on the wall.|By using the code he received for the door ~ They sent only a locker number.|By calling somebody from the desk ~ That is only if the code does not work.|It's the same number, but backwards|It is his locker number, backwards.",
 "What will the man need to buy after today?|Safety glasses|A lab coat ~ The coats are there.|Closed shoes ~ His shoes are fine.|A new locker ~ Nobody says this.|They'll lend you a pair today, but only once|They lend glasses only once. Then he must buy them for $14.",
 "What happens if the man arrives at ten past one?|He may lose his place in the course|He will have to wait outside for the next lab ~ It is worse than waiting.|He can still enter if he explains ~ She says it does not matter how far you have come.|He will have to use the phone on the wall ~ The phone is for a problem with the code.|they'll give your place to somebody on the waiting list|The door locks at 1:05, and his place goes to another student."])]),

dict(id="c13", title="Changing trains", intro="You will hear a conversation between a woman who works at a train station and a man who is travelling with luggage.", A="af_sarah", B="am_onyx", an="Station agent", bn="Traveller", secs=[
("""A: Next, please. Where are you headed?
B: Port Ellis. I've got a ticket, but it says change at Dunmore, and I've never been there. I've got nine minutes between trains, and two suitcases, and I'm a bit worried.
A: Nine's tight, but people do it every day. The trick's in where you sit. What's your seat?
B: Car two.
A: Ask to move to car seven. When you pull into Dunmore, seven stops right beside the elevator. If you're in two, you've got the whole length of the platform to walk.
B: Can I just change it?
A: I'll do it now. There. Car seven, seat twelve. So, you'll come in on platform one. Take the elevator up, not down. Down's the parking garage.
B: Up. And then across?
A: Across the bridge, and you want platform four. The screen'll say platform three. Don't believe it. They split the train in half, and the front part goes to Port Ellis. The back part goes to Granby.
B: So I could get on the right train, and end up in the wrong town.
A: It happens every week. Platform four, front half. If there's a bicycle painted on the door, you're in the back, and you need to keep walking.
B: No bicycle. And what if my first train's late?
A: If it's less than five minutes, they'll hold the other one. More than that, they won't. There's another at six forty, but it's a bus.
B: A bus?
A: It takes you to the same place. It's an hour longer, and it's got no toilet. I wouldn't.
B: Is there anything I can do?
A: Tell the conductor on the first train, as soon as you sit down. If they know there's somebody making the connection, they'll radio ahead. If nobody says anything, they don't know you exist.
B: That's good to know. Is there somebody who can help me with these bags?
A: Not at Dunmore. But you could check the big one here, and pick it up at Port Ellis. It's twelve dollars. It goes on the later train, so you'd get it tomorrow morning.
B: It's got my suit in it. I need it tonight.
A: Then I'd take the suit out, and carry it. You can use that bench.
B: You know, that's not a bad idea. I don't need the books until Monday.
A: Go ahead. I'll hold your place. You've got twenty-five minutes, and it leaves from right behind you.""",
["Why does the woman change the man's seat?|He will be closer to the elevator|His old seat was already taken ~ Nobody says this.|His suitcases would not fit ~ Nobody says this.|He will be nearer the conductor ~ Nobody says this.|seven stops right beside the elevator|Car seven stops beside the elevator.",
 "Where should the man go to board his second train?|Platform four, the front half|Platform three, as the screen says ~ She says \"Don't believe it.\"|Platform four, the back half ~ The back half goes to Granby.|Platform one, across the bridge ~ He arrives on platform one.|Platform four, front half|The screen says three, but he needs four, the front half.",
 "What does a bicycle on the door mean?|That part of the train goes to a different town|There is extra space for luggage ~ It sounds logical, but nobody says it.|That car stops closest to the bridge and elevator ~ Nobody says this.|The train is about to be split ~ The train is always split. The bicycle shows which half.|you're in the back, and you need to keep walking|The bicycle means the back half, which goes to Granby.",
 "What does the woman suggest the man do on the first train?|Tell a staff member about his connection|Call the station at Dunmore ~ The conductor calls by radio.|Stand near the door before Dunmore ~ Nobody says this.|Ask for the time of the next bus ~ She does not recommend the bus.|Tell the conductor on the first train|If the conductor knows, they will tell the other train.",
 "What is the disadvantage of checking the large suitcase?|It would arrive the following day|It would cost more than his ticket ~ It costs $12.|It would be sent to Granby ~ Nobody says this.|It would have to be picked up at Dunmore ~ He picks it up at Port Ellis.|you'd get it tomorrow morning|It goes on the later train and arrives tomorrow.",
 "What will the man probably do now?|Take something out of his suitcase|Carry both suitcases to the platform ~ He changes his mind about this.|Buy a ticket for the bus ~ She says she would not take the bus.|Read his books on the bench ~ He uses the bench to open his suitcase.|I'd take the suit out, and carry it|He takes out the suit and leaves the books in the suitcase."])]),

dict(id="c14", title="Learning to use the kiln", intro="You will hear a conversation between a man who teaches pottery and a woman who has just joined the studio.", A="am_fenrir", B="af_kore", an="Teacher", bn="New member", secs=[
("""A: So, you've done pottery before?
B: At school, about thirty years ago. I made an ashtray for a father who didn't smoke.
A: Ha! We've all made that ashtray. Well, let me show you how we do things here. You can come in any time, day or night. Your card opens the side door. But the kiln, the oven, only I turn that on.
B: Is it dangerous?
A: It goes to over a thousand degrees. And if one pot's still wet, it blows up, and it takes everybody else's with it. So, here's the system. When you finish something, it goes on the left-hand shelf. That says to everyone, don't touch. It needs at least a week to dry.
B: And how can I tell when it's ready?
A: Hold it against your cheek. If it's cold, it's still damp. Then you move it to the right-hand shelf, and I'll put it in. I fire on Sundays.
B: Left is wet, right is ready.
A: And put your initials on the bottom. Not the date, not a drawing of a cat. Initials. I've got a box of orphans back there.
B: So after Sunday, it's done?
A: It's half done. It comes out pink, and you could still snap it. Then you paint it, and it goes in a second time. That's every other Sunday, because it's hotter, and it costs me a fortune.
B: And the painting? Is there anything that I should know?
A: One thing. Leave the bottom bare. If there's any glaze on the foot, it melts, and it sticks to my shelf like glue. I have to use a hammer. And it's a fifteen-dollar fine.
B: For the shelf?
A: For my feelings. Now, the clay. Your first bag's included. After that, it's twenty-two. The brown and the white can't mix. If you've been using the brown, wash everything, even under your nails.
B: And the bits that I mess up?
A: They go in the grey bucket. As long as it's never been fired, we can use it again. Nothing's wasted until it's been in the oven.
B: I like that. That should be on the wall.
A: One last thing. Don't rinse your hands in the sink. Use the tubs. We had the plumber here in the spring, and he pulled out something the size of a cat.
B: Tubs, not the sink. And when's the quietest time? I'd rather nobody saw me for a while.
A: Tuesday mornings. There's just one fellow, and he's asleep half the time.""",
["What are members not allowed to do?|Operate the kiln|Come in at night ~ Members can come at any time.|Use the left-hand shelf ~ The left shelf is for their wet pieces.|Mix their own colours ~ Nobody says this.|only I turn that on|Only the teacher turns on the kiln.",
 "What does the left-hand shelf show?|That a piece is still drying|That a piece is ready for the kiln ~ That is the right-hand shelf.|That a piece has no owner ~ Pieces with no name are in a box at the back.|That a piece needs to be painted ~ Nobody says this.|Left is wet, right is ready|Left is wet, and right is ready.",
 "How can the woman tell that a piece is dry?|By touching it to her face|By looking for a pink colour ~ It is pink after the first firing.|By waiting for exactly a week ~ A week is the minimum, but she must check.|By asking the teacher on Sunday ~ She must decide this herself.|Hold it against your cheek|Hold it to your cheek. If it is cold, it is still damp.",
 "What could cost the woman $15?|Putting glaze on the base of a piece|Using a second bag of clay ~ A second bag costs $22.|Forgetting to write her initials ~ He asks for initials, but there is no fine.|Breaking a shelf with a hammer ~ The teacher uses the hammer.|If there's any glaze on the foot, it melts|The \"foot\" is the bottom. Glaze there sticks to the shelf.",
 "What can go in the grey bucket?|Clay that has not been in the kiln|Pieces that broke during firing ~ After firing, it can't be used again.|Water from washing hands ~ That goes in the tubs.|Only the white clay ~ He only says not to mix them.|As long as it's never been fired, we can use it again|Clay that was never fired can be used again.",
 "Why does the woman ask about the quietest time?|She feels shy about her work|She needs to concentrate ~ It sounds logical, but she says she does not want to be seen.|She wants to talk to the teacher alone ~ Nobody says this.|She is only free in the mornings ~ Nobody says this.|I'd rather nobody saw me for a while|She does not want people to see her work yet."])]),

dict(id="c15", title="Hiring a photographer", intro="You will hear a conversation between a woman who is a photographer and a man who is planning his wedding.", A="af_bella", B="am_liam", an="Photographer", bn="Customer", secs=[
("""A: Hi, Jason. Come in. Is it just you today?
B: Just me. Alicia's at a cake tasting. We flipped a coin, and I lost.
A: Ha! Well, I haven't got cake, but I've got coffee. So, tell me about the day.
B: It's the nineteenth of September. The ceremony's at three, and there's about ninety people. We've never done this, so I don't even know what to ask.
A: That's fine. Most people start with the price, and that's the wrong end. The first question's always, how long do you need me? Six hours gets you from the ceremony to the first dance. Eight, and I come in the morning, too, when everybody's getting ready.
B: Do people want that? The hair, and so on?
A: They don't think they do. And then those are the ones that they put on the wall.
B: Okay. So eight hours is how much?
A: Twenty-four hundred. Six is nineteen hundred. That includes the editing, and about five hundred pictures that you can print wherever you like. Some people will charge you for each print, so it's a good thing to ask, if you're looking around.
B: We are looking around, to be honest. You're the second.
A: Good. You should. Ask to see one whole wedding, not just the best ones. Anybody can show you twenty good pictures. You want to see what happened when it rained.
B: And have you got one like that?
A: That album there. It rained, and the tent fell down. They're my favourites. Now, your ceremony's at three. When's dinner?
B: Five thirty.
A: Then you've got a problem. In September, the best light's from about five thirty to six fifteen. It turns everything gold. If you're eating your soup, you'll miss it.
B: Oh. Can we move dinner?
A: You could. Or you slip out for ten minutes between the soup and the chicken. Nobody notices. I've done it dozens of times.
B: Alicia'd like that. It'd be the only quiet moment we'd have.
A: That's what they all tell me afterwards. Now, one thing that I insist on. I need a list of the family groups, and I need one person who knows everyone, to round them up. Not you. You'll be useless.
B: My sister's a gym teacher. She's got a whistle.
A: She's hired. To hold the date, it's five hundred, and the rest is due two weeks before. If you cancel more than sixty days ahead, you get half of that back.
B: How long can I think about it?
A: I've got another couple who are asking about the same day. I told them I'd give you until Friday, because you called first.""",
["Why did the man come alone?|His partner had another appointment|His partner has already decided ~ Nobody says this.|He enjoys photography more ~ He lost when they flipped a coin.|He wanted to surprise his partner ~ Nobody says this.|Alicia's at a cake tasting|Alicia is tasting cakes.",
 "What does the woman say about pictures of people getting ready?|People end up valuing them|People usually ask for them ~ \"They don't think they do.\"|They are included in the six hours ~ They are in the eight hours, not the six.|They take too long to edit ~ Nobody says this.|those are the ones that they put on the wall|People think they do not want them, but they put them on the wall.",
 "What does the woman advise the man to ask other photographers for?|All the pictures from one event|Their twenty best pictures ~ She says anybody can show twenty good ones.|A discount for rainy days ~ The rainy day shows how good the photographer is.|A free print of each picture ~ That is a different question to ask.|Ask to see one whole wedding|Ask to see one whole wedding, not only the best photos.",
 "What problem does the woman see with the schedule?|Dinner is at the best time for pictures|The ceremony starts too late ~ She does not complain about three o'clock.|The dinner is too short ~ Nobody says this.|It will already be dark by five thirty ~ The opposite: the light is golden then.|If you're eating your soup, you'll miss it|The best light is from 5:30 to 6:15, and dinner is at 5:30.",
 "What does the woman need from the couple?|Someone to gather the relatives|Someone to carry her equipment ~ Nobody says this.|A teacher with a camera ~ His sister teaches gym and has a whistle.|A list of their favourite pictures ~ She needs a list of family groups.|one person who knows everyone, to round them up|\"Round them up\" means bring them together. His sister can do it.",
 "What will happen if the man does not decide by Friday?|The date may go to someone else|He will lose his deposit ~ He has not paid a deposit yet.|The price will go up ~ Nobody says this.|He will get half of his money back ~ That is about cancelling later.|I've got another couple who are asking about the same day|Another couple wants the same day."])]),

dict(id="c16", title="Preparing a garden for winter", intro="You will hear a conversation between a man who works at a garden centre and a woman who has a new garden.", A="am_echo", B="af_jessica", an="Gardener", bn="Customer", secs=[
("""A: Hello there. Are you putting your garden to bed?
B: I think so. We bought the house in June, and the garden was beautiful. Now it's October, and it looks like something died. What am I supposed to do?
A: Less than you'd think. The biggest mistake that people make is cutting everything down in the fall. They want it tidy.
B: I was going to do that on Saturday.
A: Leave it. Those dead stems keep the snow on the ground, and the snow's like a blanket. And there'll be ladybugs sleeping in them. If you cut it all down, you throw out the ones that would've eaten your bugs in the spring.
B: So I do nothing? I love this.
A: Not quite nothing. Have you got roses?
B: Six of them.
A: Those you do cut, but only by a third, so the wind doesn't rock them. The real cutting's in the spring. Then pile some earth around the bottom, about as high as your hand.
B: A third off, earth around the bottom. And the leaves? We've got a huge maple.
A: Get them off the grass, or it'll suffocate. But don't put them out for the city. Run the mower over them, and spread them on the flower beds. It's the best thing there is, and it's free.
B: I've been putting out eight bags a week!
A: Your neighbours have probably been stealing them. I would.
B: What about bulbs? I'd like some tulips.
A: You've come at the right time. You want the ground to be cold, but not frozen, so the next three weeks. Three times as deep as the bulb is tall. Pointed end up.
B: And the squirrels?
A: Ah. They'll dig up tulips the same night. They won't touch daffodils. So I plant them together, with the daffodils on top. It's like putting broccoli over the cookies.
B: That's clever. Is there anything that I need to do about the tap outside?
A: I'm glad you brought it up. That's not my department, but it's the one that costs people money. There's a valve inside the house. You turn that off first, and then you open the one outside, and leave it open. If there's water sitting in that pipe, it freezes, and you'll find out in April, all over your basement.
B: Off inside, open outside.
A: And bring the hose in. Now, how many tulips? They're nine dollars for ten, or thirty for fifty.
B: Fifty sounds like a lot of digging.
A: It is. But nobody's ever come back and told me that they planted too many.""",
["What does the man say about cutting plants down in the fall?|It is usually better not to do it|It should be finished by Saturday ~ Saturday was her plan.|It keeps the garden free of insects ~ It also throws out the useful insects.|It protects them from the snow ~ The opposite: snow is like a blanket.|The biggest mistake that people make is cutting everything down|It is a mistake to cut everything. The stems hold the snow and protect ladybugs.",
 "What should the woman do with her roses now?|Shorten them slightly|Cut them down to the ground ~ The real cutting is in the spring.|Leave them exactly as they are ~ Roses are different: \"Those you do cut.\"|Cover them with leaves ~ She puts earth around them, not leaves.|only by a third|Only by a third, so the wind does not move them.",
 "What does the man recommend for the leaves?|Cutting them up and using them on the beds|Leaving them on the grass ~ The grass can't breathe under them.|Putting them in bags for the city to collect ~ He says not to give them to the city.|Giving them to the neighbours ~ He jokes that the neighbours steal them.|Run the mower over them, and spread them on the flower beds|Run the mower over them and spread them on the beds.",
 "How does the man protect his tulips?|He covers them with another kind of bulb|He plants them after the ground freezes ~ He plants before the ground freezes.|He plants them near some broccoli ~ Broccoli is only a comparison.|He digs them up at night ~ Squirrels dig them up at night.|with the daffodils on top|He plants daffodils on top, because squirrels do not touch them.",
 "What should the woman do about the outdoor tap?|Close a valve in the house and leave the tap open|Close both the valve in the house and the tap ~ The outside one must stay open.|Open the valve and close the tap ~ This is the wrong way round.|Wait until April to check it ~ April is when you find the damage.|You turn that off first, and then you open the one outside|Inside closed, outside open, so no water freezes in the pipe.",
 "What does the man imply at the end?|The woman will be glad if she buys more|The woman should bring back any extra bulbs ~ Nobody says this.|Fifty bulbs are too many to plant ~ This is her worry.|Most customers buy only ten ~ Nobody says this.|nobody's ever come back and told me that they planted too many|Nobody ever says they planted too many, so buy more."])]),

dict(id="c17", title="Setting up a fish tank", intro="You will hear a conversation between a woman who works in a pet store and a man who wants to buy fish for his son.", A="af_aoede", B="am_puck", an="Employee", bn="Customer", secs=[
("""A: Hi. Have you found something you like?
B: My son has. He's five, and he wants that orange one. So, one fish, and a bowl, please.
A: Can I talk you out of the bowl?
B: I had a feeling that you might.
A: That's a goldfish. It'll be as long as your hand in two years, and it makes more mess than any fish in here. In a bowl, it'd be dead by the weekend.
B: Well, we don't want that conversation. What would you get, for a five-year-old?
A: I'd get a forty-litre tank. I know that it sounds like more work, but it's less. The more water there is, the slower things go wrong.
B: That's interesting. I'd have thought the opposite.
A: Everybody does. Now, here's the part that nobody likes. You take the tank home today, and you fill it, and you plug in the filter. And then you wait for two weeks, with no fish.
B: Two weeks! He's five.
A: I know. But the filter needs to grow some good bacteria. If you put fish in tomorrow, they're swimming in their own dirt. Let him choose the plants, and a little castle. Tell him that he's building a house for them.
B: That could work. He likes building. And then, how many?
A: Start with three. These small striped ones are good. They're tough, and they like company. Add three more a week later. Not all at once.
B: And feeding? He'll want to do that.
A: Then he'll kill them with kindness. Once a day, as much as they can eat in two minutes. What I tell parents is, get one of those pill boxes, with the days on it. You fill it on Sunday, and he empties one a day.
B: Oh, that's brilliant. What about cleaning it?
A: Every week, take out a bucket. About a fifth of it. Never the whole thing, and never wash the filter under the tap, or you'll wash away what you waited for. Rinse it in the old water, from the bucket.
B: And can I just fill it up again from the sink?
A: You need a few drops of this. There's chlorine in tap water. It's fine for us, but not for them.
B: So, what's all this going to cost me?
A: The tank's eighty-five with the filter. Say a hundred and ten, with the castle. The fish are two dollars each. It's always the way. The fish are the cheap part.
B: And what if it all goes wrong?
A: Bring me some of the water, in a jar. I'll test it for free. Nine times out of ten, I can tell you what happened before you've finished the story.""",
["Why does the woman advise against the bowl?|The fish would not survive in it|It is too heavy for a child ~ Nobody says this.|It costs more than a tank ~ The tank costs more.|It would break too easily ~ Nobody says this.|it'd be dead by the weekend|A goldfish grows large and makes a mess, so a bowl kills it.",
 "What surprises the man?|A larger tank is easier to look after|A goldfish can grow as long as a hand ~ He hears this, but he is surprised about the tank.|The striped fish are cheaper ~ Nobody says this.|A tank does not need a filter ~ The tank needs a filter.|I'd have thought the opposite|More water means that problems come more slowly.",
 "Why must they wait two weeks before adding fish?|The filter has to become ready|The plants must grow first ~ The plants are for the boy to choose.|The store has to order the fish ~ Nobody says this.|The water must warm up ~ Nobody says this.|the filter needs to grow some good bacteria|Good bacteria must grow in the filter first.",
 "What is the purpose of the pill box?|To stop the child from giving too much food|To keep the child's medicine safe ~ It is a pill box, but it is for fish food.|To remind the child to clean the tank ~ Cleaning is once a week.|To count the number of fish ~ Nobody says this.|You fill it on Sunday, and he empties one a day|Each day has only a little food, so he can't give too much.",
 "How should the filter be cleaned?|With water that was taken from the tank|Under the tap ~ She says never to do this.|With a few drops of chlorine in a bucket ~ The drops remove chlorine.|By replacing it every week ~ Every week you change a fifth of the water.|Rinse it in the old water, from the bucket|Use the old water, so the good bacteria stay alive.",
 "What does the woman offer if there is a problem?|To check a sample of the water|To replace the fish for free ~ Nobody says this.|To visit the man's home ~ Nobody says this.|To listen to the whole story ~ She jokes that she knows the answer before the end.|Bring me some of the water, in a jar|She tests the water for free."])]),

dict(id="c18", title="Publishing a family cookbook", intro="You will hear a conversation between a man who runs a small printing company and a woman who wants to make a book.", A="am_adam", B="af_nova", an="Printer", bn="Customer", secs=[
("""A: Good afternoon. You mentioned on the phone that it's a cookbook?
B: It's my grandmother's recipes. There are about eighty. I'd like to give everyone in the family a copy at Christmas.
A: That's a lovely project. How many people?
B: Thirty-five. But maybe forty, in case somebody gets married.
A: Forty's fine. Then we'd do it digitally. Under two hundred copies, it's not worth setting up the big press. Now, what have you got? Is it typed?
B: Half of it. The rest is on cards. They've got butter on them, and her handwriting.
A: Can I give you some advice? Don't type those. Let me scan them. In twenty years, nobody's going to care about the font. They'll want to see how she made her sevens.
B: Oh. You're going to make me cry.
A: It's in my job description. But type out the words as well, and we'll put them underneath. Some of the young ones can't read handwriting any more.
B: That's true. My nephew thought it was Greek. What about pictures?
A: You can have as many as you like. But if they're from a phone, send me the original files. Not from a chat. When you send a picture in a message, it gets squashed, and it looks fine on the screen, and terrible on paper.
B: I'd never have known that. And the cover?
A: Hard or soft. Everybody asks for hard. But think about what it's for. If it's going to be used in a kitchen, I'd say soft, with a wire down the side. Then it lies flat, and you don't need three hands.
B: But it wouldn't look as nice on a shelf.
A: No, it wouldn't. Do you want it on a shelf?
B: No. She'd be horrified. She kept hers under the flour. How much would it be?
A: For a hundred and twenty pages, in colour, with the wire, about sixteen dollars each. Hard cover, it's closer to thirty. And there's a set-up charge of ninety.
B: That's less than I was afraid of. And how soon do you need everything?
A: For Christmas, by the tenth of November. After that, I'm doing calendars, day and night. I'll print one copy first, and you take it home. Read it out loud. Your eyes will skip over a mistake, but your ears won't.
B: Out loud? All eighty?
A: Get some help. The thing to watch is the numbers. I once printed two hundred copies of a book with a tablespoon of salt instead of a teaspoon.
B: Oh, no. What happened?
A: They still talk about that wedding.""",
["Why does the man recommend digital printing?|The number of copies is small|The book needs to be in colour ~ It is in colour, but that is not the reason.|The big press is broken ~ The big press works. It is just not worth it.|The recipes are not typed ~ This does not matter.|Under two hundred copies, it's not worth setting up the big press|Forty copies is less than two hundred.",
 "What does the man suggest for the handwritten cards?|Showing both the handwriting and typed text|Typing them and leaving out the cards ~ He wants both, not only the typed text.|Cleaning the butter off them ~ Nobody says this.|Printing them in a larger size ~ Nobody says this.|type out the words as well, and we'll put them underneath|He says not to type them, and then he adds: put the typed words underneath.",
 "What does the man say about pictures sent in messages?|They do not print well|They cannot be opened ~ They look fine on the screen.|They take too long to arrive ~ Nobody says this.|They look bad on a screen ~ The opposite: \"it looks fine on the screen\".|it looks fine on the screen, and terrible on paper|A chat makes the picture smaller, so it looks bad on paper.",
 "Why will the woman choose the soft cover?|It is more practical while cooking|It looks better on a shelf ~ She says it would not look as nice.|It was used by her grandmother ~ Her grandmother kept hers under the flour.|It takes less time to print ~ Nobody says this.|Then it lies flat, and you don't need three hands|It lies flat, so it is easier to use in the kitchen.",
 "Why is November 10th important?|The man will be busy with other work after it|The books will be delivered to her on that day ~ It is when he needs everything from her.|The price goes up after it ~ Nobody says this.|The family will meet on that day ~ They get the book at Christmas.|After that, I'm doing calendars|After that he prints calendars day and night.",
 "Why does the man tell the story about the salt?|To warn the woman to check amounts carefully|To explain why he no longer prints cookbooks ~ He still prints them.|To show how popular the book was ~ They talk about that wedding because of the salt.|To suggest a recipe for a wedding ~ Nobody says this.|The thing to watch is the numbers|A tablespoon was printed instead of a teaspoon."])]),

dict(id="c19", title="Taking care of a plot of trees", intro="You will hear a conversation between a woman who works at a tree farm and a man who has started a summer job there.", A="af_sarah", B="am_michael", an="Supervisor", bn="New worker", secs=[
("""A: Morning, Eric. Did you find us all right?
B: Yes, thanks. I came by bike.
A: Good for you. Okay, there are twelve thousand trees here, and by Christmas, four thousand of them will be in somebody's living room. Your job this summer is to make them look like Christmas trees.
B: Don't they just grow like that?
A: Ha! If you leave a tree alone, it looks like a man who's lost his comb. We trim them, once a year, and it has to be in the next five weeks. The new growth is soft now. If we wait until August, they won't make buds for next year.
B: So it's five weeks, for twelve thousand trees?
A: No, no. The ones with a white ribbon are too young. Leave those alone. Yellow means that they're being sold this year, and those get done first. If there's no ribbon at all, that's next year's, and we'll do them if there's time.
B: Yellow first, white never, nothing if there's time.
A: You've got it. Now, this is the knife. It's as long as your arm, and it's sharper than anything in your kitchen. You swing it down and away from you, and you always wear the guard on the other leg. Which hand do you use?
B: Left.
A: Then the guard goes on your right leg. It's always the opposite one. We've had one accident in six years, and he was wearing it on the wrong side.
B: Right leg. I'm not going to forget that.
A: Work from the top down, and walk around the tree, always in the same direction. If you go back and forth, you'll end up with a tree that's leaning. And stop every ten minutes, and look at it from the road. Up close, they all look fine.
B: And how many should I be doing?
A: Today? Twenty, and I'll be happy. By July, you'll do two hundred. If you try to do a hundred today, you'll hurt your wrist, and I'll have to find somebody else.
B: What about the heat? It's supposed to be thirty-two.
A: We start at six, and we stop at one. There's water at the end of every row. If you feel dizzy, sit down, and shout. Don't be a hero. The trees don't care.
B: Is there anything else that I should watch out for?
A: Wasps. They build in the thick ones, about halfway up. Give the tree a shake before you start. If it hums, walk away, and tie a red ribbon on it.
B: And then what?
A: And then Walter comes. Walter isn't afraid of anything. He used to teach junior high.""",
["Why must the trees be trimmed in the next five weeks?|Later trimming would harm next year's growth|Customers will begin to arrive in August ~ Customers come at Christmas.|The workers leave at the end of July ~ Nobody says this.|The knives are only rented until August ~ Nobody says this.|they won't make buds for next year|In August it is too late: there would be no buds for next year.",
 "Which trees should be trimmed first?|Those with a yellow ribbon|Those with a white ribbon ~ White is too young. Do not touch them.|Those with no ribbon ~ These are next year's, if there is time.|Those with a red ribbon ~ Red means wasps.|Yellow means that they're being sold this year|Yellow trees are sold this year. Note all four ribbon rules.",
 "Where should the man wear the guard?|On his right leg|On his left leg ~ It is always the other leg.|On his left arm ~ \"Arm\" is about the length of the knife.|On both legs ~ Only one leg.|It's always the opposite one|He is left-handed, so the guard goes on the opposite leg.",
 "Why should the man look at the trees from the road?|Mistakes are easier to see from there|He can rest in the shade there ~ Nobody says this.|That is where the customers stand ~ Nobody says this.|He must count how many are finished ~ Nobody says this.|Up close, they all look fine|Up close they all look fine. From far away you see mistakes.",
 "What does the woman expect from the man on his first day?|About twenty trees|About a hundred trees ~ If he does a hundred, he will hurt his wrist.|About two hundred trees ~ Two hundred is for July.|Every tree in one row ~ Nobody says this.|Twenty, and I'll be happy|Twenty is enough today.",
 "What should the man do if he finds wasps?|Mark the tree and leave it|Shake the tree until they leave ~ You shake it only to check.|Shout for help and sit down ~ That is for feeling dizzy.|Trim only the top half ~ Nobody says this.|walk away, and tie a red ribbon on it|Tie a red ribbon and walk away. Walter comes."])]),

dict(id="c20", title="Renting out a room", intro="You will hear a conversation between a man who helps homeowners find tenants and a woman who wants to rent out part of her house.", A="am_onyx", B="af_heart", an="Advisor", bn="Homeowner", secs=[
("""A: So, you've got a suite that you'd like to rent?
B: It's more of a basement with ambitions. There's a bedroom, a bathroom, and a small kitchen. My daughter lived in it until May. I've never had a stranger down there.
A: Then let's start with the boring part. Does it have its own entrance?
B: Yes, at the side.
A: And the bedroom window. Could you climb out of it?
B: Me? Not without a crane. My daughter did it all the time.
A: Ha! What I mean is, by law, it has to be big enough to get out of, if there's a fire. If it isn't, you can't call it a bedroom, and your insurance won't pay.
B: It's quite big. I'll measure it.
A: Do. And call the insurance people before anybody moves in, not after. It'll go up a little. But if you don't tell them, and something happens, you've got nothing.
B: That's on my list. How much should I be asking?
A: Around here, thirteen to fifteen hundred. I'd say thirteen fifty.
B: I was thinking of fifteen. My neighbour gets fifteen.
A: You could get it. But you'd have three people to choose from, instead of thirty. When it's somebody living under your feet, the choice is worth more than the money.
B: Hm. I'd never looked at it like that.
A: Now, when people come to see it, there are things that you're not allowed to ask. You can't ask where they're from, or if they're planning to have children.
B: What can I ask?
A: Can you pay the rent, and can I talk to your last landlord? And not the one that they've got now. Ask for the one before that.
B: Why's that?
A: Because if somebody's a nightmare, the one they've got now will tell you that he's an angel. He wants to get rid of him.
B: Oh, that's wicked! I'd never have thought of it.
A: Then you walk through it together, on the first day, and you take pictures of everything. Every scratch. You both sign it. That one page prevents more fights than anything else that I know.
B: And the deposit?
A: You can take half a month's rent, and no more. If they've got a pet, you can ask for the same again.
B: I don't mind a cat. What about noise? I go to bed at nine.
A: Put that in the ad. Say it straight out. You'll get fewer calls, but they'll be the right ones. The ones who go to bed at nine are out there, and they're dying to find you.
B: And if I don't like it? Being a landlady?
A: Then don't sign for a year. Do six months, and see. You can always make it longer. You can't make it shorter.""",
["Why does the man ask about the bedroom window?|It must be usable in an emergency|It might let in cold air ~ Nobody says this.|He wants to know if the room is bright ~ It sounds logical, but the question is about the law.|He heard that the daughter had broken it ~ Her daughter only climbed out of it.|it has to be big enough to get out of, if there's a fire|In a fire, a person must be able to get out.",
 "When should the woman contact her insurance company?|Before a tenant moves in|When the rent goes up ~ The insurance goes up a little, not the rent.|After the first inspection ~ Nobody says this.|If something is damaged ~ Then it is too late.|before anybody moves in, not after|Before, not after, or they will not pay.",
 "Why does the man suggest a lower rent?|She would have more people to choose from|Her suite is not as nice as the neighbour's ~ He says she could get $1,500.|The law does not allow a higher one ~ Nobody says this.|She would find a tenant more quickly ~ It sounds logical, but he talks about choice.|the choice is worth more than the money|Thirty people to choose from, not three.",
 "Why should the woman speak to an earlier landlord?|The present one might not be honest|The present one is not allowed to answer ~ Nobody says this.|The earlier one knows the tenant better ~ He does not compare them.|The earlier one still has the pictures ~ The pictures are for her own first day.|He wants to get rid of him|The present landlord may lie, because he wants the tenant to leave.",
 "What does the man advise about the woman's early bedtime?|She should mention it in the advertisement|She should not tell anyone about it ~ The opposite.|She should ask tenants what time they sleep ~ She should write it herself.|She should choose a tenant with a cat ~ The cat is a different topic.|Put that in the ad. Say it straight out|Fewer calls, but the right people.",
 "What does the man recommend about the length of the agreement?|Beginning with a short one|Signing for a full year ~ He says not to do this.|Letting the tenant decide ~ Nobody says this.|Making it shorter after six months ~ \"You can't make it shorter.\"|Do six months, and see|Six months first. It is easy to make it longer."])]),
]
