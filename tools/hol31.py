# Tamara holiday homework after 31.12: short dialogues, 10 minutes a day (promised on 29.12)
from lib import *
def V(*a):
    out=[]
    for x in a:
        for y in {x, x.replace("'m"," am").replace("'re"," are").replace("'s"," is"), x.replace("n't"," not").replace("don not","do not").replace("doesn not","does not"), x.replace("'m"," am").replace("'re"," are").replace("'s"," is").replace("n't"," not")}:
            if y not in out: out.append(y)
    return out
DAYS=[
("Day 1","New Year’s morning","Emily and Jack",[
 ("Emily","Happy New Year! What ___ (you / do) right now?",V("are you doing"),"right now"),
 ("Jack","Nothing! I ___ (lie) on the sofa with a cup of tea.",V("'m lying","am lying"),"now"),
 ("Emily","Me too. I usually ___ (go) for a run on the first of January, but not this year.",V("go"),"usually = a habit"),
 ("Jack","Why not?","",""),
 ("Emily","My knee ___ (hurt) a bit, so I’m taking it easy this week.",V("hurts","'s hurting"),"both possible"),],
 "What are you doing on New Year’s morning? What do you usually do?"),
("Day 2","A new hobby","Grace and Ben",[
 ("Grace","You look tired. ___ (you / sleep) enough?",V("are you sleeping"),"these days"),
 ("Ben","Not really. I ___ (learn) to play the guitar at the moment, and I practise every night.",V("'m learning"),"at the moment"),
 ("Grace","Wow! ___ (you / like) it?",V("do you like"),"like is a state"),
 ("Ben","I love it, but my neighbours ___ (not seem) very happy about it!",V("don't seem"),"seem is a state"),],
 "Are you learning anything new at the moment?"),
("Day 3","A strange film","Sophie and Daniel",[
 ("Sophie","What ___ (you / think) of the film?",V("do you think"),"opinion"),
 ("Daniel","Honestly? I ___ (not get) it. I can’t wrap my head around the ending.",V("don't get"),"a state: understand"),
 ("Sophie","Me neither. I was completely baffled.","",""),
 ("Daniel","I ___ (think) the second half was mediocre.",V("think"),"opinion"),],
 "Tell me about a film or a book that you couldn’t wrap your head around."),
("Day 4","At the shop","Rachel and Tom",[
 ("Rachel","Why ___ (you / buy) so much chocolate?",V("are you buying"),"right now"),
 ("Tom","We ___ (have) a party on Saturday. My sister is coming from London.",V("'re having"),"an event, a plan"),
 ("Rachel","Nice! ___ (she / come) every year?",V("does she come"),"every year = a habit"),
 ("Tom","Not as a rule. She ___ (work) in Dubai this year, so it’s a big surprise.",V("'s working","is working"),"this year"),],
 "Who are you seeing in January? Is it usual or special?"),
("Day 5","Working from home","Megan and Luke",[
 ("Megan","Where are you? I can hear birds!","",""),
 ("Luke","I ___ (work) from the garden today. Normally I go to the office.",V("'m working"),"today"),
 ("Megan","Lucky you! I ___ (sit) in a meeting room with no windows.",V("'m sitting"),"now"),
 ("Luke","Poor you! How often ___ (you / work) from home?",V("do you work"),"how often = a habit"),],
 "How often do you work or study from home? Where are you sitting right now?"),
("Day 6","Concert plans","Chloe and Ryan",[
 ("Chloe","___ (you / go) to concerts much?",V("do you go"),"a habit"),
 ("Ryan","At least twice a year. Actually, I ___ (go) to a jazz concert tonight!",V("'m going"),"a plan for tonight"),
 ("Chloe","Jazz? I ___ (not understand) jazz. It always sounds the same to me.",V("don't understand"),"a state"),
 ("Ryan","Come with me. Maybe you ___ (need) to hear it live!",V("need"),"a state"),],
 "Do you go to concerts much? What kind of music do you like?"),
("Day 7","A busy month","Anna and Mike",[
 ("Anna","How’s your course going?","",""),
 ("Mike","It’s hard. We ___ (have) exams this month, so I’m studying every evening.",V("'re having","have"),"this month"),
 ("Anna","And what about the weekends?","",""),
 ("Mike","As a rule, I ___ (not study) at weekends. That’s my rule for staying sane!",V("don't study"),"as a rule = a habit"),],
 "What are you doing this month that you don’t usually do?"),
("Day 8","Back to normal","Kate and Josh",[
 ("Kate","So, the holidays are over. ___ (you / feel) ready for work?",V("do you feel","are you feeling"),"both possible"),
 ("Josh","Not at all! I ___ (still / sleep) till ten every day.",V("'m still sleeping"),"this period"),
 ("Kate","Me too. But I ___ (know) what you mean: it’s hard to go back.",V("know"),"a state"),
 ("Josh","Let’s go on holiday again!","",""),],
 "How are you feeling about going back to your normal week? Write three sentences: usually / this week / a state verb."),
]
S=[]
for i,(day,title,names,lines,q) in enumerate(DAYS,1):
    p=f"d{i}";o=f'<div class="box"><b>{title}</b> · {names}</div>';n=0;items=[]
    for who,t,a,h in lines:
        if a:
            n+=1;k=f"{p}_{n}";key(k,a,"Always, or just for now? "+h,"eq",a[0])
            t=t.replace("___",inp(k,170,"gap "+str(n)),1)
            o+=f'<div class="row"><span class="w">{n})</span><b>{who}:</b> {t}{fb(k)}</div>'
        else:
            o+=f'<div class="row"><span class="w"></span><b>{who}:</b> {t}</div>'
    body=T(f"{i}A","Read the dialogue and put the verbs in the right form.")+o+ctl(p)+T(f"{i}B","Read it aloud twice: once slowly, once at normal speed.")+T(f"{i}C",q)+ta(f"n{i}","Two or three sentences")
    S.append(("10 minutes",f"{day}: {title}","",left("Remember","Always, or just for now?","",["<b>Always / a habit</b> → present simple: <i>I usually go…</i>","<b>Now / this period</b> → am / is / are + -ing: <i>This week I’m sleeping…</i>","<b>States stay simple</b>: have, know, understand, need, like, think (opinion)"]),body))
OUT="holiday-2026-12-31.html"
build({**HW,"num":"1A","tag":"Holiday homework · 1–11 January","h1":"Short dialogues: ten minutes a day","lead":"One short dialogue for each day of the holidays. Fill in the verbs, read it aloud, and write two or three sentences about yourself. Ten minutes a day is enough.","out":["choose between always and just for now without thinking","read short dialogues aloud fluently","use the phrases from our lessons about yourself"],"lesson":"GE B2 Tamara 1A: Holiday dialogues"},S,[],OUT)
