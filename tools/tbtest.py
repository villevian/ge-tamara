from tblib import *
import json,re
N=["Lexical cloze","Structural cloze","Key word transformations","Error correction","Word formation"]
D={"1A":("Test 1A: answers and how to discuss them","habits, the Vocabulary Builder and the phrases from her homework",["phrases: once a month, fell flat, did nothing for me, wrap my head around","small words: would, use to, hardly ever, as much as, on demand, do for emphasis","used to, would, tend to, as much as, and the phrases from her homework","extra words after used to, would, tend to and hardly ever","word families: dread, astonish, tear, addict"],"Hardly ever!","I hardly ever…"),
"1B":("Test 1B: answers and how to discuss them","the Vocabulary Builder without the film words, the hobby phrases, and habits from 1A again",["phrases: stick with it, a strong desire, common ground, tip of the iceberg","small words: driven by, reliant on, nothing in common, as a rule","took up, revolves around, touches on, all-time favourite","extra words after desire, revolve around, helped, said","word families: prestige, wealth, psychology, rely, flaw"],"Revolves around!","My life revolves around…"),
"1C":("Test 1C: answers and how to discuss them","describing pictures, guessing, and adjectives and adverbs",["words for pictures: subtle, foreground, beneath the surface, open to interpretation","small words: hardly, as if, look like, lost in thought","must be, could well be, looks as if, get the impression, hard and hardly","extra words around look, seem and comment adverbs","word families: real, atmosphere, ambiguous, drama, interpret"],"Could well be!","It could well be…")}
for n,(h,about,F,a,b) in D.items():
    K=json.load(open(f'keys-test-{n.lower()}-fce.json'));t=""
    for i in range(5):
        t+=f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{i+1}</span><div class="ex-instr">{N[i]}</div></div><div class="ow"><div><b>What it checks</b>{F[i]}</div><div><b>Points</b>{sum(k.startswith(f"p{i+1}_") for k in K)}</div></div><div class="stu">'+" ".join(f'<span style="display:inline-block;margin:0 14px 8px 0"><b>{k.split("_")[1]}</b> {A(v["s"])}</span>' for k,v in K.items() if k.startswith(f"p{i+1}_"))+'</div></article>'
    sc=f'''
T:You’ve done the whole test. Well done, it’s a long one! Which part felt the easiest?
S:Part 1.
T:And where did you guess?
S:In part 3…
T:Then let’s start there. Read me the first sentence. What does it mean in your own words?
S:It means that…
T:Now look at the word in bold. Which phrase do we know with it?
S:{a}
T:Great. Can you make your own sentence with it?
S:{b}
N:<b>How to go through mistakes:</b> don’t go through all 65. Choose five to eight that show one pattern. For each one: meaning → phrase → her own sentence.
N:<b>What the result tells you:</b> about 60% is roughly the pass level at First. Under 60% in one part: repeat this topic in the next homework. More than 85%: move on.
N:<b>Don’t say</b> “You got 41”. Say: “You already use the phrases very well. Let’s work on the small words.”'''
    tb({"num":"Test "+n,"tag":"Key and 10-minute review","h1":h,"file":f"tb-test-{n.lower()}.html","page":f"test-{n.lower()}-fce.html","lead":"65 points. The student sees her result and the correct answers after she presses “Finish the test”. Her score is saved in the admin.","out":[f"see what she remembers from {n}","notice her own pattern of mistakes"],"idea":f"<p><b>Format.</b> The same five parts as in the unit tests of Fast Track to FCE. The texts are new and check {about}.</p><p><b>Good to know.</b> In the exam today the use of English part is shorter and has no error correction, but it’s very useful for grammar.</p>","extra":t+f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">10′</span><div class="ex-instr">In the next lesson: talk about the test</div></div><div class="script"><h3>Your script</h3>{script(sc)}</div></article>'},[])
