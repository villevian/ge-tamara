# Tamara 31.12: present simple or continuous (Vale 29.12: "I don't wear / I'm not wearing, slowly and with a lot of examples")
from lib import *
import re as _re
def V(*a):
    out=[]
    for x in a:
        for y in {x, x.replace("I'm","I am").replace("'m"," am").replace("'re"," are").replace("'s"," is"),
                  x.replace("n't"," not").replace("don not","do not").replace("doesn not","does not"),
                  x.replace("'m"," am").replace("'re"," are").replace("'s"," is").replace("n't"," not")}:
            if y not in out: out.append(y)
    return out
def OPT(p,items,hint="Always, or just for now?"):
    o=""
    for l,t,vals,ans,why in items:
        k=f"{p}_{l}";key(k,[ans],why or hint,"eq",dict(vals)[ans])
        o+=f'<div class="row"><span class="w">{l})</span>{t}<br>{opt(k,vals)}{fb(k)}</div>'
    return o+ctl(p)
R=[("ever","Really? Is it always like that?"),("why","Oh, why? What’s happened?")]
AN=[("always","My routine: always like this"),("now","A period: it will change")]
VOC=[("Always or just for now",[("I don’t usually … / I usually …","a habit, always true"),("at the moment · these days","just for now, this period"),("this week I’m …-ing","only this week"),("not as a rule","usually no, but sometimes yes"),("at least twice a week","two times a week or more")]),
("From Tuesday",[("I can’t wrap my head around it","I can’t understand it, it’s too difficult"),("baffled","very confused","ˈbæfld"),("mediocre","not very good, just average","ˌmiːdiˈəʊkə"),("go on holiday · go to a concert","on + something that takes time; to + a place or an event"),("How do you say …?","ask for a word in English")])]
S=[]
EXPL=[
 ("Two tenses, two meanings","<b>Present simple</b> is what happens in general: <i>так завжди</i>. It’s your routine. <i>I’m a teacher. I have a dog</i>: I know that tomorrow I’ll wake up and I’ll still have a dog, and the day after tomorrow too.<br><b>Present continuous</b> is an action that is going on for some time. It makes the action specific for <b>this period</b>."),
 ("I don’t wear jeans / I’m not wearing jeans","<i>I don’t wear jeans</i> = I don’t wear them at all. Maybe I’m from a country where women don’t wear trousers, or jeans just aren’t my thing.<br><i>I’m not wearing jeans</i> = for now. I put on some weight, and none of my jeans fit. But I know I’ll lose it, and my ten pairs are waiting for me at home. <b>Simple is about routine. Continuous is about something temporary.</b>"),
 ("The tense already says it","When I say <i>I’m not wearing jeans</i>, I don’t need to say “because” or “for how long”. The continuous itself tells the other person: it’s temporary. So they ask: <i>Oh, why?</i> When I say <i>I don’t wear jeans</i>, it’s clear: I don’t do it at all."),
 ("A period can be wider","Continuous is what’s happening right now, this minute. But we can make the period wider: this hour, today (<i>Today I’m working a lot. I have six lessons.</i>), this week (<i>This week I’m working a lot.</i>), these days (<i>Now I’m working a lot: it’s the end of the year.</i>). <b>Our life is made of periods, and we show these periods with the continuous.</b>"),
 ("Routine or period?","<i>I work a lot</i> = today, tomorrow, in a month: it’s your routine, you’re a person who works a lot.<br><i>This week I’m working a lot</i> = just this piece of time inside your life."),
 ("Why not “I’m having a dog”?","<i>I’m having a lesson / breakfast</i>: here <i>have</i> is part of an expression, an action that starts and finishes. But having a dog, a phone or a habit isn’t something you quickly start and finish. It’s a state, so: <i>I have a dog.</i>"),
 ("Why grammar matters","Words are the bricks. Grammar is the plan of the house: it tells you where everything goes. And grammar gives meaning: the same words in a different tense tell a different story.")]
ex_html='<div class="box"><b>How we explained it on Tuesday</b><div class="read" style="margin-top:8px">'+"".join(f"<p><b>{i}. {h}.</b><br>{t}</p>" for i,(h,t) in enumerate(EXPL,1))+'</div></div>'
S.append(("Meaning","Why two tenses?","13 min",left("Think about meaning","Ask yourself","",[
 "Is it my routine, how it is in general?","Or is it a period that will change?","What does the other person understand without extra words?","What would they ask me?"]),
 T("1","Read the explanation from our lesson on Tuesday aloud, point by point. After each point, give me one example from your own life.")+ex_html+ta("n1","My examples")+
 T("1A","What does each sentence tell the listener? What would they ask? Write it in your own words.")+
 "".join(f'<div class="row"><span class="w">{l})</span><b>{t}</b><br>{ta("n1a_"+l,"The listener understands … They would ask …")}</div>' for l,t in [("a","“I’m not wearing jeans.”"),("b","“I don’t wear jeans.”"),("c","“These days I’m working a lot.”"),("d","“I work a lot.”")])+
 T("1B","Change the tense. What changes in the meaning? Explain.")+
 "".join(f'<div class="row"><span class="w">{l})</span><b>{t}</b><br>{ta("n1b_"+l,"With the other tense, it means …")}</div>' for l,t in [("a","We live in Kyiv. → We’re living in Kyiv."),("b","My son plays the piano. → My son’s playing the piano."),("c","She doesn’t eat meat. → She isn’t eating meat."),("d","I read a lot. → I’m reading a lot.")])+
 T("1C","A friend thinks that “I’m not wearing jeans” means “I never wear jeans”. Explain to her why it’s the other way round. Use your own example, not jeans.")+ta("n1c","My explanation")+
 T("1D","Your life in periods. Write about you.")+
 "".join(f'<div class="row"><span class="w">{l})</span>{t}<br>{ta("n1d_"+l)}</div>' for l,t in [("a","<b>My routine:</b> something that is true today, tomorrow and in a month."),("b","<b>Right now, this minute:</b>"),("c","<b>Today:</b>"),("d","<b>This week / these days:</b> something different from my routine. Why?")])+
 T("1E","Why is “I’m having a cat” strange, but “I’m having breakfast” is fine? Explain in one or two sentences.")+ta("n1e","Because …")))
DLG=[("A · On the phone, 31 December","Olivia and Ethan",[("Olivia","Hi! What are you doing?"),("Ethan","I’m cooking a huge dinner. We’re having twelve guests tonight."),("Olivia","Twelve! Do you always celebrate at home?"),("Ethan","Not as a rule. We usually go to my sister’s, but this year she’s staying in Spain."),("Olivia","Lucky her! I’m not doing anything special tonight. I’m so tired."),("Ethan","Then come over! We need someone to help with the dessert.")],
 [("1","“We usually go to my sister’s.”",AN,"always"),("2","“This year she’s staying in Spain.”",AN,"now"),("3","“I’m not doing anything special tonight.”",AN,"now"),("4","“We need someone to help.”",[("state","A state: need"),("now","A period: it will change")],"state")],
 "Olivia says “I’m not doing anything special tonight.” What would you ask her? And what do <b>you</b> usually do on 31 December?"),
("B · At work","Lauren and Mark",[("Lauren","You look exhausted. Are you sleeping badly these days?"),("Mark","A bit. We’re moving offices this month, so I’m working late every day."),("Lauren","But normally you leave at five, right?"),("Mark","Yes, and I hate working late. The new office looks nice, but I don’t understand the new booking system. I’m totally baffled.")],
 [("1","“I’m working late every day.” Every day… so why continuous?",[("always","Because it’s his routine"),("now","Because it’s only this month")],"now"),("2","“Normally you leave at five.”",AN,"always"),("3","“I hate working late.”",[("state","A state: hate"),("now","A period: it will change")],"state"),("4","Which sentence tells you that Mark’s life will be normal again soon?",[("a","We’re moving offices this month"),("b","The new office looks nice")],"a")],
 "Be Lauren. Give Mark one piece of advice for this period, and ask him one question about his normal week."),
("C · About a series","Hannah and Chris",[("Hannah","Are you watching anything good at the moment?"),("Chris","A sci-fi series with aliens. I watch one episode every evening."),("Hannah","Is it good?"),("Chris","Honestly? It’s mediocre. The plot doesn’t make sense, and I can’t wrap my head around the endings."),("Hannah","So why are you still watching it?"),("Chris","Because my wife loves it! She thinks it’s a masterpiece.")],
 [("1","Hannah asks “Are you watching anything…?”, not “Do you watch…?”. Why?",[("now","She’s asking about this period of his life"),("always","She’s asking about his routine")],"now"),("2","“The plot doesn’t make sense.”",[("fact","A fact about the series"),("now","A period: it will change")],"fact"),("3","“Why are you still watching it?” What does Hannah think?",[("now","It’s strange: he should stop soon"),("always","He always watches series")],"now")],
 "Is there something you’re watching or reading at the moment just because someone else loves it? Tell me, with “at the moment” and “mediocre” or “baffled”.")]
b2=""
for i,(t,who,lines,qs,task) in enumerate(DLG):
    L="abc"[i]
    b2+=f'<div class="box"><b>{t}</b> · {who}<div class="read" style="margin-top:8px">'+"".join(f"<p><b>{w}:</b> {x}</p>" for w,x in lines)+'</div></div>'
    b2+=T(f"2{L.upper()}","Read it aloud with me in roles. Then decide: what does each sentence tell you?")+OPT(f"d2{L}",[(n,q,o,ans,"") for n,q,o,ans in qs],"")
    b2+=T(f"2{L.upper()}+",task)+ta(f"n2{L}","Your answer")
S.append(("Reading","Three short dialogues","9 min",left("Read and think","Why this tense?","",[
 "Read each dialogue aloud in roles: you’re the first person, I’m the second.","Then decide what each sentence tells the listener: routine, or a period?","Then react, as in real life."]),b2))
S.append(("Grammar","Verbs with two meanings","6 min",left("Look closer","Same verb, different job","",[
 "<b>think</b>: <i>I think it’s mediocre</i> (opinion, simple) · <i>I’m thinking about a trip</i> (considering, continuous).",
 "<b>have</b>: <i>I have a cat</i> (own, simple) · <i>We’re having lunch / a party / a great time</i> (action).",
 "<b>see</b>: <i>I see what you mean</i> (understand, simple) · <i>I’m seeing my dentist on Monday</i> (meeting, plan).",
 "<b>look</b>: <i>You look tired</i> (seem, simple) · <i>Why are you looking at me?</i> (action)."]),
 T("3A","Choose the right form.")+OPT("c3a",[
 ("a","___ it’s a good idea.",[("think","I think"),("thinking","I’m thinking")],"think","Opinion: simple."),
 ("b","___ about learning Swedish properly.",[("think","I think"),("thinking","I’m thinking")],"thinking","think about = consider: continuous."),
 ("c","___ my dentist on Monday.",[("see","I see"),("seeing","I’m seeing")],"seeing","A meeting, a plan: continuous."),
 ("d","Oh, ___. That makes sense now.",[("see","I see"),("seeing","I’m seeing")],"see","see = understand: simple."),
 ("e","We ___ a great time here!",[("have","have"),("having","’re having")],"having","have a good time = an experience now."),
 ("f","Why ___ at me like that?",[("doyou","do you look"),("areyou","are you looking")],"areyou","look at = an action right now.")],"Opinion or action?")+
 T("3B","Answer with the verbs from the box.")+ql(["What do you <b>think</b> about New Year’s resolutions?","What <b>are</b> you <b>thinking</b> about doing in 2027?","Who <b>are</b> you <b>seeing</b> during the holidays?","<b>Are</b> you <b>having</b> a good holiday so far? Why, or why not?"])+ta("n3b","Notes")))
S.append(("Accuracy","Fix my sentences","9 min",left("From our lesson on Tuesday","Before you correct","",[
 "Is it always true, or just for now?","Is the verb a state (<i>have, know, want, like</i>)?","Is there a small word missing: <i>to, do, am / is / are</i>?"]),
 T("4","These sentences are from our lesson on Tuesday. Write the correct sentence. First decide: is it a routine, a period or a state? Then fix it.")+
 "".join([])+rows("c4",[
 ("a","I’m having a cat right now.",["have a cat"],"Can you finish having a cat?","I have a cat.","has"),
 ("b","Maybe people just saving pictures.",["people just save","people save"],"A general habit: present simple.","Maybe people just save pictures.","has"),
 ("c","They are not showing so much emotions.",["don't show so many","do not show so many","don't show as many","do not show as many"],"In general, and emotions can be counted.","They don’t show so many emotions.","has"),
 ("d","It’s very long movies.",["they're very long","they are very long"],"Movies = plural.","They’re very long movies.","has"),
 ("e","We go on concerts at least twice a year.",["go to concerts"],"A concert is an event at a place.","We go to concerts at least twice a year.","has"),
 ("f","How to say “збагнути”?",["how do you say"],"A question needs do you.","How do you say “збагнути”?","has"),
 ("g","She sitted next to me.",["she sat"],"sit – sat – sat","She sat next to me.","has"),
 ("h","I’m not understanding the end of the film.",["don't understand","do not understand"],"understand is a state.","I don’t understand the end of the film.","has")],w=460)))
S.append(("Speaking","Usually, but this week …","12 min",left("Say it like this","Two pictures in one answer","",[
 "Usually I …, but this week I’m …","As a rule, I … · Not as a rule.","At the moment I’m … · These days I’m …","I … at least twice a week."]),
 T("5A","Your normal week and your holiday week. Choose four topics. Say what you usually do and what you’re doing this week. I’ll ask questions.")+
 '<div class="box">get up · work or study · cook · watch · read · do sport · see friends · go to bed · speak English · go out</div>'+
 ex0('Usually I <b>get up</b> at six because I start work at eight. This week I’<b>m sleeping</b> till nine and I’<b>m not checking</b> my emails at all!')+ta("n5a","My four topics")+
 T("5B","Phone call, 31 December. You call me. Ask what I’m doing right now, and tell me what people usually do in Sweden on New Year’s Eve and what you’re doing this year. Then we swap.")+
 ex0('“Hi! What are you doing?” · “Swedes usually watch fireworks at midnight, but this year we’re staying at home.”')+ta("n5b","Notes")))
S.append(("Wrap-up","One minute, no notes","5 min",left("Today you practised","Look how much you can say","",[
 "what is always true and what is just for now","state verbs that stay simple","verbs with two meanings: think, have, see, look","your own sentences from Tuesday, now correct"]),
 T("6A","Talk for one minute: <b>my normal life and my holiday life</b>. No notes.")+
 T("6B","What can you do better than an hour ago?")+ticks("c6b",["I can explain I don’t wear jeans / I’m not wearing jeans","I know which verbs stay simple","I can use think and have in two ways","I can talk about my normal week and this week"])+
 T("6C","🎯 Exit task. Write three sentences about yourself: one that is <b>always</b> true, one that is true <b>just for now</b>, and one with a <b>state</b> verb. Use a phrase from the Use today box in each.")+
 '<textarea class="g notes" data-k="n6c" placeholder="1. Always:" aria-label="Sentence 1"></textarea><textarea class="g notes" data-k="n6c2" placeholder="2. Just for now:" aria-label="Sentence 2"></textarea><textarea class="g notes" data-k="n6c3" placeholder="3. A state verb:" aria-label="Sentence 3"></textarea>'))
OUT="class-1a-2026-12-31.html"
for _k in list(HINT): HINT[_k]=""  # Vale 31.12: no hints that give away answers on the student page (TB only)
build({**CL,"num":"1A","tag":"In class · Thursday 31 December","h1":"I don’t wear jeans, or I’m not wearing jeans?","lead":"Why does English need two present tenses at all? Because the tense itself tells the other person something: this is my routine, or this is just a period of my life. Today we take it slowly, with a lot of examples.","out":["understand why English has two present tenses","hear what each tense tells the other person","keep state verbs simple","talk about your routine and this period"],"lesson":"GE B2 Tamara 1A: In class 31 Dec"},S,VOC,OUT)
# Use today box (same as 29.12)
CH=["I don’t usually … / I usually …","at the moment · these days","this week I’m …-ing","not as a rule","at least twice a week","I can’t wrap my head around it","baffled","mediocre","go on holiday · go to a concert","How do you say …?"]
p=G+OUT; s=open(p,encoding='utf8').read()
css=('.use-today{max-width:1400px;margin:18px auto 0;padding:0 40px}.use-today .ut{background:#fff4cc;border:1px solid #f2b900;border-left:6px solid #f2b900;border-radius:14px;padding:16px 20px}'
 '.use-today h2{font-size:17px;margin-bottom:4px}.use-today p{font-size:14px;color:#5a4a10;margin-bottom:10px}.use-today .ug{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:6px 16px}'
 '.use-today label{display:flex;align-items:center;gap:10px;min-height:40px;font-size:15px;font-weight:600;cursor:pointer}.use-today input{width:20px;height:20px;flex:none;accent-color:#D9A700}'
 '.use-today .uc{margin-top:8px;font-weight:800;font-size:15px}.why{display:block;font-size:13px;color:#6b5200;background:#fff8e1;padding:3px 8px;margin:4px 0 6px;border-left:3px solid #f0d47a}@media(max-width:700px){.use-today{padding:0 16px}}</style>')
s=s.replace('</style>',css,1)
box=('<section class="use-today" id="use-today"><div class="ut"><h2>🎯 Use today</h2><p>Ten phrases for today. Every time you really say one, tick it. Goal: <b>6 or more</b>.</p><div class="ug">'
 +''.join(f'<label><input type="checkbox" data-k="use_{i}"> {t}</label>' for i,t in enumerate(CH,1))+'</div><div class="uc" id="ucount">Used today: 0 / 10</div></div></section>')
assert s.count('<nav class="steps"')==1
s=s.replace('<nav class="steps"',box+'<nav class="steps"')
s=s.replace('</body>','<script>(function(){function c(){var b=document.querySelectorAll("#use-today input[type=checkbox]"),n=0;b.forEach(function(x){if(x.checked)n++});var e=document.getElementById("ucount");if(e)e.textContent="Used today: "+n+" / 10"+(n>=6?"  ✓ goal reached!":"")}document.addEventListener("change",c);setInterval(c,1500);c()})();</script></body>')
open(p,'w',encoding='utf8').write(s); print("use-today ok")
