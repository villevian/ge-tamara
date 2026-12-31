# Tamara 31.12: engaging meaning-based steps 3-5 (Vale: "дуже примітивні вправи")
from lib import T, ta, ex0
POST_CSS='<style>.feed{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin:10px 0}.post{background:#fff;border:1px solid #dfe3ea;border-radius:16px;padding:14px 16px;box-shadow:0 2px 6px rgba(0,0,0,.04)}.post .u{display:flex;align-items:center;gap:10px;font-weight:800;margin-bottom:8px}.post .av{width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:20px}.post .tx{font-size:16px;line-height:1.5}.post .meta{font-size:12px;color:#8a93a3;margin-top:6px}.card2{border-radius:16px;padding:14px 18px;margin:10px 0;border:1px solid}.card2.j{background:#eef6ff;border-color:#9cc3f5}.card2.s{background:#fff4e5;border-color:#f5c27a}</style>'
POSTS=[("jake.miller","☕","#ffe9d6","Day 9 without coffee. I’m drinking green tea every morning and honestly, I’m not enjoying it. 💔","2 h"),
("lauren_k","🚇","#e3f1ff","I don’t drive. Never have, never will. Subway life forever.","5 h"),
("mike.t","🏡","#e8f8ec","Working from my parents’ kitchen this month. Mom is making pancakes every single morning. 🥞","8 h"),
("emma.rose","🎬","#f3e8ff","Everyone says this series is a box-office hit. I’m on episode 3 and I’m completely baffled. 🤯","1 d"),
("ryan.c","🏃","#fff3c4","I don’t do sport. Ever. So why am I getting up at six and running 5k every day this January? Long story… 😅","1 d"),
("sophie_b","👀","#ffe3ea","My husband’s cooking dinner every night this week. Usually he can’t even boil an egg.","2 d")]
def feed():
    o=POST_CSS+'<div class="feed">'
    for i,(u,e,c,t,m) in enumerate(POSTS,1):
        o+=f'<div class="post"><div class="u"><span class="av" style="background:{c}">{e}</span>@{u}</div><div class="tx">{t}</div><div class="meta">{m} · ♡ · 💬</div>{ta(f"n3a_{i}","Normal life: … What’s different now: … My comment: …")}</div>'
    return o+'</div>'
STEP3=("Detective","Read between the lines","8 min",
 ["Which part is their normal life?","Which part is just for now?","What has probably happened? Guess!","Write the comment a real friend would write."],
 T("3A","🕵️ Social media detective. You’re scrolling your feed. The tense tells you a story the people didn’t write. For each post: what’s their normal life, what’s different now, and what has probably happened? Then write the comment you’d post: the natural question.")+feed()+
 T("3B","🎭 Two truths and a lie. Write three sentences about your life: at least one routine and one thing that’s just for now. One of them is a lie! I guess which one, and I must ask the right question: <i>Oh, why?</i> or <i>Really? Always?</i> Then we swap: I tell you mine.")+
 ''.join(ta(f"n3b_{i}",f"Sentence {i}") for i in (1,2,3)))
MIS=[("a","I’m having a cat right now."),("b","I’m not understanding the end of the film."),("c","Swedes are not showing so much emotions."),("d","Maybe people just saving pictures."),("e","We go on concerts at least twice a year."),("f","How to say “збагнути”?")]
STEP4=("Accuracy","What did I just tell you?","8 min",
 ["How does an English speaker hear this?","What strange picture does it make?","What did I really want to say?","Say it again so the picture is right."],
 T("4","😄 These are your sentences from Tuesday. An English speaker hears something different from what you meant. For each one, describe the strange picture or message the listener gets, then say what you really meant, so the picture is right.")+
 ''.join(f'<div class="row"><span class="w">{l})</span><b>“{t}”</b><br>{ta("n4_"+l,"The listener thinks … What I meant: …")}</div>' for l,t in MIS))
STEP5=("Speaking","Interview with a star","13 min",
 ["What is her normal life?","What’s different this month, and why?","React: Oh, why? · Really? Always?","Use words from our unit in your questions."],
 T("5A","🎤 You’re a journalist. I’m a Hollywood actress, Jessica Hart, and I’m in Sweden this month. Your job: find out what my normal life is like and what’s different this month, and why. Ask at least eight questions. Use words from our unit: <b>box-office hit, gripping, mediocre, twists and turns, tend to, as a rule</b>.")+
 '<div class="card2 j"><b>📝 Journalist’s brief</b><br>Normal life: where she lives, her mornings, food, free time, how she feels about interviews.<br>This month: where she is, what she’s doing, what’s new, what’s difficult, what she’s enjoying.<br>Headline at the end: one sentence about her normal life and one about this month.</div>'+ta("n5a","My questions and my headline")+
 T("5B","⭐ Now you’re the star. Invent your celebrity: who you are, your normal life, and one surprising thing about this month. I interview you, and I’ll try to catch the surprise with the right question.")+
 '<div class="card2 s"><b>⭐ My star card</b><br>Who am I? · My normal life (4 things) · This month (3 things) · My surprising secret</div>'+ta("n5b","My star card")+
 T("5C","☎️ Quick call, 31 December. Call me: what am I doing right now? Tell me what Swedes usually do on New Year’s Eve and what you’re doing this year.")+ta("n5c","Notes"))
