from tblib import *
import json
K=json.load(open('keys-test-1a-fce.json'))
N=["Lexical cloze","Structural cloze","Key word transformations","Error correction","Word formation"]
F=["phrases: once a month, fell flat, did nothing for me, wrap my head around","small words: would, use to, hardly ever, as much as, on demand, do for emphasis","used to, would, tend to, as much as, and the phrases from her homework","extra words after used to, would, tend to and hardly ever","word families from the Vocabulary Builder: dread, astonish, tear, addict"]
t=""
for i in range(5):
    t+=f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{i+1}</span><div class="ex-instr">{N[i]}</div></div><div class="ow"><div><b>What it checks</b>{F[i]}</div><div><b>Points</b>{sum(k.startswith(f"p{i+1}_") for k in K)}</div></div><div class="stu">'+" ".join(f'<span style="display:inline-block;margin:0 14px 8px 0"><b>{k.split("_")[1]}</b> {A(v["s"])}</span>' for k,v in K.items() if k.startswith(f"p{i+1}_"))+'</div></article>'
sc='''
T:You’ve done the whole test. Well done, it’s a long one! Which part felt the easiest?
S:Part 1.
T:And where did you guess?
S:In part 3…
T:Then let’s start there. Read me the first sentence. What does it mean in your own words?
S:It means that…
T:Now look at the word in bold. Which phrase do we know with it?
S:Hardly ever!
T:Great. Can you make your own sentence with it?
S:I hardly ever…
N:<b>How to go through mistakes:</b> don’t go through all 65. Choose five to eight that show one pattern. For each one: meaning → phrase → her own sentence.
N:<b>What the result tells you:</b> about 60% is roughly the pass level at First. Under 60% in one part: repeat this topic in the next homework. More than 85%: move on.
N:<b>Don’t say</b> “You got 41”. Say: “You already use the phrases very well. Let’s work on the small words.”'''
tb({"num":"Test 1A","tag":"Key and 10-minute review","h1":"Test 1A: answers and how to discuss them","file":"tb-test-1a.html","page":"test-1a-fce.html","lead":"65 points. The student sees her result and the correct answers after she presses “Finish the test”. Her score is saved in the admin.","out":["see what she remembers from 1A","notice her own pattern of mistakes"],"idea":"<p><b>Format.</b> The same five parts as in the unit tests of Fast Track to FCE. The texts are new and use only the grammar and words of 1A: habits, the Vocabulary Builder and the phrases from her homework.</p><p><b>Good to know.</b> This is the classic First format that you chose. In the exam today the use of English part is shorter and has no error correction, but it’s very useful for grammar.</p>","extra":t+f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">10′</span><div class="ex-instr">In the next lesson: talk about the test</div></div><div class="script"><h3>Your script</h3>{script(sc)}</div></article>'},[])
