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
from rule31 import RULE
S.append(("Meaning","Why two tenses?","13 min",left("Think about meaning","Ask yourself","",[
 "Is it my routine, how it is in general?","Or is it a period that will change?","What does the other person understand without extra words?","What would they ask me?"]),
 T("1","Read the rule aloud, block by block. After each block, give me one example from your own life.")+RULE+ta("n1","My examples")+
 T("1A","What does each sentence tell the listener? What would they ask? Write it in your own words.")+
 "".join(f'<div class="row"><span class="w">{l})</span><b>{t}</b><br>{ta("n1a_"+l,"The listener understands … They would ask …")}</div>' for l,t in [("a","“I’m not wearing jeans.”"),("b","“I don’t wear jeans.”"),("c","“These days I’m working a lot.”"),("d","“I work a lot.”")])+
 T("1B","Change the tense. What changes in the meaning? Explain.")+
 "".join(f'<div class="row"><span class="w">{l})</span><b>{t}</b><br>{ta("n1b_"+l,"With the other tense, it means …")}</div>' for l,t in [("a","We live in Kyiv. → We’re living in Kyiv."),("b","My son plays the piano. → My son’s playing the piano."),("c","She doesn’t eat meat. → She isn’t eating meat."),("d","I read a lot. → I’m reading a lot.")])+
 T("1C","A friend thinks that “I’m not wearing jeans” means “I never wear jeans”. Explain to her why it’s the other way round. Use your own example, not jeans.")+ta("n1c","My explanation")+
 T("1D","Your life in periods. Write about you.")+
 "".join(f'<div class="row"><span class="w">{l})</span>{t}<br>{ta("n1d_"+l)}</div>' for l,t in [("a","<b>My routine:</b> something that is true today, tomorrow and in a month."),("b","<b>Right now, this minute:</b>"),("c","<b>Today:</b>"),("d","<b>This week / these days:</b> something different from my routine. Why?")])+
 T("1E","Why is “I’m having a cat” strange, but “I’m having breakfast” is fine? Explain in one or two sentences.")+ta("n1e","Because …")))
from dlg31 import DLG
b2=""
for i,(t,who,lines,qs,task) in enumerate(DLG):
    L="abc"[i]
    b2+=f'<div class="box"><b>{t}</b> · {who}<div class="read" style="margin-top:8px">'+"".join(f"<p><b>{w}:</b> {x}</p>" for w,x in lines)+'</div></div>'
    b2+=T(f"2{L.upper()}","Read it aloud with me in roles. Then explain: what does each sentence really tell you, and why this tense?")+"".join(f'<div class="row"><span class="w">{n})</span>{q}<br>{ta(f"n2{L}_{n}","It tells me … because …")}</div>' for n,q,o,ans in qs)
    b2+=T(f"2{L.upper()}+",task)+ta(f"n2{L}","Your answer")
S.append(("Reading","Three short dialogues","9 min",left("Read and think","Why this tense?","",[
 "Read each dialogue aloud in roles: you’re the first person, I’m the second.","Then decide what each sentence tells the listener: routine, or a period?","Then react, as in real life."]),b2))
from games31 import STEP3,STEP4,STEP5
for _st in (STEP3,STEP4,STEP5):
    S.append((_st[0],_st[1],_st[2],left("Think like a detective" if _st is STEP3 else "Before you speak","Ask yourself","",_st[3]),_st[4]))
S.append(("Wrap-up","One minute, no notes","5 min",left("Today you practised","Look how much you can say","",[
 "what is always true and what is just for now","state verbs that stay simple","reading between the lines like a detective","an interview with a star"]),
 T("6A","Talk for one minute: <b>my normal life and my holiday life</b>. No notes.")+
 T("6B","What can you do better than an hour ago?")+ticks("c6b",["I can explain I don’t wear jeans / I’m not wearing jeans","I know which verbs stay simple","I can guess the story behind a tense and ask the right question","I can talk about my normal week and this week"])+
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
