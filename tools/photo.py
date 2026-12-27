"""Photo layout for the B2 pages (same look as ge-vale C1): photo header, picture steps, photo bands, vocabulary photo cards.
Run after the page generators: python3 tools/photo.py. Pages that already have it are rebuilt from their plain version."""
import hashlib,re,os
from urllib.parse import quote
L=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","lessons","")
P={}
for l in '''cheer|Cheering concertgoers (Unsplash).jpg|Ezra Jeffrey|CC0|Happy crowd at a concert
lights|Smoke and light beams (Unsplash).jpg|Daniel Robert|CC0|Lights over a concert stage
bookman|Elderly man in a bookstore (Unsplash).jpg|Aris Sfakianakis|CC0|A man reading among piles of books
books|Heaps of books (Unsplash).jpg|Cristina Gottardi|CC0|Bookshop full of books
tv|Vintage television (Unsplash).jpg|Sven Scheuermeier|CC0|Old television
typew|Typewriter Underwood 1945.jpg|Ivan2010|CC BY-SA 3.0|Old typewriter
proj|Proyector cinematográfico.jpg|Rjcastillo|CC BY-SA 3.0|Film projector
popcorn|Bowl of Popcorn (Unsplash).jpg|Alex Munsell|CC0|Bowl of popcorn
coaster|Roller Coaster Prater Vienna.jpg|Jebulon|CC0|Roller coaster in Vienna
friends|Three friends by train tracks (Unsplash).jpg|Priscilla Du Preez|CC0|Friends laughing together
vinyls|Vinyl collection at a record store (Unsplash).jpg|Mr Cup / Fabien Barral|CC0|Records in a music shop
vinyl|Playing a new vinyl (Unsplash).jpg|Lee Campbell|CC0|Record player
listen|Girl listening to music with a smartphone.jpg|Jerónimo Roure|CC BY-SA 4.0|Listening to music on the way
tango|Tango Porteño.jpg|Manticora87|CC BY-SA 4.0|Tango dancers in Buenos Aires
piano|Fingers on the piano keys (Unsplash).jpg|Gabriel Barletta|CC0|Hands on a piano
pianist|Elegant man playing piano (Unsplash).jpg|Dominik Scythe|CC0|Pianist at work
juggler|Chinese juggler.jpg|Herzi Pinki|CC BY-SA 3.0|Street juggler
iceberg|Iceberg in the Arctic with its underside exposed.jpg|AWeith|CC BY-SA 4.0|Iceberg above and below the water
puzzle|Puzzle (Unsplash).jpg|Hans-Peter Gauster|CC0|Pieces of a puzzle
potter|Making pottery (Unsplash).jpg|Jared Sluyter|CC0|Making a bowl on a potter’s wheel
climb|Man rock climbing (Unsplash).jpg|Mars Williams|CC0|Rock climber
pencil|Pencil shavings on a notebook (Unsplash).jpg|Angelina Litvin|CC0|Freshly sharpened pencil
mic|Blue condenser microphone (Unsplash).jpg|Kelly Sikkema|CC0|Studio microphone
chess|Vintage chess pieces (Unsplash).jpg|Lou Levit|CC0|Chess board
chesskid|Chess pieces child (Unsplash).jpg|Michał Parzuchowski|CC0|A child learning chess
yarn|Rainbow yarn for knitting, display in front of a needlework shop in Graz, Austria, GW23-100.jpg|Lusi Lindwurm|CC BY-SA 4.0|Bright yarn for knitting
phone|Smartphone in Hand (Unsplash).jpg|NeONBRAND|CC0|Smartphone in a hand
kintsugi|Hand Pinted Kintsugi Pottery Bowl.jpg|Ruthann Hurwitz|CC BY-SA 4.0|Broken bowl repaired with gold
museum|People walking around art museum (Unsplash).jpg|Josh Wilburne|CC0|Visitors in an art museum
oranges|Mandarin Oranges (Citrus Reticulata).jpg|Joe Ravi|CC BY-SA 3.0|Three oranges
ferris|Illuminated Ferris wheel, bouncing castle and carousel at night in a funfair in Vientiane, Laos.jpg|Basile Morin|CC BY-SA 4.0|Funfair at night
carousel|Caroussel, Malmö (P1090559).jpg|Matti Blume|CC BY-SA 4.0|Carousel in Malmö
cat|Cat-relaxed.jpg|Kreuzschnabel|CC BY-SA 3.0|Sleeping cat
chorus|Chorus member singing (Unsplash).jpg|David Beale|CC0|Singing in a choir
kand|Kandinsky - Jaune Rouge Bleu.jpg|Wassily Kandinsky|Public domain|Wassily Kandinsky, Yellow-Red-Blue
milk|Johannes Vermeer - Het melkmeisje - Google Art Project.jpg|Johannes Vermeer|Public domain|Johannes Vermeer, The Milkmaid
fog|The Houses of Parliament (Effect of Fog) MET DT1893.jpg|Claude Monet|Public domain|Claude Monet, The Houses of Parliament (Effect of Fog)
wave|Hovhannes Aivazovsky - The Ninth Wave - Google Art Project.jpg|Ivan Aivazovsky|Public domain|Ivan Aivazovsky, The Ninth Wave
noct|James Abbott McNeill Whistler - Nocturne- Blue and Silver - Chelsea - Google Art Project.jpg|James McNeill Whistler|Public domain|James McNeill Whistler, Nocturne: Blue and Silver
mona|Mona Lisa, by Leonardo da Vinci, from C2RMF retouched.jpg|Leonardo da Vinci|Public domain|Leonardo da Vinci, Mona Lisa
repin|Ilya Repin - Barge Haulers on the Volga - Google Art Project.jpg|Ilya Repin|Public domain|Ilya Repin, Barge Haulers on the Volga
seurat|A Sunday on La Grande Jatte, Georges Seurat, 1884.jpg|Georges Seurat|Public domain|Georges Seurat, A Sunday on La Grande Jatte'''.split("\n"):
    k,t,by,lic,alt=l.split("|");P[k]=dict(t=t,by=by,lic=lic,alt=alt)
LOCAL={"wanderer":("friedrich-wanderer.jpg","Caspar David Friedrich, Wanderer above the Sea of Fog"),"metsu1":("metsu-man-writing.jpg","Gabriel Metsu, Man Writing a Letter"),"metsu2":("metsu-woman-reading.jpg","Gabriel Metsu, Woman Reading a Letter"),"meninas":("velazquez-las-meninas.jpg","Diego Velázquez, Las Meninas")}
USED=[]
def alt(k): return LOCAL[k][1] if k in LOCAL else P[k]["alt"]
def url(k,w):
    if k in LOCAL: return "img/"+LOCAL[k][0]
    if k not in USED: USED.append(k)
    n=P[k]["t"].replace(" ","_");h=hashlib.md5(n.encode()).hexdigest();q=quote(n,safe="(),!-_.~").replace("'","%27")
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
def img(k,w,a=None,lazy=True): return f'<img src="{url(k,w)}" alt="{alt(k) if a is None else a}"'+(' loading="lazy"' if lazy else '')+' decoding="async">'
# page: hero, position, photos of each step ("-x" = only on the button, the step already has its own pictures)
V1A={"catchy":"vinyl","gripping":"bookman","twists and turns":"coaster","crack someone up":"friends","leave someone speechless":"lights","can’t get it out of my head":"listen","can’t wrap my head around it":"puzzle","a box-office hit":"popcorn","commercial":"ferris","uplifting":"cheer","get distracted":"phone"}
V1B={"sharpen your mind":"pencil","the tip of the iceberg":"iceberg","a flaw":"kintsugi","take up a hobby":"potter","stick with it":"yarn","tackle a problem":"puzzle","revolve around something":"carousel","challenging":"climb","rewarding":"chorus","all-time favourite":"vinyls","reliant on something":"phone","common ground":"friends"}
V1C={"subtle":"noct","conventional":"mona","dramatic":"wave","atmospheric":"fog","abstract":"kand","realistic":"repin","ambiguous":"wanderer","domestic":"milk","in the foreground":"meninas","in the background":"seurat"}
PG={
"before-class-1a":("vinyls","50% 60%",[["vinyl","books","tv"],["popcorn","proj"],["-tv"],["proj","popcorn"],["friends","coaster"],["typew"],["listen","bookman"]],V1A),
"class-1a-2026-12-29":("cheer","50% 65%",[["tv","vinyls","bookman"],["-tv"],["phone","lights"],["friends"],["proj","popcorn"],["mic"]],V1A),
"before-class-1b":("chess","50% 60%",[["chess","piano","tango"],["iceberg","puzzle"],["tango"],["puzzle","mic","phone","chorus"],["oranges","juggler"],["potter","climb","yarn"]],V1B),
"class-1b":("tango","50% 35%",[["pianist","yarn","climb"],["tango","chesskid"],["juggler","piano","puzzle"],["carousel","phone"],["friends"],["potter","climb","chorus"],["iceberg"]],V1B),
"before-class-1c":("wave","50% 62%",[["-wanderer"],["-fog"],["-metsu1"],["-metsu2"],["-meninas"]],V1C),
"class-1c":("seurat","50% 55%",[["kand","mona","museum"],["-wanderer"],["-metsu1"],["-metsu2"],["museum"],["-meninas"],["-kand"]],V1C),
"grammar-reference-unit-1":("typew","50% 70%",[["-tv"],["-metsu2"]],{}),
"test-1a-fce":("lights","50% 70%",[["books","bookman"],["tv"],["-friends"],["-pianist"],["-cat"]],{}),
"test-1b-fce":("puzzle","50% 50%",[["-tv"],["-oranges"],["-piano"],["puzzle","cat"],["chess"]],{}),
"test-1c-fce":("kand","50% 50%",[["-milk"],["wave","kand"],["-mona"],["museum"],["-pencil"]],{}),
"games-unit-1":("ferris","50% 60%",[],{})}
def run(f):
    hero,pos,st,voc=PG[f];USED.clear()
    src=L+"../tools/plain/"+f+".html";out=L+f+".html"
    t=open(out,encoding="utf8").read()
    if 'class="hero"' in t: t=open(src,encoding="utf8").read()
    else: os.makedirs(os.path.dirname(src),exist_ok=True);open(src,"w",encoding="utf8").write(t)
    v=hashlib.md5(open(L+"photo.css","rb").read()).hexdigest()[:8]
    t=t.replace("</head>",f'<link rel="stylesheet" href="photo.css?v={v}"></head>',1)
    h=re.search(r'<header class="lesson-head">(.*?)</header>',t,re.S);b=h[1]
    aside=re.search(r'<aside.*?</aside>',b,re.S);a=aside[0] if aside else ""
    tx=re.sub(r'<aside.*?</aside>','',b,flags=re.S).strip();tx=re.sub(r'^<div>(.*)</div>$',r'\1',tx,flags=re.S)
    t=t.replace(h[0],f'<header class="hero"><img src="{url(hero,1920)}" alt="{alt(hero)}" style="object-position:{pos}"><div class="hero-in"><div class="hero-t">{tx}</div>{a}</div></header>',1)
    for i,ph in enumerate(st,1):
        name=re.search(rf'<button type="button" data-s="{i}" title="([^"]*)" aria-label="[^"]*">{i}</button>',t)
        assert name,(f,i)
        short=re.sub(r': questions .*','',name[1])
        t=t.replace(name[0],name[0][:-len(f'{i}</button>')]+f'{img(ph[0].lstrip("-"),330,"")}<span><small>{i}</small>{short}</span></button>',1)
        big=[x for x in ph if not x.startswith("-")]
        if big:
            s=t.index(f'<section id="s{i}"');w=t.index('<div class="work-area">',s)
            t=t[:w]+f'<div class="band b{len(big)}">'+"".join(f'<figure>{img(x,1280 if len(big)<3 else 960)}<figcaption>{alt(x)}</figcaption></figure>' for x in big)+'</div>'+t[w:]
    assert len(re.findall(r'<nav class="steps".*?</nav>',t,re.S))==0 or t.count("<small>")>=len(st)
    cards=""
    for w,k in voc.items():
        m=re.search(r'<div class="vt-item"><span class="vt-word">'+re.escape(w)+r'</span>(.*?)</div>',t,re.S)
        if not m: continue
        cards+=f'<div class="pc"><div class="ph">{img(k,500)}</div><div class="tx"><b>{w}</b>{m[1]}</div></div>';t=t.replace(m[0],"",1)
    if cards:
        t=re.sub(r'<div class="vt-group"><div class="vt-group-head">[^<]*</div><div class="vt-list"></div></div>','',t)
        t=t.replace('id="vp" hidden>',f'id="vp" hidden><div class="pcs">{cards}</div>',1)
    cred='<details class="cred"><summary>Photo credits (Wikimedia Commons)</summary><ul>'+"".join(f'<li>{P[k]["alt"]}: <a href="https://commons.wikimedia.org/wiki/File:{quote(P[k]["t"].replace(" ","_"))}">{P[k]["by"]}</a>, {P[k]["lic"]}, cropped</li>' for k in USED)+'</ul></details>'
    t=t.replace('<p class="foot-credit">',cred+'<p class="foot-credit">',1)
    open(out,"w",encoding="utf8").write(t);print(f,len(USED),"photos",cards.count('class="pc"'),"cards")
for f in PG: run(f)
