import hashlib
from urllib.parse import quote
def url(t,w=330):
    n=t.replace(" ","_");h=hashlib.md5(n.encode()).hexdigest();q=quote(n,safe="(),!-_.~").replace("'","%27")
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/{w}px-{q}"
C='''Concert crowd (Unsplash).jpg
Front row audience (Unsplash).jpg
Cheering concertgoers (Unsplash).jpg
Smoke and light beams (Unsplash).jpg
Movie theater seats (Unsplash).jpg
At the Cinema (Unsplash).jpg
STRAND BOOKSTORE, New York, United States (Unsplash).jpg
Library Books Bookshelves (Unsplash).jpg
Elderly man in a bookstore (Unsplash).jpg
The Last Bookstore, Los Angeles, United States (Unsplash w 3rn8XY1o4).jpg
Heaps of books (Unsplash).jpg
Vintage television (Unsplash).jpg
Grandpa sitting for Television (Unsplash).jpg
Retro TV on suburban road (Unsplash).jpg
Olympia Simplex.jpg
Typewriter Underwood 1945.jpg
Proyector cinematográfico.jpg
Bowl of Popcorn (Unsplash).jpg
Roller Coaster Prater Vienna.jpg
Three friends by train tracks (Unsplash).jpg
Vinyl collection at a record store (Unsplash).jpg
Playing a new vinyl (Unsplash).jpg
Orange vinyl and stylus (Unsplash).jpg
Girl listening to music with a smartphone.jpg
Tango Porteño.jpg
Luciana y José.jpg
Elegant man playing piano (Unsplash).jpg
Fingers on the piano keys (Unsplash).jpg
Chinese juggler.jpg
Juggler 2.jpg
Arambol, Goa, Art performer at sunset.jpg
Iceberg in the Arctic with its underside exposed.jpg
Puzzle (Unsplash).jpg
Making pottery (Unsplash).jpg
Pottery wheel (Unsplash).jpg
Mud games (Unsplash).jpg
Man rock climbing (Unsplash).jpg
Climbers RedRocks Nv.JPG
Pencil shavings on a notebook (Unsplash).jpg
Microphone (Unsplash).jpg
Blue condenser microphone (Unsplash).jpg
Vintage chess pieces (Unsplash).jpg
Chess pieces child (Unsplash).jpg
Westfalenpark-chessplayers--20070525 7211-DSC 7213.jpg
Rainbow yarn for knitting, display in front of a needlework shop in Graz, Austria, GW23-100.jpg
Smartphone in Hand (Unsplash).jpg
Kintsugi art.jpg
Hand Pinted Kintsugi Pottery Bowl.jpg
People walking around art museum (Unsplash).jpg
Square, Whitney Museum of American Art (Unsplash).jpg
Navelina oranges.jpg
Mandarin Oranges (Citrus Reticulata).jpg
Illuminated Ferris wheel, bouncing castle and carousel at night in a funfair in Vientiane, Laos.jpg
Caroussel, Malmö (P1090559).jpg
Cat-relaxed.jpg
Chorus member singing (Unsplash).jpg
Kandinsky - Jaune Rouge Bleu.jpg
Johannes Vermeer - Het melkmeisje - Google Art Project.jpg
The Houses of Parliament (Effect of Fog) MET DT1893.jpg
Hovhannes Aivazovsky - The Ninth Wave - Google Art Project.jpg
James Abbott McNeill Whistler - Nocturne- Blue and Silver - Chelsea - Google Art Project.jpg
Mona Lisa, by Leonardo da Vinci, from C2RMF retouched.jpg
Ilya Repin - Barge Haulers on the Volga - Google Art Project.jpg'''.split("\n")
if __name__=="__main__":
    open('tools/photo-check.html','w').write('<meta charset=utf-8><style>body{font:11px Arial;margin:6px;display:grid;grid-template-columns:repeat(9,1fr);gap:6px}img{width:100%;height:130px;object-fit:cover;background:#fcc}</style>'+"".join(f'<div><img src="{url(t)}"><b>{i}</b> {t[:44]}</div>' for i,t in enumerate(C)))
