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
AN=[("always","My routine: always like this"),("now","A period: it will change")]
VOC=[("Always or just for now",[("I don’t usually … / I usually …","a habit, always true"),("at the moment · these days","just for now, this period"),("this week I’m …-ing","only this week"),("not as a rule","usually no, but sometimes yes"),("at least twice a week","two times a week or more")]),
("From Tuesday",[("I can’t wrap my head around it","I can’t understand it, it’s too difficult"),("baffled","very confused","ˈbæfld"),("mediocre","not very good, just average","ˌmiːdiˈəʊkə"),("go on holiday · go to a concert","on + something that takes time; to + a place or an event"),("How do you say …?","ask for a word in English")])]
S=[]
S.append(("Meaning","Why two tenses?","13 min",left("Look closer","The tense itself tells a story","",[
 "<b>Grammar is the plan of the house, words are the bricks.</b> The tense you choose already tells the other person something, even without extra words.",
 "<b>Present simple = my routine, how it is in general.</b> Today, tomorrow, next month, it’s the same. <i>I have a dog. I’m a teacher. I work a lot</i> = I’m a person who works a lot.",
 "<b>Present continuous = a period of my life.</b> Life is made of periods: this minute → today → this week → these days. <i>This week I’m working a lot. I’m not wearing jeans</i> = for now, it will change.",
 "<b>You don’t need to say why or for how long.</b> The continuous already says “it’s temporary”, so the other person asks: <i>Oh, why? What happened?</i>"]),
 T("1A","Two stories, two sentences. Which sentence goes with which story?")+
 '<div class="box"><b>Story A.</b> Hannah grew up in a family where women never wore trousers. She still feels strange in them, so she only wears skirts and dresses.</div>'+
 '<div class="box"><b>Story B.</b> Hannah put on some weight over the holidays. None of her ten pairs of jeans fit at the moment. She knows it will change in a month or two.</div>'+
 OPT("c1j",[
 ("a","Story A:",[("dont","She doesn’t wear jeans."),("isnt","She isn’t wearing jeans.")],"dont","Story A is who she is, always: present simple."),
 ("b","Story B:",[("dont","She doesn’t wear jeans."),("isnt","She isn’t wearing jeans.")],"isnt","Story B is a period that will change: continuous."),
 ("c","Which sentence makes the other person ask “Oh, why? What happened?”",[("dont","She doesn’t wear jeans."),("isnt","She isn’t wearing jeans.")],"isnt","The continuous tells them something has changed for a while.")],"Routine, or a period?")+
 T("1B","From this minute to these days. Is it my routine, or a period?")+ex0('I’m a teacher. → <i>My routine: always like this</i>')+OPT("c1p",[
 ("a","Sorry, I can’t talk now. I’m having a lesson.",AN,"now","this minute"),
 ("b","Today I’m working a lot. I have six lessons.",AN,"now","today"),
 ("c","This week I’m working a lot.",AN,"now","this week"),
 ("d","These days I’m working a lot. It’s the end of the year.",AN,"now","these days"),
 ("e","I work a lot. I’m that kind of person.",AN,"always","who I am"),
 ("f","I have a dog.",AN,"always","Tomorrow I’ll wake up and still have a dog.")],"Is it who I am, or this period?")+
 T("1C","Now pairs. What does the other person understand? Then say why.")+OPT("c1a",[
 ("a","I don’t wear jeans.",AN,"always",""),("b","I’m not wearing jeans.",AN,"now",""),
 ("c","She works from home.",AN,"always",""),("d","She’s working from home this month.",AN,"now",""),
 ("e","We’re staying with my mum over the holidays.",AN,"now",""),("f","We stay with my mum every summer.",AN,"always",""),
 ("g","He’s reading Harry Potter in English.",AN,"now",""),("h","He reads for twenty minutes before bed.",AN,"always","")],"Who I am, or this period?")+
 T("1D","Make it true for you. One thing in your life: what is your routine, and what is different in this period?")+ex0('I usually <b>get up</b> at six, but this week I’<b>m sleeping</b> till nine.')+ta("n1b","My two sentences")+
 T("1E","Some verbs are never a period, they’re a state. Choose the right form.")+OPT("c1c",[
 ("a","I ___ a cat.",[("have","have"),("having","’m having")],"have","Having a cat isn’t something you start and finish quickly. It’s a state."),
 ("b","We ___ lunch. Can I call you back?",[("have","have"),("having","’re having")],"having","have lunch = an action: we’re eating now."),
 ("c","I ___ what you mean.",[("understand","understand"),("understanding","’m understanding")],"understand","understand is a state."),
 ("d","I ___ the answer, sorry.",[("dontknow","don’t know"),("notknowing","’m not knowing")],"dontknow","know is a state."),
 ("e","She ___ a new phone. Hers broke yesterday.",[("needs","needs"),("needing","’s needing")],"needs","need is a state."),
 ("f","This soup ___ amazing!",[("tastes","tastes"),("tasting","is tasting")],"tastes","Here taste = how it is, a quality: simple.")],"State or action?")))
S.append(("Reading","Three short dialogues","9 min",left("Read in roles","How we do it","",[
 "First fill in the verbs.","Then we read each dialogue aloud: you’re the first person, I’m the second. Then we swap.","Listen for the time words: <i>this year, this month, at the moment, usually, every evening</i>."]),
 '<div class="box"><b>A · On the phone, 31 December</b> · Olivia and Ethan</div>'+T("2A","Put the verbs in the right form.")+rows("c2a",[
 ("1","<b>Olivia:</b> Hi! What ___ (you / do)?",V("are you doing"),"It’s happening right now, on the phone.","are you doing"),
 ("2","<b>Ethan:</b> I ___ (cook) a huge dinner for tonight.",V("'m cooking"),"Right now, today.","’m cooking"),
 ("3","<b>Ethan:</b> We ___ (have) twelve guests tonight.",V("'re having"),"have guests = an event, an action, not owning.","’re having"),
 ("4","<b>Olivia:</b> Twelve! ___ (you / always / celebrate) at home?",V("do you always celebrate"),"always = a habit.","Do you always celebrate"),
 ("5","<b>Ethan:</b> Not as a rule. We usually ___ (go) to my sister’s,",V("go"),"usually = a habit.","go"),
 ("6","<b>Ethan:</b> … but this year she ___ (stay) in Spain.",V("'s staying","is staying"),"this year = just for now.","’s staying"),
 ("7","<b>Olivia:</b> Lucky her! I ___ (not do) anything special tonight.",V("'m not doing"),"tonight = now, this period.","’m not doing"),
 ("8","<b>Ethan:</b> Then come over! We ___ (need) someone to help with the dessert.",V("need"),"need is a state.","need")],w=200,gw=170)+
 '<div class="box"><b>B · At work</b> · Lauren and Mark</div>'+T("2B","Put the verbs in the right form.")+rows("c2b",[
 ("1","<b>Lauren:</b> You look exhausted. ___ (you / sleep) badly these days?",V("are you sleeping"),"these days = this period.","Are you sleeping"),
 ("2","<b>Mark:</b> A bit. We ___ (move) offices this month,",V("'re moving"),"this month = just for now.","’re moving"),
 ("3","<b>Mark:</b> … so I ___ (work) late every day.",V("'m working"),"every day, but only this month: just for now.","’m working"),
 ("4","<b>Lauren:</b> Normally you ___ (leave) at five, right?",V("leave"),"normally = a habit.","leave"),
 ("5","<b>Mark:</b> Yes. I ___ (hate) working late, but it’s only for two weeks.",V("hate"),"hate is a state.","hate"),
 ("6","<b>Mark:</b> The new office ___ (look) nice,",V("looks"),"look = seem: a state.","looks"),
 ("7","<b>Mark:</b> … but I ___ (not understand) the new booking system. I’m totally baffled.",V("don't understand"),"understand is a state.","don’t understand")],w=200,gw=170)+
 '<div class="box"><b>C · About a series</b> · Hannah and Chris</div>'+T("2C","Put the verbs in the right form.")+rows("c2c",[
 ("1","<b>Hannah:</b> ___ (you / watch) anything good at the moment?",V("are you watching"),"at the moment = just for now.","Are you watching"),
 ("2","<b>Chris:</b> Yes, a sci-fi series with aliens. I ___ (watch) one episode every evening.",V("watch","'m watching"),"every evening = a habit (both are possible: watch is more neutral).","watch"),
 ("3","<b>Chris:</b> Honestly? It’s mediocre. The plot ___ (not make) sense,",V("doesn't make"),"a fact about the series: always true.","doesn’t make"),
 ("4","<b>Chris:</b> … and I can’t wrap my head around the endings. <b>Hannah:</b> So why ___ (you / still / watch) it?",V("are you still watching"),"still … now: this period.","are you still watching"),
 ("5","<b>Chris:</b> Because my wife ___ (love) it!",V("loves"),"love is a state.","loves"),
 ("6","<b>Chris:</b> She ___ (think) it’s a masterpiece.",V("thinks"),"think = an opinion: a state.","thinks")],w=200,gw=170)+
 T("2D","Read each dialogue aloud with me. Then change one detail so that it’s about you.")+ex0('“We usually go to my sister’s” → <i>We usually stay at home, but this year we’re going to friends.</i>')))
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
 T("4","These sentences are from our lesson on Tuesday. Write the correct sentence. The reason is next to each one.")+
 "".join([])+rows("c4",[
 ("a","I’m having a cat right now. <span class='why'>have = стан, тому Simple · have (own) is a state</span>",["have a cat"],"Can you finish having a cat?","I have a cat.","has"),
 ("b","Maybe people just saving pictures. <span class='why'>звичка → Simple; -ing без am/is/are не буває · a habit; -ing needs am/is/are</span>",["people just save","people save"],"A general habit: present simple.","Maybe people just save pictures.","has"),
 ("c","They are not showing so much emotions. <span class='why'>загалом про фільми → Simple; emotions злічувані → many · in general: simple; many + countable</span>",["don't show so many","do not show so many","don't show as many","do not show as many"],"In general, and emotions can be counted.","They don’t show so many emotions.","has"),
 ("d","It’s very long movies. <span class='why'>movies — множина → they · plural noun → they</span>",["they're very long","they are very long"],"Movies = plural.","They’re very long movies.","has"),
 ("e","We go on concerts at least twice a year. <span class='why'>концерт — подія → to · an event → go to</span>",["go to concerts"],"A concert is an event at a place.","We go to concerts at least twice a year.","has"),
 ("f","How to say “збагнути”? <span class='why'>у питанні потрібне do you · a question needs do you</span>",["how do you say"],"A question needs do you.","How do you say “збагнути”?","has"),
 ("g","She sitted next to me. <span class='why'>неправильне дієслово sit – sat – sat · irregular verb</span>",["she sat"],"sit – sat – sat","She sat next to me.","has"),
 ("h","I’m not understanding the end of the film. <span class='why'>understand — стан → Simple · understand is a state</span>",["don't understand","do not understand"],"understand is a state.","I don’t understand the end of the film.","has")],w=460)))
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
