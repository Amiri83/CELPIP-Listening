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
["What is the main topic of the conversation?|A change that affects the man's workspace|A complaint from the man's clients ~ His clients have not complained. He is worried about later.|A plan to fix up the office kitchen ~ The kitchen is only where his new desk is.|A meeting that will be held on Friday ~ On Friday the plan becomes final.|have you seen the new seating plan|The new seating plan moves the man's desk.",
 "What does the woman suggest the man should mention to Elaine?|The effect of noise on his job|How many years he has had his window ~ Elaine does not want to hear about windows.|The fact that others have complained ~ There were nine emails about windows. That is not a good reason.|His wish to become a manager ~ He says he is not a manager, not that he wants to be one.|That's what I'd lead with|\"Lead with\" means start with. He should talk about phone calls and noise.",
 "What bothers the man the most?|The way he was given the news|Being placed beside the kitchen ~ He says \"I don't really mind the kitchen.\"|Losing his view after eleven years ~ He is not happy about it, but he says something else is worse.|Being passed over for a private office ~ She has only just told him about that room.|It's finding out by email|\"You know what it is?\" introduces the real problem: he found out by email.",
 "What does the woman imply about the muffins?|They were a kind of apology|They were left over from a meeting ~ Nobody says this.|They were meant for the managers ~ She gave them to everybody.|They were made in the office kitchen ~ Nobody says this.|I think she felt bad, actually|Elaine felt bad, so she gave people muffins.",
 "Why does the man turn down the woman's offer?|He would not be able to stay serious|He knows she wants the same room ~ She wants the desk near the fridge.|He has decided not to speak to Elaine ~ He will talk to her after lunch.|He thinks she talks too much ~ He does not say this.|You'll only make me laugh|He thinks he would laugh, so he goes alone."])]),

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
["What problem do the speakers have with the hotel?|There are not enough rooms for the group|Some rooms cost more than expected ~ The bus became more expensive, not the hotel.|The hotel is too far from the rink ~ His brother's house is ten minutes from the rink.|The rooms were booked for the wrong day ~ Nobody says this.|I only booked nineteen rooms|There are 22 parents and only 19 rooms. The hotel can find two more, so one is missing.",
 "How does the woman help with this problem?|By arranging to sleep somewhere else|By calling the hotel about another floor ~ The hotel offered the rooms on another floor.|By asking Sanjay to give up his room ~ Sanjay only takes the first aid kit.|By sharing a room with a grandparent ~ The grandparents are why there are so many people.|Tim and I could stay with his brother|She and Tim will stay with his brother.",
 "Why is the man upset about the bus price?|He had told people that costs would not change|He thinks eleven dollars is far too much ~ He agrees that it is not a lot.|He does not believe the company's reason ~ He says \"they say\", but he is upset about his promise.|He has already spent the bottle drive money ~ He was saving that money.|I feel like I'm going back on my word|\"Going back on my word\" means breaking a promise.",
 "What does the woman suggest the man do with the news about the price?|Mention it briefly with other information|Keep it completely secret ~ She says this first, but then she changes her mind.|Send an email to every family ~ She says not to send a separate email.|Put it at the beginning of the newsletter ~ The top is for the six o'clock start.|put it in the newsletter, down at the bottom|She changes her mind: put it in the newsletter, at the bottom.",
 "What does the woman think parents will care about most?|The early departure|The change of buses ~ The bus is the same.|The condition of the jerseys ~ She says the old ones are good for another season.|The coach's plans for the ice ~ That is why they leave early.|Now that, you should put at the top|Six in the morning! That should be at the top."])]),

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
["What did the man get wrong?|The day his mother-in-law is arriving|The time that the barbecue starts ~ He is right that it starts at four.|The number of people his cousin invited ~ Nobody says this.|The station where the train will stop ~ They only mention the time of the train.|I had her down for Sunday|He thought she was coming on Sunday, but she changed it to Saturday.",
 "Why does the woman not want to bring her mother to the barbecue?|There is a problem between her and a relative|She has never met the man's family ~ He says they have met her.|She does not enjoy being around children ~ She wants an hour of quiet, but that is not the reason.|She must catch another train at five ~ She gets up at five to make her connection.|That was before Josie sold her the car|Josie sold her a car, and it seems it was a bad one. They were friends before that.",
 "What do the speakers decide about Saturday?|The man will go without his wife|The whole family will stay at home ~ He asks \"So we skip it?\" but she says no.|The woman will go after her mother is settled ~ She stays at home.|The man will go alone, without the children ~ She tells him to take the children.|Why don't you go, and I'll get her settled in|He goes with the children, and she stays with her mother.",
 "What will the man do on Sunday?|Take his mother-in-law on an outing|Visit his cousin once more ~ He sees his cousin on Saturday.|Drive his mother-in-law to the station ~ Nobody says this.|Look after his wife's knee ~ Her knee is why she can't go.|She wants to see the gardens|Her knee hurts, so he takes her mother to the gardens.",
 "What does the woman imply about Aunt Josie?|She would come over without being invited|She has been ill recently ~ The cold is the wife's excuse.|She will be offended if they do not bring a cake ~ The lemon cake is for Neil's party.|She always tells the truth ~ \"The truth\" is about the excuse.|I'll have one if she turns up|\"Turns up\" means arrives without a plan. She jokes that Josie would make her sick."])]),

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
["What do the speakers need to do?|Make their talk shorter|Make their talk funnier ~ They must cut the funny part.|Collect more information ~ The survey is finished.|Redesign the company's website ~ The website is the topic of the talk.|that was twenty-six minutes. They're giving us fifteen|The talk was 26 minutes, and they have 15.",
 "What do they agree to do with the survey?|Show a small part of it|Take it out completely ~ That was her first idea, but he did not agree.|Present it at the very beginning ~ They do not talk about the order.|Repeat it with more people ~ Nobody says this.|Then keep one chart|They agree on one chart, and the rest goes in the handout.",
 "What does the woman think about the handout?|It probably will not be needed|It should have more charts in it ~ The extra charts go there. That was his idea.|It will take too long to prepare ~ Nobody says this.|It is the best way to answer Helen ~ Helen will ask about the cost.|Somebody won't. But yes|He says somebody may ask. She says nobody will.",
 "How will the speakers handle a question about cost?|By admitting they do not know yet|By giving a careful estimate ~ She says guessing will cause trouble.|By calling the company during the talk ~ He has already called twice.|By asking Helen to wait until Christmas ~ Christmas is her joke about what happens if they guess.|Then let's say so|\"Let's say so\" means tell the truth: they have no firm price yet.",
 "What does the woman suggest about Helen?|She enjoys the woman's stories|She does not like the man ~ He says \"She likes you.\" He does not say she dislikes him.|She is related to the woman ~ He is the woman's uncle.|She usually misses presentations ~ She always asks a hard question.|She likes my uncle|Helen likes the stories about her uncle."])]),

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
["What are the speakers mainly discussing?|Some vegetables that have disappeared|A gate that was left open ~ The person even closed the gate.|Some animals that damaged the garden ~ Raccoons were only a guess.|Some food that made the woman ill ~ The soup came when she already had the flu.|they were gone|All the red tomatoes are gone.",
 "Why does the woman think an animal was not responsible?|There was no damage left behind|She saw a person near the gate ~ She did not see anybody.|Animals do not eat red tomatoes ~ Nobody says this.|The garden is protected by a lock ~ There is no lock. She wanted to buy one.|raccoons make a mess|Raccoons make a mess, and this was neat.",
 "What does the man say in defence of the new neighbours?|They may not know who owns the garden|They were away in Seattle at the time ~ The man was in Seattle.|They have been kind to the woman ~ The woman says this, not the man.|They already have a garden of their own ~ Nobody says this.|did we ever tell them that it's ours|There is no sign, so they may think it belongs to the building.",
 "How has the woman been behaving toward her new neighbour?|She has been acting suspicious of her|She has been avoiding her completely ~ She looks at her in a strange way, but she does not avoid her.|She has been bringing her soup ~ The neighbour brought her soup.|She has been helping with her children ~ She only says they have three children.|I've been giving that poor woman funny looks|\"Funny looks\" are looks of suspicion.",
 "What do the speakers decide to do?|Share part of the garden|Put a lock on the gate ~ She was going to buy a lock, but she changes her mind.|Put up a sign with their names ~ They only notice that there is no sign.|Ask for their tomatoes back ~ They do not want to accuse anyone.|We could offer it to them|They will offer the new neighbours a row at the back."])]),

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
["Why does the man want Friday off?|To see a family member perform|To go to a wedding ~ The wedding party is for customers.|To hear a famous band ~ He has never heard of the main band.|To prepare for an exam on Saturday ~ The woman has the exam.|My sister's band is playing at the Orpheum|His sister's band is playing.",
 "What does the man imply about his sister?|She was angry with him in the past|She is a very well-known singer ~ Her band only opens the show.|She asked him to bring friends ~ Nobody says this.|She performs at the restaurant ~ They play at the Orpheum.|I heard about it all summer|\"I heard about it all summer\" means she complained for months.",
 "What arrangement do the speakers make for Friday?|The woman will replace him for part of the evening|The woman will work his entire shift ~ That was his first request, but she has an exam.|The man will come back after the main band has played ~ He comes back before the main band.|The man will work until nine thirty ~ 9:30 is when she can be home.|So you don't need the whole night|She works from 6:30 until 9.",
 "What does the woman ask for in return?|That he work on Monday|That he work on Sunday ~ He offers this, but she says no.|That he work both days ~ That was his first offer.|That he help her study ~ She will study on the bus.|I'd rather you took Monday|\"I'd rather you took Monday\" means she prefers Monday.",
 "What must the man do next?|Get permission from Paulo|Buy a shirt from the band ~ He will do that on Friday.|Speak to the wedding guests ~ Nobody says this.|Call his sister about the time ~ He knows the time already.|You'll have to clear it with Paulo|\"Clear it with\" means get permission from."])]),

dict(id="b7", title="The broken bike", intro="You will hear a conversation between a brother and a sister.", A="af_jessica", B="am_adam", an="Mia", bn="Jonah", secs=[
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
["What did the girl do?|She damaged something that is not hers|She fell off a bicycle at the pool ~ She says she only leaned on a hedge.|She lost a part of her brother's bicycle ~ A part is bent, not lost.|She took her father's tools without asking ~ She hid the hammer so her father could not use it.|I did something to your bike|She damaged her brother's bike.",
 "What is the brother most annoyed about?|She waited too long to tell him|She used it without his permission ~ He says \"ask me\" at the end, but the delay is his main complaint.|She tried to fix the chain by herself ~ He does not complain about this.|She told their father before him ~ Their father knows, but that is not what annoys him.|it's Friday, and you did it on Tuesday|It happened on Tuesday, and she tells him on Friday.",
 "Why did the girl hide the hammer?|To stop her father from using it|To repair the bicycle herself ~ She wanted to save the bike.|To play a trick on her brother ~ Her brother is happy about it.|To keep her brother from being angry ~ It has nothing to do with his anger.|Please tell me he hasn't got the hammer out|Her father wanted to fix it with a hammer and might have made it worse.",
 "Why does the brother offer to share the cost?|The bicycle already had a problem|His sister has no job ~ She gets paid on the fifteenth, so she has a job.|The repair is not very expensive ~ It costs $60 or $70, but that is not his reason.|His father told him to do it ~ Nobody says this.|Half that chain was my fault|The chain has come off since the spring, so it is partly his fault.",
 "What are the speakers about to do?|Go to a repair shop together|Go out for tacos first ~ The tacos come after the shop.|Look for the missing hammer ~ Their father is looking for it.|Wait until the fifteenth ~ That is her payday. They are not waiting for it.|There's a place on Ninth that does repairs while you wait|They are going to the shop on Ninth now. \"Get your shoes\" means let's go."])]),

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
["What does the woman think of the book?|She found it very exciting|She found it too long ~ She says 400 pages, but she does not complain.|She found it hard to follow ~ This is the man's problem.|She thought the ending was weak ~ She says everybody will want to talk about the ending.|I haven't been able to put a book down like that in years|\"Can't put it down\" means it is so good that you can't stop.",
 "Why is the man confused by the story?|Two characters share a name|He began reading in the middle ~ He started at the beginning and is on page 90.|Some of the pages are missing ~ No pages are missing. A sticker covers the family tree.|He keeps falling asleep over it ~ Nobody says this.|they're all called Thomas|A father and a son are both called Thomas.",
 "Why does the woman want the man to come to the meeting?|A different opinion would help the discussion|Nobody else in the club is bringing any food ~ The cheese is her joke. The discussion is the real reason.|He could explain the family tree ~ He has not even seen the family tree.|The others would be offended ~ Nobody says this.|We were done in twenty minutes|Last month everybody agreed, and there was nothing to discuss.",
 "What does the woman suggest about Paula?|She has not really read the book|She enjoyed the book very much ~ It sounds like praise, but the woman is being sarcastic.|She is a wealthy woman ~ \"Rich\" is about the book, not money.|She has already told people the ending ~ Nobody says this.|That's what she says when she's only read the back cover|She says \"very rich\" when she has read only the back cover.",
 "What will the man do during the last half-hour?|Stay out of the discussion|Explain his choice for next month ~ It is his turn to choose, but not at that moment.|Finish reading the final pages ~ He may read more tonight, not there.|Go home before the others ~ He stays to do the dishes.|you'd better leave the room for the last half-hour|He does not want to hear the ending, so he will do the dishes."])]),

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
["What news does the man give the woman?|He cannot take part in an event|He has hurt his ankle ~ He says \"the ankle's fine\".|He is moving to Halifax ~ It is only a work trip for a few days.|He has lost one of his clients ~ The opposite: he does not want to lose the client.|I don't think I can do the half marathon|He has to work, so he can't run the race.",
 "Why did the man wait before telling the woman?|He felt bad about it|He hoped the date would be changed ~ He asked if another person could go.|He was away on business ~ The trip has not started yet.|He thought that she already knew ~ Nobody says this.|I felt sick about it|\"Felt sick about it\" means he felt very bad, not ill.",
 "What does the woman say about training with the man?|He gives her a reason to show up|He has been slowing her down ~ The man says this about himself, and she says it is not true.|He talks too much while running ~ She asks this about Andrea.|He started training in February ~ She says she would have stopped in February.|You're the only reason I get out of bed|He waits for her, so she gets up.",
 "Why does the woman say \"That's promising\"?|She expects Andrea to be quiet|She thinks Andrea is a fast runner ~ He has already told her about the speed.|She would like to borrow some books ~ \"Librarian\" is only a sign of a quiet person.|She has met Andrea at the library ~ She has never met her.|She's a librarian|It is a joke: librarians are quiet, and she can't run with a talker.",
 "What will the man most likely do with his race entry?|Use it for a later race|Give it to Andrea ~ Andrea already has her own entry.|Get his ninety dollars back ~ They will not give the money back.|Sell it before the end of the month ~ The end of the month is the limit for moving it.|you can move it to another race|He can move his entry to the race in Victoria in October."])]),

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
["What are the speakers trying to decide?|What to give a colleague|How to raise more money ~ They have $310, and it is enough.|Where to hold a party ~ They do not talk about the place.|Who will replace a teacher ~ Nobody says this.|how are we doing with Mr. Abbott's present|They are choosing a retirement gift.",
 "Why does the man dislike the idea of a watch?|It does not suit someone who has stopped working|It would be too expensive to buy ~ They do not talk about the price of a watch.|Mr. Abbott already owns one ~ Nobody says this.|The other teachers would not agree to pay for it ~ The opposite: the watch has the most votes.|The last thing he needs is to know what time it is|\"The last thing he needs\" means he does not need it at all.",
 "How did the man learn about Mr. Abbott's hobby?|During a drive home|From Mr. Abbott's wife ~ She watches birds with him, but she did not tell them.|From some of the students ~ The students do not know.|By reading his notebook ~ He only heard about the notebook.|I drove him home in the snow last month|Mr. Abbott talked about birds all the way home.",
 "Why do the speakers decide not to involve the children?|Mr. Abbott wants to keep his hobby private|The children do not know Mr. Abbott very well ~ He is their teacher.|The children cannot keep a secret ~ They are not worried about the party.|The book would have no space left ~ Nobody says this.|He's shy about it|He is shy and thinks the kids would laugh.",
 "Why does the woman ask the man to keep quiet?|To avoid more arguments among the staff|To make sure Mr. Abbott is surprised ~ It sounds logical, but she talks about \"the watch people\".|To hide the fact that the photocopier is broken ~ The photocopier is only a joke.|To stop the parents from buying a cake ~ The parents are making the cake, and that is fine.|we'll have to have another meeting|If the people who want a watch find out, there will be another meeting."])]),
]
