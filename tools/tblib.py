from lib import css
G='/home/claude/ge-tamara/lessons/';U="https://villevian.github.io/ge-tamara/lessons/"
A=lambda x:f'<span class="a">{x}</span>'
def L(*x): return '<ul class="ls">'+"".join(f"<li>{i}</li>" for i in x)+'</ul>'
def script(t):
    o=""
    for l in t.strip().split("\n"):
        l=l.strip()
        if not l: continue
        k,x=l.split(":",1)
        o+={"T":f'<p><b>T:</b> {x}</p>',"S":f'<p class="s">Tamara: {x}</p>',"N":f'<p class="n">{x}</p>'}[k]
    return o
def ex(n,t,st,sc,out,why,more): return f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{n}</span><div class="ex-instr">{t}</div></div><div class="ow"><div><b>Outcome</b>{out}</div><div><b>Why we do it</b>{why}</div></div><div class="stu">{st}</div><div class="script"><h3>Your script</h3>{script(sc)}</div>'+(f'<div class="more"><b>Extra questions, if you have time or she’s quiet</b>{L(*more)}</div>' if more else '')+'</article>'
def tb(m,P):
    secs="";plan=""
    for i,(tm,t,s,hw,xs) in enumerate(P):
        link=f'<a class="btn btn-ghost" href="{U}{m["page"]}#{s}" target="_blank" rel="noopener">▶ Open step {s}</a>' if s else (f'<a class="btn btn-ghost" href="https://villevian.github.io/bp-admin/" target="_blank" rel="noopener">▶ Her answers in the admin</a>')
        secs+=f'<section id="t{i}"><div class="section-head"><span class="section-kind">{tm}</span><h2 class="section-sub"><b>{t}</b></h2>{link}</div>{"".join(xs)}</section>'
        plan+=f'<tr><td>{tm}</td><td><a href="#t{i}">{t}</a></td><td>{hw}</td></tr>'
    pg=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Teacher’s Book · Tamara · {m["num"]}</title><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>{css("yellow")}
main{{max-width:980px!important}}body.layout-horizontal .lesson-head,body.layout-horizontal .crumb{{max-width:980px}}main section{{margin-bottom:44px;scroll-margin-top:20px}}.section-head{{align-items:center;flex-wrap:wrap}}.section-head .btn{{margin-left:auto;min-height:44px;background:#fff}}.section-kind{{letter-spacing:.04em}}.exercise-card{{margin-bottom:20px}}
.ow{{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:4px 0 14px;font-size:14px;line-height:1.55}}.ow>div{{background:var(--yellow-soft);padding:11px 14px}}.ow b{{display:block;font-size:12.5px}}
.stu{{font-size:14.5px;line-height:1.65}}.stu p{{margin:6px 0}}.ls{{list-style:none;padding:0}}.ls li{{background:#fafaf7;padding:9px 12px;margin-bottom:6px}}.a{{background:#ecfdf5;color:#047857;font-weight:600;padding:1px 5px}}.stu img{{max-width:240px;width:48%;height:auto;margin:6px 6px 0 0}}
.script{{margin-top:18px;border-left:4px solid var(--yellow);background:#fffdf4;padding:14px 18px;font-size:15px;line-height:1.6}}.script h3{{font-size:14px;margin-bottom:8px}}.script p{{margin:7px 0}}.script .s{{color:#2e5a40;font-style:italic;padding-left:18px}}.script .n{{background:#fff;border:1px dashed #f0d47a;padding:8px 12px;font-size:14px;color:#555}}
.more{{margin-top:14px;font-size:14px;line-height:1.55}}.more .ls{{margin-top:6px}}.plan{{width:100%;border-collapse:collapse;font-size:14.5px;background:#fff;margin-bottom:26px}}.plan td,.plan th{{border:1px solid var(--line);padding:9px 12px;text-align:left}}.plan th{{background:var(--yellow-soft)}}.plan a{{color:var(--ink);font-weight:600}}.idea{{background:#fff;border:1px solid var(--line);border-left:4px solid var(--yellow);padding:16px 20px;margin-bottom:26px;font-size:15px;line-height:1.65}}.idea p{{margin:6px 0}}
@media(max-width:640px){{.ow{{grid-template-columns:1fr}}}}</style></head><body class="layout-horizontal"><nav class="crumb"><div class="crumb-left"><span>Teacher’s Book</span><span class="crumb-sep">›</span><span>Tamara</span><span class="crumb-sep">›</span><span class="crumb-current">{m["num"]}</span></div></nav>
<header class="lesson-head"><div><div class="lesson-tag"><span class="lesson-tag-num">{m["num"]}</span><span class="lesson-tag-section">{m["tag"]}</span></div><h1 class="lesson-title">{m["h1"]}</h1><p class="hwlead">{m["lead"]}</p></div><aside class="lesson-outcomes"><div class="lesson-outcomes-label">By the end she can:</div><ul>{"".join(f"<li>{x}</li>" for x in m["out"])}</ul></aside></header>
<main><div class="idea">{m["idea"]}</div>{f"""<table class="plan"><tr><th>Time</th><th>What you do</th><th>Homework it builds on</th></tr>{plan}</table>""" if P else ""}{secs}{m.get("extra","")}</main><p class="foot-credit">Valentyna Hordiienko · Middle Learning Architect</p></body></html>'''
    open(G+m["file"],'w',encoding='utf8').write(pg);print(m["file"],len(pg))
LEX='<p><b>How to work with words (lexical approach).</b> Teach the phrase, not the word: write “driven <i>by curiosity</i>”, never just “driven”. When she uses a simpler word, don’t stop her. Say her sentence back with the better phrase and let her say it again. Keep a list of six to eight phrases she really needed, and send it with the feedback.</p>'
