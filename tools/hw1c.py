from lib import *
from c1 import V
FR=pic("friedrich-wanderer.jpg","A man with a stick stands on a rock with his back to us and looks at mountains and fog","Caspar David Friedrich, Wanderer above the Sea of Fog, about 1818")
ME='<div class="pics">'+pic("metsu-man-writing.jpg","A young man in black writes a letter at a table covered with a red rug","Gabriel Metsu, Man Writing a Letter")+pic("metsu-woman-reading.jpg","A woman in yellow and orange reads a letter while her maid looks at a painting of the sea","Gabriel Metsu, Woman Reading a Letter")+'</div>'
S=[]
S.append(("Vocabulary","Talking about pictures","8 min",FR,
T("3A","Read the definitions. Say each word in bold aloud. The word <b>subtle</b> has a silent letter: which one?")+ql(["<b>Bold</b> colours are very bright, strong and clear, whereas <b>subtle</b> colours are not strong or bright. They’re softer and more delicate.","If a painting is <b>conventional</b>, it’s traditional and not new or different in any way.","If a painting is <b>dramatic</b>, it contains a lot of exciting action.","If it’s <b>atmospheric</b>, a painting creates a special mood, such as a feeling of romance or mystery.","<b>Abstract</b> paintings represent concepts, ideas or emotions, whereas <b>realistic</b> paintings show people, objects or events in a more photographic way.","If it’s <b>ambiguous</b>, the meaning of the work isn’t clear. It’s <b>open to interpretation</b>.","If a painting shows a <b>domestic</b> scene, you see moments related to home and family."])+
T("3B","Which adjectives could describe this painting? Choose three or four and say why.")+ex0('<i>“It’s not domestic at all, because he’s alone in the mountains.”</i>')+ta("t3b","I’d say it’s … because …")+model("t3b","I’d say it’s dramatic and atmospheric, because the fog creates a feeling of mystery. It’s also ambiguous: we can’t see his face, so we don’t know how he feels. The meaning is open to interpretation.")))
S.append(("Vocabulary","What do you see, what do you guess?","10 min",FR,
T("4","Which of these sentences about the painting do you agree with? Look carefully at the words in bold.")+
"".join(f'<div class="row"><span class="w">{i}</span>{t}<br>{opt(f"t4_{i}",[("yes","I agree"),("no","I don’t agree")])}</div>' for i,t in enumerate(["The main character has his back to the viewer, which <b>creates</b> a feeling of mystery.","He <b>looks as if</b> he’s lost in thought.","He’s <b>obviously</b> a sad and lonely man.","He <b>seems to</b> be the most important thing in the painting.","He <b>appears to</b> be looking for something better than what he has.","He <b>looks</b> very proud. I <b>get the impression</b> he feels very pleased with himself.","He <b>looks like</b> a very wealthy man.","It <b>must</b> be somewhere in Europe. It <b>could well</b> be France."],1))+
T("5","Don’t look at exercise 4. Complete the sentences describing different paintings with words and phrases from it.")+
rows("q5",[("1","I think it could ___ be Spain or Italy in this picture.",["well"],"One word. It makes “could” stronger.",None),
("2","Everyone looks ___ they’re having a really good time in this picture.",["as if","as though","like"],"After the gap there’s a whole sentence: “they’re having …”.","as if"),
("3a","I get the ___ she’s been crying.",["impression"],"A noun. “I get the …” means “it seems to me”.",None),
("3b","(the same picture) She ___ really upset.",["looks","seems","appears"],"A verb before an adjective. Check the ending: she.","looks"),
("4","They’ve ___ just moved in and are redecorating the whole flat, from the look of it.",["obviously","clearly"],"You’re sure, because you can see it. It ends in -ly.",None),
("5a","They ___ all be students.",["must"],"You’re almost sure. A modal verb.",None),
("5b","That looks ___ a university canteen to me.",["like"],"After the gap there’s a noun, not a sentence.",None),
("6","Everyone in this picture ___ to be queuing or waiting for something.",["seems","appears"],"A verb before “to be”. Everyone is singular.","seems / appears")])))
S.append(("Listening","A guide in a gallery","17 min",ME+left("How to listen","Three listenings","",["<b>First:</b> play it to the end. Don’t stop, don’t write. Then do 7.","<b>Second:</b> pause when you need to and answer 8.","<b>Third:</b> listen without pausing and look at the paintings. Can you see everything he talks about?"]),
T("6","Before you listen, look at the two paintings. Who are these people, how are they feeling, and what might the connection between the two works be? Use words from exercises 3 and 4.")+ex0('<i>“The man looks as if he’s writing something important.”</i>')+ta("t6","The man … The woman … I get the impression that …")+
T("7","Listen to a guide telling visitors about the two paintings. Which six adjectives from exercise 3 does he use? Write all six in one line.")+aud("audio/1c-gallery-guide.mp3","Unit 1C · Exercises 7 and 8","A guide in a gallery","Two paintings by Gabriel Metsu")+
rows("q7",[("a","The six words:",["conventional","realistic","interpretation","domestic","bold","subtle"],"You need all six. Two are about style, one is about home, two are about colours, and one is the phrase “open to …”.","conventional, realistic, open to interpretation, domestic, bold(er), subtle","all")],620)+
T("8","Listen again and answer the questions in a few words.")+
rows("q8",[("1","Where was the artist from?",["leiden","holland","netherlands","dutch"],"The guide says the city just before the year 1629.","Leiden, in Holland","has"),
("2","Was he well known when he was alive?",["yes","admired","successful","quite","he was"],"“Widely admired and reasonably …”","Yes, he was widely admired and quite successful.","has"),
("3","In what way are the two paintings connected?",["together","love letter","letter to her","same letter","companion","his letter","her letter"],"What is he writing, and what is she reading?","They belong together: he’s writing a love letter, and she’s reading it.","has"),
("4","In what way might the viewer’s first impression of the paintings be wrong?",["calm","trouble","passion","emotion","storm","surface","conventional"],"They look quiet. What lies beneath the surface?","They seem calm and conventional, but beneath the surface there’s trouble and passion.","has"),
("5","Why did the painter include the globe and the Turkish rug?",["travel","wealth","rich","money","man of the world","world"],"What do they tell us about the man?","To show that he’s well travelled and wealthy.","has"),
("6","Why did the painter include the landscape and seascape paintings within these paintings?",["symbol","hidden","love","man of the world","stormy","nature of love","meaning"],"The sea is stormy. What could that be a symbol of?","They have a hidden meaning: he’s a man of the world, and the stormy sea is a symbol of difficult love.","has")])))
S.append(("Grammar","Adjectives and adverbs","12 min",gbox("Look at the examples","Adjectives and adverbs","These are from the talk in exercise 7.",["a symbol of the <strong>difficult, stormy</strong> nature of love","She looks <strong>calm</strong> and <strong>content</strong>.","Look <strong>carefully</strong> and you’ll notice that …","These may look like <strong>fairly</strong> conventional, <strong>fairly</strong> realistic pieces.","<strong>Sadly</strong>, though, he died at the age of 37."]),
T("9","Look at the examples and complete the rules.")+
rows("q9",[("1a","Adjectives are often used ___ nouns (before or after).",["before"],"Look at “stormy nature”.",None),
("1b","Adjectives are also used ___ the verbs be, look, become, seem, get, taste, etc. (before or after).",["after"],"Look at “she looks calm”.",None),
("2a","Most adverbs are formed by adding ___ to the adjective, but some have the same form: fast, hard and later.",["-ly","ly"],"careful → carefully","-ly"),
("2b","Adverbs can be used to modify verbs, ___, other adverbs and whole clauses or sentences.",["adjectives","adjective"],"“Fairly conventional”: what kind of word is conventional?",None)])+
T("10","Complete the sentences with the adjectives in brackets. Change them into adverbs where necessary.")+
rows("q10",[("1a","___, Van Gogh did much of his best work …",["famously"],"(severe / famous) It comments on the whole sentence.","Famously"),
("1b","… while suffering from ___ depression.",["severe"],"(severe / famous) It’s before a noun.",None),
("2a","The painting was ___ damaged in a fire …",["severely"],"(severe / unfortunate) How badly was it damaged?",None),
("2b","… and, ___, it couldn’t be restored.",["unfortunately"],"(severe / unfortunate) It shows the speaker’s opinion.",None),
("3a","This ___ landscape is by the British artist Kieron Williamson.",["lovely"],"(amazing / lovely) Careful: this adjective already ends in -ly.",None),
("3b","___, he was only nine when he painted it.",["amazingly"],"(amazing / lovely) It comments on the whole sentence.","Amazingly"),
("4a","___, some people will just think it’s …",["obviously"],"(obvious / hopeful / weird) “Of course”.","Obviously"),
("4b","… ___,",["weird"],"(obvious / hopeful / weird) After “it’s” we need an adjective.",None),
("4c","but ___ some will like it, and it may even change the way they think.",["hopefully"],"(obvious / hopeful / weird) “I hope that …”",None),
("5a","___, Picasso’s work was quite realistic, …",["initially"],"(experimental / gradual / initial) “At first”.","Initially"),
("5b","… but it soon changed and ___ became more and more …",["gradually"],"(experimental / gradual / initial) Step by step.",None),
("5c","… ___.",["experimental"],"(experimental / gradual / initial) After “became” we need an adjective.",None),
("6a","There is a ___ debate about these …",["serious"],"(honest / serious / amazing) Before a noun.",None),
("6b","… ___ Chinese prints, because, well,",["amazing"],"(honest / serious / amazing) Before a noun again.",None),
("6c","___ speaking, they were stolen before they were donated to the museum.",["honestly"],"(honest / serious / amazing) A fixed phrase with “speaking”.",None)])+
'<p class="hint">Want to know more? Open <a href="grammar-reference-unit-1.html#2">Grammar reference 1C</a>.</p>'))
S.append(("Speaking","Prepare to present a painting","10 min",pic("velazquez-las-meninas.jpg","A small princess in a white dress with her maids, a painter and a big dog","Diego Velázquez, Las Meninas, 1656 (part of the painting)")+'<div class="box"><b>Useful language</b><br>The painting shows …<br>In the background / At the back of the picture, you can (just) see …<br>In the foreground / At the front of the picture, there is …<br>To the right / left of the (man) …<br>In the (bottom / top right-hand) corner of the painting, you can (just) see …</div>',
T("11A","This is your painting for class. Make notes.")+"".join(f'<div class="row">{t}{ta(f"t11{i}")}</div>' for i,t in enumerate(["what’s happening in the painting","the impression and feelings you have about it","information about the painter and the people in the picture (you can invent this if you want)","extra comments that start with adverbs such as Interestingly, Sadly, Actually"],1))+
T("11B","Present your painting aloud. Imagine that ten people in a gallery are listening to you.")+'<p class="hint">If you’d like to, record it as a voice message and send it to me in Telegram. It’s up to you. If you don’t feel like recording, just say it aloud at home. The important thing is that you speak.</p>'+
ticks("c11",["I said where things are: in the foreground, to the left of …","I said how sure I was: must, could well, looks as if","I started at least two sentences with an adverb","I said it aloud (or sent a voice message)"])+T("11C","What is still not clear? Write one or two questions for our lesson.")+ta("t11q")))
for k in ns['H']:
    s=ns['H'][k]
    if s['s'] is None: s['s']=s['a'][0]
build({**HW,"num":"1C","tag":"Homework · Before class","h1":"In the picture","lead":"Learn to say what you see, what you guess and how sure you are. The exercises have the same numbers as in the book. We’ll do 1, 2 and 12 in class. It takes about an hour: do steps 1–3 first, then 4–5.","out":["describe a picture with precise adjectives","say how sure you are: must, could well, looks as if","follow a guide in a gallery","choose between adjectives and adverbs"],"lesson":"GE B2 Tamara 1C: Before class"},S,V,"before-class-1c.html")
