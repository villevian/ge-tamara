from lib import *
R={1:["Read the whole text first. Don’t look at the options.","Look at the words before and after the gap: they often go together.","Not sure? Cross out the ones that can’t be right."],2:["One word in each space. Never two.","The missing words are usually small: prepositions, auxiliaries, articles, parts of phrases.","Read the finished text. Does every sentence make sense?"],3:["Don’t change the word in bold.","Use two to five words. I’ve is two words: I have.","Check that nothing is missing: the meaning must stay the same."],4:["Read whole sentences, not lines: a sentence often continues on the next line.","There’s never more than one extra word in a line.","Usually three to five lines are correct."],5:["Decide what you need: a noun, adjective or adverb.","Think about the meaning. Is it about a thing (-ing) or a person (-ed)?","Check the spelling. Every letter counts."]}
L_=lambda n:left(f"Part {n}","How this part works","",R[n])
def test(num,h1,out,p1,p2,p3,p4,p5,file):
    S=[]
    t,ex,A1,O=p1;mc=""
    assert len(A1.split())==len(O)==15 and len(p2[2])==15 and len(p3)==10 and len(p4[1])==17 and len(p5[1])==10
    for i,(a,o) in enumerate(zip(A1.split(),O),1):
        k=f"p1_{i}";w=o[:];r=w.pop(0);w.insert("ABCD".index(a),r)   # first option in the data is the right one
        key(k,[a],"",show=f"{a} {r}")
        mc+=f'<input class="g hid" data-k="{k}" aria-hidden="true" tabindex="-1"><div class="mc"><b>{i}</b>'+"".join(f'<button type="button" class="opt" data-for="{k}" data-v="{l}" aria-pressed="false" aria-label="{i} {l} {x}"><b>{l}</b>{x}</button>' for l,x in zip("ABCD",w))+f'</div>{fb(k)}'
    n=re.findall(r'\((\d+)\) …',t);assert n==[str(i) for i in range(1,16)],n
    S.append(("Part 1","Lexical cloze: questions 1–15","12 min",L_(1),T("1–15","For questions 1–15, read the text below and decide which answer (A, B, C or D) best fits each space. There is an example at the beginning (0).")+ex0(ex)+'<div class="read">'+re.sub(r'\((\d+)\)',r'<b>(\1)</b>',t)+'</div>'+mc))
    e2,t2,C=p2
    for l,a in C.items(): key(f"p2_{l}",a,"")
    assert re.findall(r'\{(\d+)\}',t2)==[str(i) for i in range(16,31)]
    t2=re.sub(r'\{(\d+)\}',lambda m:f'<b>({m[1]})</b>'+inp("p2_"+m[1],96,"gap "+m[1]),t2).replace("(0)","<b>(0)</b>")
    S.append(("Part 2","Structural cloze: questions 16–30","12 min",L_(2),T("16–30","For questions 16–30, read the text below and think of the word which best fits each space. Use only <b>one</b> word in each space. There is an example at the beginning (0).")+ex0(f'<b>0</b> <i>{e2}</i>')+f'<div class="cloze">{t2}</div>'+fb(*[f"p2_{l}" for l in C])))
    r=""
    for n,(a,w,b,ans) in enumerate(p3,31):
        key(f"p3_{n}",ans,"");r+=f'<div class="row"><span class="w">{n}</span>{a}<div class="kw">{w}</div>{b.replace("___",inp(f"p3_{n}",270,f"question {n}"))}{fb(f"p3_{n}")}</div>'
        assert w.lower() in ans[0] and 2<=len(ans[0].split())<=5,ans
    S.append(("Part 3","Key word transformations: questions 31–40","15 min",L_(3),T("31–40","For questions 31–40, complete the second sentence so that it has a similar meaning to the first sentence, using the word given. <b>Do not change the word given.</b> You must use between <b>two</b> and <b>five</b> words, including the word given. Here is an example (0).")+ex0('I usually watch films at home.<div class="kw">tend</div>I <i>tend to watch</i> films at home.')+r))
    ti,L=p4;ln=""
    for i,(a,t) in enumerate(L):
        n=["0","00"][i] if i<2 else str(39+i)
        assert a=="✓" or re.search(r'\b'+a+r'\b',t),(n,a)
        if i<2: ln+=f'<div class="ln"><b>{n}</b><span><b style="color:#047857">{a}</b></span><span class="tx">{t}</span></div>';continue
        k="p4_"+n;key(k,["✓","v","ok","correct","+"] if a=="✓" else [a],"",show="✓ (the line is correct)" if a=="✓" else a)
        ln+=f'<div class="ln"><b>{n}</b><span class="ip">{inp(k,100,"line "+n)}<button type="button" class="tk" data-for="{k}" data-v="✓" aria-label="Line {n} is correct">✓</button></span><span class="tx">{t}</span></div>{fb(k)}'
    S.append(("Part 4","Error correction: questions 41–55","12 min",L_(4),T("41–55","For questions 41–55, read the text below and look carefully at each line. Some of the lines are correct, and some have a word which should not be there. If a line is correct, press the tick (✓). If a line has a word which should <b>not</b> be there, write the word. There are two examples at the beginning (0 and 00).")+f'<div class="lines"><h3 style="font-size:19px;margin-bottom:8px">{ti}</h3>{ln}</div>'))
    f0,F=p5;w=f'<span>{f0[0]}</span><span class="cap">{f0[1]}</span>'
    for n,(t,c,a) in enumerate(F,56): key(f"p5_{n}",a,"");w+=f'<span>{t.format(f"<b>({n})</b> "+inp(f"p5_{n}",150,f"gap {n}"))}</span><span class="cap">{c}</span>'
    S.append(("Part 5","Word formation: questions 56–65","9 min",L_(5),T("56–65","For questions 56–65, read the text below. Use the word given in capitals at the end of each line to form a word that fits in the space in the same line. There is an example at the beginning (0).")+f'<div class="wf">{w}</div>'+fb(*[f"p5_{n}" for n in range(56,66)])))
    build({"theme":"blue","crumb":"Test","num":num,"tag":"Test · First (FCE) format","h1":h1,"lead":"65 questions in five parts, just like in the First exam. Take about an hour. Don’t use your notes: it’s more useful to see what you really remember. You’ll get your result at the end.","outl":"This test checks if you can:","out":out,"send":"Finish the test and see my result","done":"Finished ✓ Your teacher can see your result.","sent":"Finished ✓","lesson":f"GE B2 Tamara {num}: Test (FCE)","test":True},S,None,file)
