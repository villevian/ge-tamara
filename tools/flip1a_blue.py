import json,html,sys
code=sys.argv[1] if len(sys.argv)>1 else ""
out=sys.argv[2] if len(sys.argv)>2 else "draft/index.html"
H={};HINT={}
def key(k,answers,hint,mode="eq",show=None): H[k]={"a":answers,"m":mode,"s":show or answers[0]};HINT[k]=hint
def inp(k,w=220,lab="answer"): return f'<input class="g" data-k="{k}" style="width:{w}px" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="{lab}">'
def fb(*ks): return "".join(f'<div class="fb" id="fb_{k}"></div>' for k in ks)
def ex0(t): return f'<div class="row ex0"><span class="lab">0 · Example</span>{t}</div>'
def ctl(p): return f'<div class="reveal-wrap"><div><button class="chk" type="button" data-check="{p}">Check answers</button><span class="score" id="r_{p}" aria-live="polite"></span></div><button class="reveal-btn" type="button" data-show="{p}" hidden>Show answers</button></div>'
def ta(k,ph=""): return f'<textarea class="g notes" data-k="{k}" placeholder="{ph}" aria-label="Your answer"></textarea>'
def model(k,t): return f'<div class="reveal-wrap"><button class="reveal-btn" type="button" data-model="{k}">Compare with a sample answer</button></div><div class="answers" id="m_{k}"><div class="answers-head">Sample answer</div>{t}</div>'
I1='<svg class="icon-play" viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg><svg class="icon-pause" viewBox="0 0 24 24" fill="currentColor"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
def aud(src,no,t,sub): return f'<div class="player" data-pl><button class="play-btn" type="button" aria-label="Play or pause">{I1}</button><div class="player-info"><div class="player-track-no">{no}</div><div class="player-title">{t}</div><div class="player-sub">{sub}</div></div><div class="player-time">0:00 / 0:00</div><div class="player-progress"><div class="player-progress-bar"></div></div><div class="player-controls"><button class="player-btn-sm" type="button" data-sk="-5">⏪ Back 5s</button><button class="player-btn-sm" type="button" data-sk="5">Forward 5s ⏩</button><button class="player-btn-sm" type="button" data-sp>Speed <span>1×</span></button></div><div class="drive-fallback"><audio class="native" controls preload="metadata" src="{src}"></audio></div></div>'
LEFT={}
def left(n,badge,title,intro,items): LEFT[n]=f'<div class="warmup"><div class="warmup-head"><span class="warmup-badge">{badge}</span><span class="warmup-title">{title}</span></div>'+(f'<p class="warmup-intro">{intro}</p>' if intro else "")+'<div class="strategy">'+"".join(f'<div class="strat-card"><div class="strat-num">{i}</div><div class="strat-text">{x}</div></div>' for i,x in enumerate(items,1))+'</div></div>'
left(1,"How to listen","Three listenings","",["<b>First:</b> play it to the end. Don’t stop, don’t write. Then answer 1A.","<b>Second:</b> pause after each person and do 1B.","<b>Not sure?</b> Listen to that one answer again before you check."])
left(2,"How to listen","From the idea to the words","",["<b>First:</b> play it to the end without stopping. Answer 2A.","<b>Second:</b> listen in short parts and pause when you need to. Do 2B.","<b>Third:</b> listen without pausing. Can you hear every phrase from 2B?"])
LEFT[3]='<div class="grammar-box"><div class="grammar-label">Look at the examples</div><div class="grammar-title">Habits</div><p class="grammar-intro">You heard these sentences in steps 1 and 2.</p><ol class="grammar-examples"><li>These days I <strong>tend to</strong> fall asleep after two pages.</li><li>I <strong>used to</strong> read every night before bed.</li><li>I used to go every Friday with my sister. We<strong>’d buy</strong> the biggest popcorn.</li><li>I <strong>hardly ever</strong> watch documentaries.</li></ol></div>'
left(4,"Before you write","Ask three questions","",["<b>When?</b> Is it about now, or about a time that is over?","<b>If it’s over:</b> is it an action she repeated, or a state like know, live, love?","<b>Who?</b> With he and she, check the ending of the verb."])
left(5,"How to remember","Pull it out of your memory","Trying to remember a word helps you keep it, even if you get it wrong the first time.",["Read the whole chat first. What happens?","Write what you remember. Keep the word list closed.","Press Check and read the hints. Then try again."])
left(6,"Before you start","Three questions from our lesson",'Need more help? Open <a href="https://villevian.github.io/ge-tamara/feedback/2026-12-26.html" target="_blank" rel="noopener">your feedback from 26 December</a>.',["Is it <b>always true</b>? Use the present simple.","Did it <b>happen and finish</b>? Use the past simple.","Is it <b>one of many</b>, or do we <b>both know which one</b>? Choose a or the."])
left(7,"On Tuesday","What we’ll do in class","We won’t repeat your homework. We’ll use it.",["We talk about your list: then and now.","We compare close words: disturb or distract, used to or would.","We disagree politely and choose one film for tonight."])
S=[]
# 1
r=ex0('“Not really. I order all my clothes online.” → Do you <i>go shopping</i> much? · How often: <i>not really</i>')
P=[("a",["go to the cinema","go to the movies","go to cinema"],"Listen for the place: a big screen and popcorn.",["all the time"],"It’s in her very first sentence, before “at least twice a week”.","go to the cinema","all the time"),
("b",["read","read books"],"Listen for “pages” and “before bed”.",["not as much as i'd like","not as much as i would like"],"It’s the first thing you hear. It means “less than I want”.","read","not as much as I’d like"),
("c",["watch tv","watch television"],"What doesn’t this person really have at home?",["hardly ever"],"Two words, the very first ones. They mean “almost never”.","watch TV","hardly ever"),
("d",["listen to music"],"What do you do in the car with a song from an ad?",["every day"],"Two words at the start.","listen to music","every day"),
("e",["go to concerts","go to gigs","go to live concerts"],"Listen for what is “expensive and so commercial”.",["as a rule","as a rule, no","as a rule no"],"Three words before “no”. They mean “usually”.","go to concerts","as a rule (, no)"),
("f",["watch series","watch tv series","watch tv","binge series","watch tv shows"],"What can you binge at the weekend?",["tend to","i tend to","tend to binge"],"Two words after “I”. They mean “usually do”.","watch series","tend to")]
for l,a,h,b,h2,sa,sb in P:
    key("q1b_"+l,a,h,show=sa);key("q1b_"+l+"2",b,h2,show=sb)
    r+=f'<div class="row"><span class="w">{l})</span>Do you {inp("q1b_"+l,170,"question "+l)} much? <span class="nb">How often: {inp("q1b_"+l+"2",180,"how often "+l)}</span>{fb("q1b_"+l,"q1b_"+l+"2")}</div>'
S.append(("Six quick answers","listen · notice","6 min",
 aud("audio/1a-do-you-much.mp3","Unit 1A · Before class · Audio 1","Do you … much?","Six people talk about their free time.")+
 '<p class="ins"><b class="x">1A</b>First listening. Six people talk about their free time. Who sounds most like you, and why?</p>'+ex0('<i>“The third person, because I don’t have a TV either.”</i>')+ta("t1a","The … person, because …")+
 '<p class="ins"><b class="x">1B</b>Second listening. They all answer the same question: <b>Do you … much?</b> Write what each person was asked, and the words they use to say how often.</p>'+r+ctl("q1b")))
# 2
r=ex0('the ending of the space movie → <i>it was so over-the-top</i>')
for l,t,a,h,s in [
("a","the story in the space movie",["fell flat","add up","didn't make sense"],"Ben says two things about it. One means it was weak, the other means it wasn’t logical.","it fell flat / things didn’t add up"),
("b","the crime series",["guessing","gripping","twists and turns"],"Ashley watched six episodes in one night. What did the series do to her till the very last one?","it was gripping / it kept me guessing"),
("c","the documentary",["sensitive issues","teared up","disturbed me"],"It’s about kids and social media. What did it raise, and what happened to Ashley at the end?","it raised sensitive issues / I teared up"),
("d","the comedy with two old guys",["cracked me up","laughed so hard"],"Ashley’s stomach hurt. Why?","it cracked me up"),
("e","the award-winning novel",["wrap my head around","too strange","weird"],"She didn’t understand it. Listen for “my head”.","I couldn’t wrap my head around it"),
("f","the film about the surfing grandma",["speechless","uplifting","cheered me up","life-affirming","life affirming"],"Listen to what the last scene did to Ashley.","it was so uplifting / it left me speechless")]:
    key("q2b_"+l,a,h,"has",s)
    r+=f'<div class="row"><span class="w">{l})</span><span class="it">{t}</span> → {inp("q2b_"+l,380,t)}{fb("q2b_"+l)}</div>'
S.append(("Ashley and Ben choose a film","listen · understand","8 min",
 aud("audio/1a-how-did-you-like-it.mp3","Unit 1A · Before class · Audio 2","Ashley and Ben choose a film","Two friends talk about what they have watched and read.")+
 '<p class="ins"><b class="x">2A</b>First listening. Which film do they choose for tonight, and why is it a good choice for both of them? Write one or two sentences.</p>'+ta("t2a","They choose …")+model("t2a","They choose the small film about a grandma who learns to surf. It cheered Ashley up, and Ben wanted something light, so it suits them both.")+
 '<p class="ins"><b class="x">2B</b>Second listening. People rarely just say “It was good”. They say <b>what it did to them</b>. Write the phrase you hear about each one. One phrase is enough.</p>'+r+ctl("q2b")))
# 3
r=ex0('For a habit now, the simplest choice is the present <i>simple</i>: I <b>watch</b> a film every Friday.')
for l,t,a,h in [
("a",'To say what somebody usually does, we can use ___ to + verb.',["tend"],"Look at example a."),
("b",'For a past habit that is over, we can use ___ to + verb.',["used"],"Look at example b. The word ends in -d."),
("c",'In example c, <b>’d</b> is short for ___.',["would"],"’d can be “had” or something else. After “had” we need a third form, but “buy” is a base form."),
("d",'To make “tend to” negative, you can say: I tend ___ to watch horror films.',["not"],"One small word. It goes before “to”."),
("e",'Hardly ever goes ___ the main verb.',["before","in front of"],"Look at example d and find “watch”. Is hardly ever on its left or on its right?")]:
    key("q3a_"+l,a,h)
    r+=f'<div class="row"><span class="w">{l})</span>{t.replace("___",inp("q3a_"+l,110,"gap "+l))}{fb("q3a_"+l)}</div>'
S.append(("Find the rule yourself","analyse the examples","6 min",
 '<p class="ins"><b class="x">3A</b>Look at the examples in the box. Complete each rule with one word.</p>'+r+ctl("q3a")+
 '<p class="ins"><b class="x">3B</b>Look at these four sentences. Why is the last one wrong? Explain it in your own words.</p><div class="quad"><div>✓ We <b>used to go</b> to the cinema every Friday.</div><div>✓ We <b>would go</b> to the cinema every Friday.</div><div>✓ I <b>used to have</b> a dog.</div><div class="bad">✗ I <b>would have</b> a dog.</div></div>'+ta("t3b","I think it’s because …")+model("t3b","<b>Would</b> works only for actions we repeated in the past: go, buy, sit, watch. Having a dog is a state, not a repeated action, so we need <b>used to</b>. The same goes for be, know, love, live and believe.")))
# 4
G=[("a","know",["used to know","knew"],"Knowing a person is a state. Which form from 3B doesn’t work with states?"),
("b","let",["would let","'d let","used to let","let"],"He did it again and again in the past. Two forms are possible."),
("c","sit",["would sit","'d sit","used to sit","sat"],"The same type of past habit as the one before."),
("d","not / go",["don't tend to go","tend not to go","don't go","do not go","do not tend to go"],"“These days” tells you it’s about now, and it’s negative."),
("e","choose",["tends to choose","chooses"],"A habit now, and it’s about he. Check the ending."),
("f","finish",["finishes"],"After “hardly ever” use the simplest present form. It’s about he."),
("g","fall",["falls","tends to fall"],"“As a rule” means usually. It’s about he."),
("h","love",["used to love","loved"],"Loving something is a state, and it isn’t true now.")]
for l,_,a,h in G: key("q4a_"+l,a,h)
g=lambda l:'<span class="gp">'+inp("q4a_"+l,170,"gap "+l)+f'<small>{l}) {dict((x[0],x[1]) for x in G)[l]}</small></span>'
S.append(("Nina’s free cinema","apply · one story, all the forms","7 min",
 '<p class="ins"><b class="x">4A</b>Read Nina’s story to the end first. Then complete it with the verbs in the right form: <b>used to</b>, <b>would</b>, <b>tend to</b> or the <b>present simple</b>. Sometimes two forms are possible: choose one.</p>'+ex0('When I was a student, I <i>used to live</i> <small>(live)</small> above a tiny cinema. <span class="hint">“Live” is a state, so “would live” is not possible.</span>')+
 f'<div class="story">I {g("a")} the man who sold the tickets, and every Friday he {g("b")} me in for free. My flatmate and I {g("c")} in the back row and eat pizza under our coats.<br>These days everything is different. I {g("d")} out much during the week. On Saturdays we watch something at home, and my husband {g("e")} the film. The funny thing is, he hardly ever {g("f")} one. As a rule, he {g("g")} asleep before the first twist. And me? I {g("h")} horror films, but now I can’t watch them alone in the dark.</div>'+fb(*["q4a_"+x[0] for x in G])+ctl("q4a")))
# 5
C=[("a",["gripping"],"So exciting that you can’t stop. -ing or -ed? It’s about the series, not about Leo."),
("b",["on the edge of my seat","on the edge of the seat"],"Imagine how you sit when you’re very excited. Six words, starting with “on”."),
("c",["twists and turns"],"The story changes direction again and again. Three words, two of them start with the same letter."),
("d",["cracked me up"],"It made her laugh a lot. Three words, past simple."),
("e",["cried my eyes out"],"You said this phrase yourself in our lesson. Four words."),
("f",["sensitive issues"],"Painful topics that are hard to talk about. Two words."),
("g",["box-office hit","box office hit"],"“Box office” is where you buy cinema tickets. Add one more word."),
("h",["commercial"],"Made mainly to make money. One word."),
("i",["over the top","over-the-top"],"Too much! Three words."),
("j",["distracted"],"Did the phone take her attention or her peace? -ing or -ed? It’s about how she felt."),
("k",["disturbing"],"It made him feel worried and uncomfortable. -ing or -ed? It’s about the scene.")]
for l,a,h in C: key("q5a_"+l,a,h)
P5=[("a","I was so excited that I couldn’t sit back and relax.","EDGE",["on the edge of my seat"],"Think of how you sit when a film is very exciting. Start with: It kept me …","It kept me on the edge of my seat."),
("b","He prepared his joke for a week, but nobody laughed.","FLAT",["fell flat"],"Two words after “the joke”. The verb is the past of “fall”.","The joke fell flat."),
("c","I’ve been singing this song since Monday.","HEAD",["out of my head"],"The song is still inside. You can’t get it …","I can’t get this song out of my head."),
("d","I almost cried at the end.","TEAR",["teared up"],"Make a verb from “tear” in the past, and add a small word.","I teared up at the end."),
("e","The film sold millions of tickets.","BOX",["box office hit","box-office hit"],"Where do you buy cinema tickets? Then add a three-letter word for a big success.","It was a box-office hit."),
("f","I’d had a bad day, and that little film made me feel better.","CHEER",["cheered me up"],"Past simple, then “me”, then a small word.","It cheered me up."),
("g","I tried, but I couldn’t understand the plot at all.","WRAP",["wrap my head around"],"Imagine putting your arms around something big. Here it isn’t your arms, it’s your …","I couldn’t wrap my head around the plot."),
("h","Everybody loved the ending, but I felt no emotion.","NOTHING",["did nothing for me"],"Start with: The ending did …","The ending did nothing for me."),
("i","The comedy made me laugh a lot.","CRACK",["cracked me up"],"Past simple, then “me”, then a small word.","The comedy cracked me up."),
("j","The last scene was so amazing that I couldn’t say a word.","LEFT",["left me speechless"],"The last word means “without speech”.","The last scene left me speechless."),
("k","The tickets were expensive, and the show was awful.","WASTE",["waste of money"],"What did you lose? Finish: It was a …","It was a waste of money."),
("l","Too many details in the story made no sense together.","ADD",["didn't add up","did not add up","don't add up","doesn't add up"],"It’s like maths: the numbers don’t give the right result. Make it negative.","Things just didn’t add up.")]
r5=ex0('It wasn’t good, but it wasn’t bad either. <span class="lbl">MIDDLING</span> → <i>It was fair to middling.</i>')
for l,t,cue,a,h,sh in P5:
    key("q5b_"+l,a,h,"has",sh)
    r5+=f'<div class="row"><span class="w">{l})</span>{t} <span class="lbl">{cue}</span><br>{inp("q5b_"+l,560,"new sentence "+l)}{fb("q5b_"+l)}</div>'
w={"a":130,"b":240,"c":190,"d":170,"e":190,"f":180,"g":170,"h":140,"i":160,"j":140,"k":140}
c=lambda l:'<span class="gp in">'+inp("q5a_"+l,w[l],"gap "+l)+f'<small>{l})</small></span>'
def msg(n,t,cl): return f'<div class="msg {cl}"><b>{n}</b>{t}</div>'
S.append(("The film club chat","apply · words in a real conversation","18 min",
 '<p class="ins"><b class="x">5A</b>Three friends are choosing a film for their club. Read the whole chat, then write the missing words from memory. Use the situation: it tells you what the person means.</p>'+ex0('I heard that song in an ad on Monday and I’m still singing it. It’s so <i>catchy</i>!')+
 '<div class="chat">'+msg("Leo",f'Has anyone seen “The Lighthouse Job”? I started it at ten, and suddenly it was 3 a.m. It’s so {c("a")}!',"l")+
 msg("Sara",f'Yes!! The last episode kept me {c("b")}. I forgot to breathe.',"s")+
 msg("Leo",f'And you never know what comes next. So many {c("c")}.',"l")+
 msg("Mia",f'I need something funny. In “Dad Can Dance”, the wedding scene {c("d")}. I laughed so loudly that my neighbour knocked on the wall.',"m")+
 msg("Sara",f'Not “Winter Dog”, please. I watched it on Sunday and {c("e")}. My pillow was wet.',"s")+
 msg("Leo",f'It’s a serious film, though. It raises some {c("f")}, like how lonely old people can be.',"l")+
 msg("Mia",f'What about “Dragon Kings 5”? It made a billion in a week. A real {c("g")}!',"m")+
 msg("Sara",f'Exactly. Toys, T-shirts, burgers with dragons on them… It’s so {c("h")}.',"s")+
 msg("Leo",f'And in the last five minutes there’s a wedding, twins, an explosion AND a singing dragon. Sorry, that’s a bit {c("i")}.',"l")+
 msg("Mia",f'To be honest, I missed the ending. My phone kept buzzing and I got {c("j")}.',"m")+
 msg("Leo",f'Lucky you! There was one really {c("k")} scene with a child in the dark. I couldn’t sleep after it.',"l")+'</div>'+fb(*["q5a_"+x[0] for x in C])+ctl("q5a")+
 '<p class="ins"><b class="x">5B</b>Say it another way. Keep the meaning, but use a phrase from the listening with the word in capitals. You can change the form of that word.</p>'+r5+ctl("q5b")))
# 6
r=ex0('<span class="lbl">Always true now</span><s>My cousin is living in Oslo and have two dogs.</s> → <i>My cousin lives in Oslo and has two dogs.</i><div class="why">A permanent situation takes the present simple. She → lives, has.</div>')
for l,lab,s,why,a,h in [
("a","Always true now","My neighbour is owning a small cinema and show old films every Sunday.","Ask yourself: is it true all the time?",["my neighbour owns a small cinema and shows old films every sunday","my neighbor owns a small cinema and shows old films every sunday"],"Two verbs need the same form. Check the ending of each one."),
("b","Finished story","Last night the lights went out, so I come with candles to the living room.","It happened last night. And which verb means “carry something to a place”?",["last night the lights went out, so i brought candles to the living room","last night the lights went out, so i brought some candles to the living room","last night the lights went out, so i brought the candles to the living room"],"Change “come with” to one verb in the past. Its past form ends in -ought."),
("c","Asking about a number of people","How many was you at the concert?","“You” never goes with “was”, and a small word is missing after “how many”.",["how many of you were there at the concert","how many of you were at the concert","how many of you were there"],"Start with “How many of …”."),
("d","It’s useless","It’s no meaning to watch the second part.","English uses a fixed phrase with “point” here.",["there's no point in watching the second part","there is no point in watching the second part","there's no point watching the second part","there is no point watching the second part"],"There’s no … in + -ing."),
("e","Some or almost none","I speak few languages, so I often watch films without subtitles.","“Few” means almost none. Is that what the person wants to say?",["i speak a few languages, so i often watch films without subtitles"],"Add one very short word."),
("f","a or the","It was really good film, but ending was sad.","The first time you mention a film, it’s one of many. But the film has only one ending.",["it was a really good film, but the ending was sad"],"Two small words are missing: one before “really”, one before “ending”.")]:
    key("q6a_"+l,a,h,show=(a[0][0].upper()+a[0][1:]).replace(" i "," I ").replace("sunday","Sunday")+("?" if l=="c" else "."))
    r+=f'<div class="row"><span class="w">{l})</span><span class="lbl">{lab}</span>{s}<div class="why">{why}</div>{inp("q6a_"+l,640,"correct sentence "+l)}{fb("q6a_"+l)}</div>'
S.append(("Be the editor","evaluate · your patterns from 26 December","6 min",
 '<p class="ins"><b class="x">6A</b>These sentences have the same kinds of mistakes as in our last lesson. Read the question under each one, decide what’s wrong and write the whole sentence correctly.</p>'+r+ctl("q6a")))
# 7
S.append(("Your turn: then and now","create · get ready to talk","8 min",
 '<p class="ins"><b class="x">7A</b>Choose three things you’ve watched, read or listened to: one you loved, one you didn’t, and one from your childhood. Write only the title and what it did to you. We’ll use this list in class.</p>'+ex0('<b>Loved:</b> Harry Potter → <i>kept me on the edge of my seat, even the second time</i>')+
 '<div class="three"><label>One I loved'+ta("t7a1")+'</label><label>One I didn’t like'+ta("t7a2")+'</label><label>One from my childhood'+ta("t7a3")+'</label></div>'+
 '<p class="ins"><b class="x">7B</b>Speak for about 90 seconds. Talk about one thing from your list, and how your film, book or music habits have changed since you were a teenager.</p><p class="hint">If you’d like to, record it as a voice message and send it to me in Telegram. It’s up to you. If you don’t feel like recording, just say it aloud at home. The important thing is that you speak: that’s how new words become yours.</p><p class="hint">Don’t write the whole text. Make a few notes here and speak from them. Then tick what you used.</p>'+ta("t7b","Key words only")+
 '<div class="ticks">'+"".join(f'<label><input type="checkbox" data-k="c7b_{i}"> {t}</label>' for i,t in enumerate(["I used “used to” or “would” for the past","I used “tend to” or “hardly ever” for now","I used at least four phrases from the chat in step 5","I said why, not only what","I said it aloud (or sent a voice message)"],1))+'</div>'+
 '<p class="ins"><b class="x">7C</b>What is still not clear? Write one or two questions. We’ll start with them on Tuesday.</p>'+ta("t7c")))
import re
KINDS=["Listening","Listening 2","Grammar","Practice","Vocabulary","Editing","Speaking"]
nav="".join(f'<button type="button" data-s="{i}" title="{html.escape(s[0])}" aria-label="Step {i}: {html.escape(s[0])}">{i}</button>' for i,s in enumerate(S,1))
def cards(b):
    p=re.split(r'<p class="ins"><b class="x">(\w+)</b>(.*?)</p>',b,flags=re.S);o=p[0]
    for n,t,c in zip(p[1::3],p[2::3],p[3::3]): o+=f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{n}</span><div class="ex-instr">{t}</div></div>{c}</article>'
    return o
secs=""
for i,(t,sub,tm,b) in enumerate(S,1):
    last=i==len(S)
    foot='<div id="warn" class="warn" hidden></div><button class="btn btn-primary" type="button" id="submit">Send to my teacher</button><div class="done" id="done" hidden>Sent ✓ Your teacher can see your answers.</div>' if last else f'<button class="btn btn-primary" type="button" data-next="{i+1}">Next step: {S[i][0]} →</button>'
    secs+=f'<section id="s{i}" class="sec"><div class="section-head"><span class="section-kind">{KINDS[i-1]}</span><h2 class="section-sub" tabindex="-1"><b>{t}</b> · about {tm}</h2></div><div class="work-area"><div class="work-area-left">{LEFT[i]}</div><div class="work-area-right">{cards(b)}<div class="foot">{foot}</div></div></div></section>'
IPA={"catchy":"ˈkætʃi","gripping":"ˈɡrɪpɪŋ","commercial":"kəˈmɜːʃl","uplifting":"ʌpˈlɪftɪŋ","disturbing":"dɪˈstɜːbɪŋ","a box-office hit":"ə ˈbɒks ɒfɪs hɪt","hardly ever":"ˈhɑːdli ˈevə","get distracted":"ɡet dɪˈstræktɪd","leave someone speechless":"ˈspiːtʃləs","raise sensitive issues":"reɪz ˈsensətɪv ˈɪʃuːz"}
V=[("Reactions",[("catchy","easy to remember (a song, an ad)"),("gripping","so exciting you can’t stop"),("keep someone on the edge of their seat","make someone very excited to see what’s next"),("twists and turns","surprising changes in the story"),("crack someone up","make someone laugh a lot"),("cry your eyes out","cry a lot"),("leave someone speechless","amaze someone"),("tear up","almost cry"),("cheer someone up","make someone feel happier"),("can’t get it out of my head","keep thinking about it or singing it"),("can’t wrap my head around it","can’t understand it"),("it did nothing for me","I felt no emotion")]),
("Films",[("a box-office hit","a film that sells a lot of tickets"),("commercial","made mainly to make money"),("over the top","too much, exaggerated"),("fall flat","not work, be boring"),("not add up","not make sense"),("raise sensitive issues","make people think about painful topics"),("uplifting","making you feel happy and hopeful"),("disturbing","making you worried or uncomfortable"),("get distracted","lose your attention"),("fair to middling","just okay"),("a waste of money","not worth the price")]),
("How often",[("all the time","very often"),("as a rule","usually"),("now and then","sometimes"),("hardly ever","almost never"),("tend to do","usually do"),("used to do","did in the past, but not now")])]
voc='<section class="vocab-toggle-wrap"><button class="vocab-toggle-btn" id="vb" type="button" aria-expanded="false" aria-controls="vp"><span class="vt-icon">📖</span><span class="vt-label">Key vocabulary for this lesson</span><span class="vt-count">reactions + films + how often</span><span class="vt-arrow">▾</span></button><div class="vocab-toggle-panel" id="vp" hidden>'+"".join(f'<div class="vt-group"><div class="vt-group-head">{h}</div><div class="vt-list">'+"".join(f'<div class="vt-item"><span class="vt-word">{a}</span>'+(f' <span class="vt-ipa">/{IPA[a]}/</span>' if a in IPA else '')+f' <span class="vt-gloss">{b}</span></div>' for a,b in l)+'</div></div>' for h,l in V)+'</div></section>'
css="".join(re.findall(r'(?s)<style.*?>(.*?)</style>',open('/home/claude/ge-tamara/lessons/listening-1a-v2.html',encoding='utf8').read()))
gr="".join(re.findall(r'(?s)<style.*?>(.*?)</style>',open('/home/claude/outcomes-b2-3rd-edition/units/unit-01-entertainment/1a-what-kind-of-things/student/grammar.html',encoding='utf8').read()))
css+="\n/* grammar box from the class grammar page */\n"+gr[gr.index('.grammar-box{'):gr.index('.grammar-ref{')]
# classwork is yellow, homework is blue
for a,b in {"--yellow:#F2B900":"--yellow:#8ECBF2","--yellow-dark:#D9A700":"--yellow-dark:#1F78B8","--yellow-soft:#FFF4CC":"--yellow-soft:#E3F2FC","--focus:#FFE68C":"--focus:#BFE1F8","--bg:#faf9f6":"--bg:#f1f8fd","#f0d47a":"#a8d3ef","#fffbe8":"#eaf5fd","#fafaf7":"#f4f9fd","--line:#e8e8e8":"--line:#dfe8ef"}.items():
    assert a in css,a; css=css.replace(a,b)
css+="""
/* homework additions */
html{color-scheme:light;scroll-padding-top:84px}.home{min-height:44px;font-size:14px;white-space:nowrap}.crumb a.home{color:#fff}.st.ok{color:#047857}.st.err{color:#b03a2e}
.hwlead{font-size:14.5px;color:var(--muted);max-width:62ch;margin-top:12px}
nav.steps{position:sticky;top:0;z-index:6;background:var(--bg);max-width:1400px;margin:0 auto;padding:14px 40px;display:flex;gap:8px;overflow-x:auto}
nav.steps button{flex:none;width:44px;height:44px;background:#fff;border:1px solid var(--line);font-family:inherit;font-size:15px;font-weight:700;color:var(--muted);cursor:pointer}nav.steps button.ok{background:var(--yellow)!important;border-color:var(--yellow)!important;color:var(--ink)}nav.steps button.on{background:var(--ink)!important;border-color:var(--ink)!important;color:#fff}
main{padding-top:20px}.sec{display:none}.sec.on{display:block}h2.section-sub{outline:0}h2.section-sub b{color:var(--ink);font-size:18px;font-weight:700}
body.layout-horizontal .work-area-left{top:84px;max-height:calc(100vh - 100px)}body.layout-horizontal .exercise-card{margin-bottom:20px}.work-area-left .warmup .strategy{margin:0}.strat-text{font-size:13.5px}.warmup-intro a{color:var(--warmup-accent);font-weight:600}
.row input.g{min-height:38px;padding:5px 10px}.row .w,.w{font-weight:700;color:var(--muted);margin-right:6px}.it{font-weight:600}.nb{display:inline-block}.row s{color:var(--muted)}.why{font-size:13px;color:var(--muted);line-height:1.5;margin:2px 0 4px}
.ex0{background:#fff;border:1px dashed #a8d3ef}.ex0 i{font-style:normal;font-weight:700;color:#047857}.lab{font-size:12px;font-weight:700;color:var(--yellow-dark);margin-right:10px}.lbl{display:inline-block;font-size:12px;font-weight:700;background:var(--yellow-soft);color:#155a8c;padding:1px 9px;margin-right:8px}.hint{font-size:13px;color:var(--muted)}
.g.right{border-color:var(--success)!important;background:#ecfdf5!important}.g.wrong{border-color:#d08a1d!important;background:#fff9ec!important}.g:disabled{opacity:1;color:var(--ink);-webkit-text-fill-color:var(--ink)}.g:focus-visible,button:focus-visible,a:focus-visible,summary:focus-visible{outline:3px solid #6bb5e8;outline-offset:1px}
.fb{display:none;font-weight:500;line-height:1.5;margin-top:4px}.fb.no,.fb.sh{display:block;background:none!important;border:0}.fb.no{color:#855508}.fb.sh{color:#047857}
textarea.notes{display:block;background:#fff;resize:vertical;overflow:hidden;font-size:14.5px;line-height:1.5}textarea.notes::placeholder{color:#767676}.chk,.reveal-btn{min-height:44px}.reveal-btn[aria-disabled=true]{opacity:.75}.answers{font-size:14px;line-height:1.6}.answers.show{display:block}
.quad{display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:14.5px}.quad div{background:#ecfdf5;padding:11px 14px}.quad .bad{background:#fff1f0}
.story{font-size:15.5px;line-height:2.7;margin-top:8px}.gp{display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.2;margin:0 3px 8px}.gp small{font-size:12px;color:var(--muted);margin-top:3px}.gp input.g{border:0;border-bottom:2px solid var(--yellow-dark);background:var(--yellow-soft);font-family:inherit;font-size:14.5px;font-weight:600;color:var(--ink);text-align:center;height:38px;padding:0 8px;max-width:100%}
.gp.in{flex-direction:row;gap:4px;vertical-align:middle;margin:0 2px}.gp.in small{order:-1;margin:0}
.chat{display:grid;gap:10px;margin-top:14px}.msg{max-width:88%;padding:11px 15px;font-size:14.5px;line-height:1.8;border:1px solid var(--line);background:#fff}.msg>b{display:block;font-size:12.5px;line-height:1.5;color:var(--yellow-dark)}.msg.s{background:var(--yellow-soft);border-color:#c5e2f5;justify-self:end}.msg.m{background:#f4f9fd}
.three{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}.three label{font-size:14px;font-weight:600}.three .notes{margin-top:6px}.ticks{margin-top:10px}.ticks label{display:flex;align-items:center;gap:10px;min-height:44px;font-size:14.5px}.ticks input{width:20px;height:20px;flex:none;accent-color:var(--yellow-dark)}
.foot{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:flex-end;margin:4px 0 30px}.btn{min-height:46px}.warn,.done{flex:1 1 100%;background:#fff;border-left:4px solid var(--yellow-dark);padding:12px 16px;font-size:14px}.done{border-color:var(--success);color:#047857}.tcom{max-width:1320px;margin:16px auto 0;background:#fff;border-left:4px solid var(--yellow);padding:12px 16px;font-size:14.5px;white-space:pre-wrap}
@media(max-width:860px){nav.steps{padding:12px 20px;gap:6px}nav.steps button{width:42px}.foot .btn{width:100%;justify-content:center}.section-head{flex-wrap:wrap;gap:8px 14px}.g,.row input.g,.gp input.g,textarea.notes{font-size:16px!important}.player-btn-sm{min-height:44px}.msg{max-width:96%}.foot-credit{padding:0 20px 30px}}
@media(max-width:600px){.vt-count{display:none}.vt-arrow{margin-left:auto}.quad{grid-template-columns:1fr}.nb{display:block}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""
js='''const SB="https://zuegojpfhgigsvyrnymt.supabase.co",SK="sb_publishable__Xn8xRhne9Hp2ckaXu6xCQ_MOe52bng",LESSON="GE B2 Tamara 1A: Before class",CODE=__CODE__,KEY=__KEY__,HINT=__HINT__;
const $=i=>document.getElementById(i),A=(s,r=document)=>[...r.querySelectorAll(s)],LS="hw:"+LESSON+":"+(CODE||"preview");let timer,submitted=false,ready=false,state={checked:{},shown:{}};
const rpc=(f,b)=>fetch(SB+"/rest/v1/rpc/"+f,{method:"POST",headers:{apikey:SK,"Content-Type":"application/json"},body:JSON.stringify(b)}).then(async r=>{const t=await r.text();if(!r.ok)throw Error(t);return t?JSON.parse(t):null});
const norm=s=>(s||"").toLowerCase().replace(/[\\u2018\\u2019`]/g,"'").replace(/[.,!?;:"\\u201c\\u201d]/g," ").replace(/\\s+/g," ").trim();
const ok=(k,v)=>{const x=norm(v);return !!x&&KEY[k].a.some(a=>KEY[k].m==="has"?x.includes(norm(a)):x===norm(a))};
const el=k=>document.querySelector('.g[data-k="'+k+'"]'),group=p=>Object.keys(KEY).filter(k=>k.startsWith(p+"_")),words=v=>(v||"").trim().split(/\\s+/).filter(Boolean).length;
const grow=t=>{t.style.height="auto";t.style.height=Math.max(80,t.scrollHeight+3)+"px"};
function collect(){const a={};A(".g[data-k]").forEach(x=>a[x.dataset.k]=x.value);A("input[type=checkbox][data-k]").forEach(x=>a[x.dataset.k]=x.checked?"1":"");a._state=JSON.stringify(state);return a}
function scores(){const r={};for(const k in KEY){const p=k.split("_")[0];r[p]=r[p]||[0,0];r[p][1]++;if(!state.shown[p]?ok(k,el(k).value):(state.shown[p][k]===1))r[p][0]++}const o={};for(const p in r)o[p]=r[p].join("/");return o}
function status(t,c=""){$("st").textContent=t;$("st").className="st "+c}
async function save(){if(!ready)return;try{localStorage.setItem(LS,JSON.stringify(collect()))}catch(e){}if(!CODE){status("Draft: answers are not sent anywhere");return}
 status("Saving…");try{await rpc("save_hw",{p_code:CODE,p_lesson:LESSON,p_answers:collect(),p_score:scores(),p_submitted:submitted});status("Saved ✓","ok");return true}catch(e){status("Not saved online. Your answers are kept on this device.","err");return false}}
const later=()=>{clearTimeout(timer);timer=setTimeout(save,1200)};
function check(p){let n=0;const g=group(p);g.forEach(k=>{const e=el(k),f=$("fb_"+k),y=ok(k,e.value);if(y)n++;e.classList.toggle("right",y);e.classList.toggle("wrong",!y);f.className="fb"+(y?"":" no");const l=k.split("_")[1].replace(/2$/,"");f.textContent=y?"":l+") "+(e.value.trim()?"Not yet. ":"Empty. ")+HINT[k]});
 $("r_"+p).textContent=n+" / "+g.length+(n===g.length?" · All correct!":" · Read the hints and try again");document.querySelector('[data-show="'+p+'"]').hidden=n===g.length||!g.some(k=>el(k).value.trim());state.checked[p]=1}
function show(p){const first=!state.shown[p];if(first)state.shown[p]={};group(p).forEach(k=>{const e=el(k),f=$("fb_"+k);if(first)state.shown[p][k]=ok(k,e.value)?1:0;const y=state.shown[p][k]===1;e.disabled=true;e.classList.toggle("right",y);e.classList.toggle("wrong",!y);f.className="fb"+(y?"":" sh");f.textContent=y?"":k.split("_")[1].replace(/2$/,"")+") Answer: "+KEY[k].s});
 document.querySelector('[data-show="'+p+'"]').hidden=true;document.querySelector('[data-check="'+p+'"]').hidden=true;$("r_"+p).textContent="Answers shown"}
function missing(s){return A(".g[data-k],input[type=checkbox][data-k]",s).filter(x=>x.type==="checkbox"?!x.checked:!x.value.trim()).length}
function marks(){A("nav button").forEach(b=>b.classList.toggle("ok",missing($("s"+b.dataset.s))===0));A("[data-model]").forEach(b=>b.setAttribute("aria-disabled",words(el(b.dataset.model).value)<8))}
function go(n,scroll=true){A(".sec").forEach(s=>s.classList.toggle("on",s.id==="s"+n));A("nav button").forEach(b=>{const on=b.dataset.s==n;b.classList.toggle("on",on);on?b.setAttribute("aria-current","step"):b.removeAttribute("aria-current")});A("audio").forEach(a=>a.pause());A("textarea",$("s"+n)).forEach(grow);if(scroll){const h=$("s"+n).querySelector("h2");h.closest(".section-head").scrollIntoView();h.focus({preventScroll:true})}}
A("nav button").forEach(b=>b.onclick=()=>go(b.dataset.s));A("[data-next]").forEach(b=>b.onclick=()=>go(b.dataset.next));
A("[data-check]").forEach(b=>b.onclick=()=>{check(b.dataset.check);save()});A("[data-show]").forEach(b=>b.onclick=()=>{show(b.dataset.show);save()});
A("[data-model]").forEach(b=>b.onclick=()=>{const k=b.dataset.model,m=$("m_"+k);if(words(el(k).value)<8){b.textContent="Write at least 8 words first";return}b.textContent="Compare with a sample answer";m.classList.toggle("show")});
const vb=$("vb");vb.onclick=()=>{const o=vb.getAttribute("aria-expanded")==="true";vb.setAttribute("aria-expanded",!o);$("vp").hidden=o};
const fm=s=>isFinite(s)?Math.floor(s/60)+":"+String(Math.floor(s%60)).padStart(2,"0"):"0:00",SPD=[1,0.9,0.75,1.25];
A("[data-pl]").forEach(p=>{const a=p.querySelector("audio"),b=p.querySelector(".play-btn"),trk=p.querySelector(".player-progress"),up=()=>{if(a.duration){p.querySelector(".player-progress-bar").style.width=a.currentTime/a.duration*100+"%";p.querySelector(".player-time").textContent=fm(a.currentTime)+" / "+fm(a.duration)}};let i=0;
 b.onclick=()=>a.paused?a.play().catch(()=>{}):a.pause();a.addEventListener("play",()=>b.classList.add("playing"));["pause","ended"].forEach(e=>a.addEventListener(e,()=>b.classList.remove("playing")));["timeupdate","loadedmetadata","seeked"].forEach(e=>a.addEventListener(e,up));up();
 trk.onclick=e=>{const r=trk.getBoundingClientRect();if(a.duration)a.currentTime=(e.clientX-r.left)/r.width*a.duration};A("[data-sk]",p).forEach(x=>x.onclick=()=>{a.currentTime=Math.max(0,Math.min(a.duration||0,a.currentTime+ +x.dataset.sk))});const sp=p.querySelector("[data-sp]");sp.onclick=()=>{i=(i+1)%SPD.length;a.playbackRate=SPD[i];sp.querySelector("span").textContent=SPD[i]+"×"}});
A("audio").forEach(a=>a.addEventListener("play",()=>A("audio").forEach(x=>{if(x!==a)x.pause()})));
document.addEventListener("input",e=>{const t=e.target;if(!t.dataset||!t.dataset.k)return;if(t.tagName==="TEXTAREA")grow(t);t.classList.remove("right","wrong");const f=$("fb_"+t.dataset.k);if(f)f.className="fb";marks();later()});
async function send(){const b=$("submit");submitted=true;b.disabled=true;const r=await save();b.disabled=false;$("warn").hidden=true;if(CODE&&!r){submitted=false;$("warn").hidden=false;$("warn").textContent="It wasn’t sent. Check your internet and press the button again.";return}b.textContent=CODE?"Sent ✓ · Send again":"Draft: nothing was sent";if(CODE)$("done").hidden=false}
let warned=false;$("submit").onclick=()=>{const m=A(".sec").map((s,i)=>[i+1,missing(s)]).filter(x=>x[1]);if(m.length&&!warned){warned=true;$("warn").hidden=false;$("warn").textContent="Some tasks are still empty: step "+m.map(x=>x[0]).join(", ")+". You can go back, or send it anyway.";$("submit").textContent="Send anyway";return}warned=false;send()};
(async()=>{let a=null;if(CODE)try{const d=(await rpc("get_my_hw",{p_code:CODE,p_lesson:LESSON})||[])[0];if(d){a=d.answers;submitted=!!d.submitted;if(d.teacher_comment){$("tcom").hidden=false;$("tcomt").textContent=d.teacher_comment}}}catch(e){}
 if(!a)try{a=JSON.parse(localStorage.getItem(LS)||"null")}catch(e){}
 if(a){A(".g[data-k]").forEach(x=>{if(a[x.dataset.k]!=null)x.value=a[x.dataset.k]});A("input[type=checkbox][data-k]").forEach(x=>x.checked=a[x.dataset.k]==="1");try{state=Object.assign(state,JSON.parse(a._state||"{}"))}catch(e){}for(const p in state.checked)check(p);for(const p in state.shown)show(p)}
 if(submitted){$("submit").textContent="Sent ✓ · Send again";$("done").hidden=false}ready=true;marks();go(/^#[1-9]$/.test(location.hash)&&$("s"+location.hash[1])?location.hash[1]:1,false);status(CODE?"Your answers save automatically":"Draft: answers are not sent anywhere")})();'''
js=js.replace("__CODE__",json.dumps(code)).replace("__KEY__",json.dumps(H,ensure_ascii=False)).replace("__HINT__",json.dumps(HINT,ensure_ascii=False))
page=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Tamara 1A · Before class</title><meta name="claude:search" content="A seven-step flipped-classroom homework page for B2 English: two short listenings, habit forms (used to, would, tend to), film vocabulary in a group chat, error correction and a speaking task."><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>{css}</style></head><body class="layout-horizontal">
<nav class="crumb" aria-label="You are here"><div class="crumb-left"><span>Unit 1 · Entertainment</span><span class="crumb-sep">›</span><span>1A</span><span class="crumb-sep">›</span><span class="crumb-current">Before class</span></div><div class="crumb-left"><span class="st" id="st" role="status">Loading…</span><a class="btn btn-primary home" href="https://villevian.github.io/ge-tamara/">🏠 My dashboard</a></div></nav>
<header class="lesson-head"><div><div class="lesson-tag"><span class="lesson-tag-num">1A</span><span class="lesson-tag-section">Homework · Before class</span></div><h1 class="lesson-title">What kind of things are you into?</h1><p class="hwlead">Listen, find the rules and learn the words at home. In class on Tuesday we use the time to talk. It takes about an hour. You can do it in two parts: steps 1–4, then 5–7.</p></div>
<aside class="lesson-outcomes"><div class="lesson-outcomes-label">After this homework, you can:</div><ul><li class="active">talk about habits now and in the past</li><li>say what a film did to you, not only “it was good”</li><li>choose between used to and would</li><li>bring your own list to our conversation</li></ul></aside></header>
<div class="tcom" id="tcom" hidden><b>Teacher’s comment</b><div id="tcomt"></div></div>{voc}<nav class="steps" aria-label="Steps">{nav}</nav><main>{secs}</main><p class="foot-credit">Valentyna Hordiienko · Middle Learning Architect</p><script>{js}</script></body></html>'''
open(out,"w",encoding="utf8").write(page)
print(len(page),len(H))
json.dump(H,open("keys.json","w"))
