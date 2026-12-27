from playwright.sync_api import sync_playwright
import subprocess,time,json
P=["before-class-1b","class-1b","before-class-1c","class-1c","grammar-reference-unit-1","test-1a-fce","games-unit-1"]
srv=subprocess.Popen(['python3','-m','http.server','8131','-d','/home/claude/ge-tamara/lessons'],stdout=-3,stderr=-3);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  for n in P:
    c=b.new_context(viewport={'width':1280,'height':900});g=c.new_page();er=[];saves=[]
    def h(r):
      if 'save_hw' in r.request.url: saves.append(1)
      r.fulfill(status=200,body='[]' if 'get_my' in r.request.url else 'null',headers={'access-control-allow-origin':'*','access-control-allow-headers':'*','content-type':'application/json'})
    g.route('**/rest/v1/**',h);g.route('**/fonts.g*/**',lambda r:r.abort())
    g.on('pageerror',lambda e:er.append(str(e)));g.goto(f'http://localhost:8131/{n}.html');g.wait_for_timeout(500)
    ns=g.locator('nav.steps button').count()
    print('==',n,'steps',ns,'broken img',g.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length"))
    for i in range(1,ns+1):
      g.click(f'nav.steps button[data-s="{i}"]');g.wait_for_timeout(60);g.screenshot(path=f'/tmp/s-{n}-{i}.png',full_page=True)
    if ns:
      K=json.load(open(f'keys-{n}.json'));grp=[]
      for k,v in K.items():
        val=v['a'][0] if v['m']!='all' else ' '.join(v['a']);
        g.evaluate("([k,v])=>{const e=document.querySelector('.g[data-k=\"'+k+'\"]');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",[k,val])
        q=k.split('_')[0]
        if q not in grp: grp.append(q)
      if n!='test-1a-fce':
        for q in grp: g.evaluate("q=>document.querySelector('[data-check=\"'+q+'\"]').click()",q);print(q,g.evaluate("q=>document.getElementById('r_'+q).textContent",q),end=' | ')
        # shown answers must be accepted too
        bad=g.evaluate("Object.keys(KEY).filter(k=>KEY[k].s.indexOf(' / ')<0&&!ok(k,KEY[k].s))");print('\nshown-not-accepted',bad)
      g.wait_for_timeout(1500)
      g.reload();g.wait_for_timeout(500);print('restored right',g.evaluate("document.querySelectorAll('.g.right').length"))
      g.click(f'nav.steps button[data-s="{ns}"]');g.click('#submit');print(g.inner_text('#warn') if g.is_visible('#warn') else 'nowarn')
      if g.is_visible('#warn'): g.click('#submit')
      g.wait_for_timeout(300);print(g.inner_text('#submit'),'saves',len(saves));
      if n=='test-1a-fce': print(g.inner_text('#res').replace('\n',' '));g.screenshot(path='/tmp/s-test-res.png',full_page=True);g.reload();g.wait_for_timeout(400);print('res after reload',g.inner_text('#s5 #res')[:0] or g.evaluate("document.getElementById('res').textContent.slice(0,40)"))
    g.set_viewport_size({'width':390,'height':844});o=[]
    for i in range(1,max(ns,1)+1):
      if ns: g.click(f'nav.steps button[data-s="{i}"]')
      o.append(g.evaluate("document.documentElement.scrollWidth-innerWidth"))
      if i in(1,3,4): g.screenshot(path=f'/tmp/m-{n}-{i}.png',full_page=True)
    print('overflow',o,'errors',er);c.close()
finally: srv.kill()
