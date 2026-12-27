import json,re,html
G='/home/claude/ge-tamara/lessons/'
CODE="0e362b460e994e35368da01ac36d4adb"
src=open('/home/claude/build/flip1a_blue.py',encoding='utf8').read()
ns={}
# helpers, css and js come from the 1A generator
exec(src[src.index("def key("):src.index("LEFT={}")].replace("def key","H={};HINT={}\ndef key",1),ns)
H,HINT=ns['H'],ns['HINT']
key,inp,fb,ex0,ctl,ta,model,aud=[ns[x] for x in "key inp fb ex0 ctl ta model aud".split()]
_css=src[src.index('css="".join('):src.index("js='''")]
_js=src[src.index("js='''"):src.index("js=js.replace")]
def css(theme):
    c=_css
    if theme=="yellow":
        a=c.index("# classwork is yellow");b=c.index('css+="""\n/* homework additions */');c=c[:a]+c[b:]
    d={'re':re};exec(c,d);c=d['css']
    if theme=="yellow":
        for a,b in {"#a8d3ef":"#f0d47a","#6bb5e8":"#d9a700","#155a8c":"#6b5200","#c5e2f5":"#f0d47a","#f4f9fd":"#fafaf7"}.items(): c=c.replace(a,b)
    return c+EXTRA
EXTRA="""
.ex-num{width:auto!important;min-width:34px;padding:0 9px;white-space:nowrap}
.pic{margin:14px 0}.pic img{display:block;width:100%;height:auto;max-height:560px;object-fit:contain;background:#fff;border:1px solid var(--line)}.pic figcaption{font-size:13px;color:var(--muted);margin-top:6px}
.pics{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}.read{font-size:15.5px;line-height:1.75;margin-top:10px}.read p{margin:0 0 12px}.read h3{font-size:19px;font-weight:700;margin-bottom:10px}
.ql{margin:12px 0 4px;padding-left:22px;font-size:15px;line-height:1.6}.ql li{margin-bottom:9px;padding-left:4px}
.two{display:grid;grid-template-columns:1fr 1.6fr;gap:16px;margin-top:12px;font-size:14.5px;line-height:1.6}.two>div>div{padding:9px 12px;background:#fff;border:1px solid var(--line);margin-bottom:8px}
.opts{display:inline-flex;flex-wrap:wrap;gap:6px;vertical-align:middle}.opt{min-height:40px;padding:6px 13px;border:1px solid #9aa5ad;background:#fff;font-family:inherit;font-size:14.5px;color:var(--ink);cursor:pointer;text-align:left}.opt[aria-pressed=true]{background:var(--yellow);border-color:var(--yellow-dark);font-weight:700}.opt:disabled{cursor:default;opacity:1;color:var(--ink)}
.mc{display:grid;grid-template-columns:34px repeat(4,1fr);gap:6px;align-items:center;margin-top:8px}.mc .opt b{margin-right:7px}input.hid{display:none}
.kw{margin:4px 0;font-weight:700}.lines{margin-top:12px;font-size:15px}.ln{display:grid;grid-template-columns:34px 150px 1fr;gap:10px;align-items:center;padding:5px 0;border-bottom:1px solid var(--line)}.ln .ip{display:flex;gap:5px}.ln input.g{width:100px;min-height:38px;padding:4px 8px}.tk{width:40px;min-height:38px;border:1px solid #9aa5ad;background:#fff;font-size:16px;cursor:pointer}
.wf{display:grid;grid-template-columns:1fr 130px;gap:4px 14px;align-items:center;margin-top:12px;font-size:15.5px;line-height:1.6}.wf .cap{font-weight:700;font-size:14px}.wf input.g,.cloze input.g{border:0;border-bottom:2px solid var(--yellow-dark);background:var(--yellow-soft);min-height:36px;padding:2px 8px;font-size:15px;font-weight:600;font-family:inherit}.cloze{font-size:15.5px;line-height:2.5;margin-top:10px}.cloze p{margin-bottom:10px;line-height:2.5}.cloze b{margin:0 3px}
.res{flex:1 1 100%;background:#fff;border:2px solid var(--yellow-dark);padding:18px 20px}.res h3{font-size:20px}.res table{border-collapse:collapse;margin-top:10px;font-size:14.5px}.res td{padding:6px 18px 6px 0}
.box{border:1px solid var(--line);background:#fff;padding:14px 18px;margin-top:12px;font-size:14.5px;line-height:1.7}.quote{border-left:4px solid var(--yellow);padding:8px 16px;margin:12px 0;font-size:16px;font-style:italic;background:#fff}.quote span{display:block;font-size:13px;font-style:normal;color:var(--muted)}
.opt:focus-visible,.tk:focus-visible{outline:3px solid var(--yellow-dark)}
@media(max-width:700px){.pics,.two{grid-template-columns:1fr}.mc{grid-template-columns:28px 1fr 1fr}.mc .opt:nth-of-type(3){grid-column:2}.ln{grid-template-columns:28px 1fr}.ln .tx{grid-column:1/-1}.wf{grid-template-columns:1fr}.wf .cap{margin-bottom:8px}}
"""
def js(lesson,test):
    d={};exec(_js,d);j=d['js']
    j=j.replace("GE B2 Tamara 1A: Before class",lesson)
    j=j.replace('KEY[k].m==="has"?','KEY[k].m==="all"?KEY[k].a.every(b=>x.includes(norm(b))):KEY[k].m==="has"?')
    a='document.querySelector(\'[data-show="\'+p+\'"]\').hidden=true;document.querySelector(\'[data-check="\'+p+\'"]\').hidden=true;$("r_"+p).textContent="Answers shown"}'
    assert a in j
    j=j.replace(a,'const sb=document.querySelector(\'[data-show="\'+p+\'"]\');if(sb){sb.hidden=true;document.querySelector(\'[data-check="\'+p+\'"]\').hidden=true;$("r_"+p).textContent="Answers shown"}opts()}')
    j=j.replace('A("[data-check]").forEach','''const opts=()=>A(".opt").forEach(b=>{const e=el(b.dataset.for);b.setAttribute("aria-pressed",e.value===b.dataset.v);b.disabled=e.disabled});
A(".opt,.tk").forEach(b=>b.onclick=()=>{const e=el(b.dataset.for);if(e.disabled)return;e.value=b.dataset.v;e.dispatchEvent(new Event("input",{bubbles:true}));opts()});
A("[data-check]").forEach''',1)
    j=j.replace('ready=true;marks();','opts();ready=true;marks();')
    if test:
        j=j.replace('async function send(){','''const groups=[...new Set(Object.keys(KEY).map(k=>k.split("_")[0]))];
function results(){const s=scores();let n=0,t=0;const rows=groups.map((p,i)=>{const [a,b]=s[p].split("/").map(Number);n+=a;t+=b;return "<tr><td>Part "+(i+1)+"</td><td><b>"+a+" / "+b+"</b></td></tr>"}).join("");$("res").hidden=false;$("res").innerHTML="<h3>Your result: "+n+" / "+t+" ("+Math.round(n/t*100)+"%)</h3><table>"+rows+"</table><p style='margin-top:10px'>Go back to each part to see the correct answers. We’ll look at the difficult ones together in class.</p>"}
async function send(){groups.forEach(p=>{if(!state.shown[p])show(p)});results();''')
        j=j.replace('for(const p in state.shown)show(p)}','for(const p in state.shown)show(p);if(Object.keys(state.shown).length)results()}')
    return j
def left(badge,title,intro,items): return f'<div class="warmup"><div class="warmup-head"><span class="warmup-badge">{badge}</span><span class="warmup-title">{title}</span></div>'+(f'<p class="warmup-intro">{intro}</p>' if intro else "")+'<div class="strategy">'+"".join(f'<div class="strat-card"><div class="strat-num">{i}</div><div class="strat-text">{x}</div></div>' for i,x in enumerate(items,1))+'</div></div>'
def gbox(label,title,intro,items): return f'<div class="grammar-box"><div class="grammar-label">{label}</div><div class="grammar-title">{title}</div><p class="grammar-intro">{intro}</p><ol class="grammar-examples">'+"".join(f'<li>{i}</li>' for i in items)+'</ol></div>'
def T(n,t): return f'<p class="ins"><b class="x">{n}</b>{t}</p>'
def rows(p,items,w=560,gw=150):
    o=""
    for it in items:
        l,t,a,h,sh=it[:5];m=it[5] if len(it)>5 else "eq";k=f"{p}_{l}";key(k,a,h,m,sh)
        o+=f'<div class="row"><span class="w">{l})</span>{t.replace("___",inp(k,gw,"gap "+l),1) if "___" in t else t+"<br>"+inp(k,w,"answer "+l)}{fb(k)}</div>'
    return o+ctl(p)
def pic(f,alt,cap): return f'<figure class="pic"><img src="img/{f}" alt="{alt}"><figcaption>{cap}</figcaption></figure>'
def opt(k,vals): return f'<input class="g hid" data-k="{k}" aria-hidden="true" tabindex="-1"><span class="opts">'+"".join(f'<button type="button" class="opt" data-for="{k}" data-v="{v}" aria-pressed="false">{t}</button>' for v,t in vals)+'</span>'
def ql(xs): return '<ol class="ql">'+"".join(f"<li>{x}</li>" for x in xs)+'</ol>'
def ticks(p,xs): return '<div class="ticks">'+"".join(f'<label><input type="checkbox" data-k="{p}_{i}"> {t}</label>' for i,t in enumerate(xs,1))+'</div>'
def build(m,S,V,out):
    def cards(b):
        p=re.split(r'<p class="ins"><b class="x">([^<]+)</b>(.*?)</p>',b,flags=re.S);o=p[0]
        for n,t,c in zip(p[1::3],p[2::3],p[3::3]): o+=f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{n}</span><div class="ex-instr">{t}</div></div>{c}</article>'
        return o
    nav="".join(f'<button type="button" data-s="{i}" title="{html.escape(s[1])}" aria-label="Step {i}: {html.escape(s[1])}">{i}</button>' for i,s in enumerate(S,1));secs=""
    for i,(kind,t,tm,lf,b) in enumerate(S,1):
        foot=f'<div id="warn" class="warn" hidden></div><div id="res" class="res" hidden></div><button class="btn btn-primary" type="button" id="submit">{m["send"]}</button><div class="done" id="done" hidden>{m["done"]}</div>' if i==len(S) else f'<button class="btn btn-primary" type="button" data-next="{i+1}">Next step: {S[i][1]} →</button>'
        secs+=f'<section id="s{i}" class="sec"><div class="section-head"><span class="section-kind">{kind}</span><h2 class="section-sub" tabindex="-1"><b>{t}</b>{" · about "+tm if tm else ""}</h2></div><div class="work-area"><div class="work-area-left">{lf}</div><div class="work-area-right">{cards(b)}<div class="foot">{foot}</div></div></div></section>'
    voc='' if not V else '<section class="vocab-toggle-wrap"><button class="vocab-toggle-btn" id="vb" type="button" aria-expanded="false" aria-controls="vp"><span class="vt-icon">📖</span><span class="vt-label">Key vocabulary for this lesson</span><span class="vt-count">'+" + ".join(h.lower() for h,_ in V)+'</span><span class="vt-arrow">▾</span></button><div class="vocab-toggle-panel" id="vp" hidden>'+"".join(f'<div class="vt-group"><div class="vt-group-head">{h}</div><div class="vt-list">'+"".join(f'<div class="vt-item"><span class="vt-word">{x[0]}</span>'+(f' <span class="vt-ipa">/{x[2]}/</span>' if len(x)>2 else '')+f' <span class="vt-gloss">{x[1]}</span></div>' for x in l)+'</div></div>' for h,l in V)+'</div></section>'
    j=js(m["lesson"],m.get("test"))
    if not V: j=re.sub(r'const vb=\$\("vb"\);vb\.onclick=.*?;\n','',j,count=1)
    if m.get("sent"): j=j.replace("Sent ✓ · Send again",m["sent"])
    j=j.replace("__CODE__",json.dumps(CODE)).replace("__KEY__",json.dumps(H,ensure_ascii=False)).replace("__HINT__",json.dumps(HINT,ensure_ascii=False))
    pg=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Tamara {m["num"]} · {m["crumb"]}</title><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>{css(m["theme"])}</style></head><body class="layout-horizontal">
<nav class="crumb" aria-label="You are here"><div class="crumb-left"><span>Unit 1 · Entertainment</span><span class="crumb-sep">›</span><span>{m["num"]}</span><span class="crumb-sep">›</span><span class="crumb-current">{m["crumb"]}</span></div><div class="crumb-left"><span class="st" id="st" role="status">Loading…</span><a class="btn btn-primary home" href="https://villevian.github.io/ge-tamara/">🏠 My dashboard</a></div></nav>
<header class="lesson-head"><div><div class="lesson-tag"><span class="lesson-tag-num">{m["num"]}</span><span class="lesson-tag-section">{m["tag"]}</span></div><h1 class="lesson-title">{m["h1"]}</h1><p class="hwlead">{m["lead"]}</p></div>
<aside class="lesson-outcomes"><div class="lesson-outcomes-label">{m["outl"]}</div><ul>{"".join(f'<li{" class=active" if i==0 else ""}>{x}</li>' for i,x in enumerate(m["out"]))}</ul></aside></header>
<div class="tcom" id="tcom" hidden><b>Teacher’s comment</b><div id="tcomt"></div></div>{voc}<nav class="steps" aria-label="Steps">{nav}</nav><main>{secs}</main><p class="foot-credit">Valentyna Hordiienko · Middle Learning Architect</p><script>{j}</script></body></html>'''
    open(G+out,"w",encoding="utf8").write(pg);json.dump(H,open("/home/claude/build/keys-"+out[:-5]+".json","w"),ensure_ascii=False)
    print(out,len(pg),len(H),"keys")
HW=dict(theme="blue",crumb="Before class",outl="After this homework, you can:",send="Send to my teacher",done="Sent ✓ Your teacher can see your answers.")
CL=dict(theme="yellow",crumb="In class",outl="In this lesson, you:",send="Finish the lesson",done="Done ✓ Everything is saved. Great work today!",sent="Saved ✓")
