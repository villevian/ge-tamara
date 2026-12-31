RULE_CSS="""<style>
.rv{margin:6px 0 18px;font-size:15px;line-height:1.55;color:#1a1a1a}
.rv h3{font-size:18px;margin:0 0 10px}
.rv .two{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:0 0 16px}
.rv .card{border-radius:14px;padding:14px 16px;border:2px solid}
.rv .s{background:#eef5ff;border-color:#6ea8e8}.rv .c{background:#fff3e6;border-color:#f0a24b}
.rv .card .ic{font-size:30px;line-height:1}.rv .card h4{font-size:17px;margin:6px 0 2px}.rv .card .tag{display:inline-block;font-size:12px;font-weight:800;letter-spacing:.04em;padding:2px 8px;border-radius:20px;margin-bottom:6px}
.rv .s .tag{background:#cfe2fb;color:#174a86}.rv .c .tag{background:#ffdcb3;color:#8a4a00}
.rv .card p{margin:6px 0}.rv .ex{font-style:italic}
.rv .tl{position:relative;height:84px;margin:10px 0 6px}.rv .tl .ax{position:absolute;left:0;right:0;top:40px;height:3px;background:#c9c9c9}
.rv .tl .now{position:absolute;left:58%;top:22px;width:3px;height:40px;background:#333}.rv .tl .nowl{position:absolute;left:58%;top:62px;transform:translateX(-50%);font-size:12px;font-weight:800}
.rv .tl .sb{position:absolute;left:0;right:0;top:48px;height:10px;background:repeating-linear-gradient(90deg,#6ea8e8 0 18px,transparent 18px 26px);border-radius:6px}
.rv .tl .cb{position:absolute;left:48%;width:20%;top:26px;height:12px;background:#f0a24b;border-radius:6px}
.rv .tl .lab{position:absolute;font-size:12.5px;font-weight:700}
.rv .zoom{display:grid;gap:6px;margin:8px 0}.rv .zoom div{background:#f0a24b;color:#fff;font-weight:700;border-radius:8px;padding:6px 10px;font-size:14px;margin:0 auto}
.rv .bub{display:inline-block;background:#fff;border:2px solid #f0a24b;border-radius:16px;padding:4px 12px;font-weight:700;color:#8a4a00}
.rv .shelf{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin-top:8px}.rv .shelf span{background:#eef5ff;border:1px solid #9cc3ee;border-radius:10px;padding:6px 10px;text-align:center;font-weight:600}
.rv .house{display:grid;grid-template-columns:1fr 1fr;gap:14px;background:#f6f8f2;border:2px solid #9cc28a;border-radius:14px;padding:14px 16px;margin-top:6px}
.rv .blk{background:#fff;border:1px solid #e3e3e3;border-radius:14px;padding:14px 16px;margin-bottom:14px}
@media(max-width:700px){.rv .two,.rv .house{grid-template-columns:1fr}}
</style>"""
RULE=RULE_CSS+"""<div class="rv">
<div class="blk"><h3>🏗️ Why does English need two present tenses?</h3><div class="house"><div><b>🧱 Words are the bricks.</b><br>You can learn thousands of them, and there will always be more.</div><div><b>📐 Grammar is the plan of the house.</b><br>It tells you where everything goes, and it <b>gives meaning</b>: the same words in a different tense tell a different story.</div></div></div>
<div class="two">
<div class="card s"><div class="ic">🔁</div><span class="tag">PRESENT SIMPLE</span><h4>My routine. How it is in general.</h4><p>Today, tomorrow, next month: the same. <b>Так завжди.</b></p><p class="ex">I’m a teacher. I have a dog.<br>I work a lot. (= I’m a person who works a lot)</p><p>🐶 Tomorrow I’ll wake up, and I’ll still have a dog.</p></div>
<div class="card c"><div class="ic">⏳</div><span class="tag">PRESENT CONTINUOUS</span><h4>A period of my life. It will change.</h4><p>An action that is going on for some time, <b>specific for this period</b>. <b>Тимчасовість.</b></p><p class="ex">This week I’m working a lot.<br>I’m not wearing jeans at the moment.</p><p>📆 True now, but not forever.</p></div>
</div>
<div class="blk"><h3>📏 See it on a timeline</h3><div class="tl"><div class="lab" style="left:0;top:0;color:#174a86">🔁 simple: the whole line, always</div><div class="lab" style="left:46%;top:0;color:#8a4a00">⏳ continuous: just this piece</div><div class="ax"></div><div class="sb"></div><div class="cb"></div><div class="now"></div><div class="nowl">NOW</div></div></div>
<div class="two">
<div class="card s"><div class="ic">👖 ✖</div><h4>I don’t wear jeans.</h4><p>I don’t wear them <b>at all</b>. Maybe in my culture women don’t wear trousers, or jeans just aren’t my thing.</p><p>The listener thinks: <b>OK, that’s who she is.</b></p></div>
<div class="card c"><div class="ic">👖 ⏳</div><h4>I’m not wearing jeans.</h4><p><b>For now.</b> I’ve put on some weight and none of them fit. But I’ll lose it, and my ten pairs are waiting at home.</p><p>The listener asks: <span class="bub">Oh, why? What happened?</span></p></div>
</div>
<div class="blk"><h3>💬 The tense already says it</h3><p>With the continuous I <b>don’t need</b> to say “because …” or “for how long”. The tense itself tells the other person: <b>this is temporary</b>. That’s why they ask <span class="bub">Oh, why?</span> With the simple it’s clear: this is how things are.</p></div>
<div class="blk"><h3>🔍 A period can be wider</h3><p>Continuous starts with <b>right now</b>, but we can zoom out. Our life is made of periods, and we show them with the continuous:</p><div class="zoom"><div style="width:34%">this minute · I’m having a lesson</div><div style="width:56%">today · Today I’m working a lot: I have six lessons</div><div style="width:76%">this week · This week I’m working a lot</div><div style="width:96%">these days · Now I’m working a lot: it’s the end of the year</div></div><p>🔁 <b>I work a lot</b> = today, tomorrow, in a month. &nbsp; ⏳ <b>This week I’m working a lot</b> = just this piece of my life.</p></div>
<div class="blk"><h3>🗄️ The “state” shelf: always simple</h3><p>Having a dog, a phone or a habit isn’t something you quickly start and finish. It’s a <b>state</b>, so it stays simple, even right now:</p><div class="shelf"><span>have (own)</span><span>know</span><span>understand</span><span>want</span><span>need</span><span>like · love · hate</span><span>believe</span><span>think (= opinion)</span></div><p style="margin-top:10px">But <i>I’m <b>having</b> a lesson / breakfast / a party</i> is fine: here <b>have</b> is part of an expression, an action with a start and an end.</p></div>
</div>"""
