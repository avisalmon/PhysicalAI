"""Browser QA for course decks. Screenshots require subsequent visual review."""
import json
import threading
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "visual-qa-output"
OUT.mkdir(exist_ok=True)
server = ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}"
report = {"slides": [], "errors": [], "visual_review": "pending human or agent inspection"}
measure = """() => {
 const s=Reveal.getCurrentSlide(), flags=[];
 for(const e of s.querySelectorAll('h1,h2,h3,p,li,td,th,.card,.layer,.src,img,svg,iframe')) {
   if(e.closest('aside')||e.closest('section')!==s) continue;
   const r=e.getBoundingClientRect(), c=getComputedStyle(e);
   if(!r.width||!r.height||c.visibility==='hidden'||c.display==='none') continue;
   const text=(e.innerText||e.getAttribute('alt')||e.tagName).trim().slice(0,100);
   if(r.left < -3||r.top < -3||r.right > innerWidth+3||r.bottom > innerHeight+3)
     flags.push({type:'viewport clipping',text});
   if(c.overflowX==='hidden'&&e.scrollWidth>e.clientWidth+5)
     flags.push({type:'hidden horizontal overflow',text});
   if(c.overflowY==='hidden'&&e.scrollHeight>e.clientHeight+5)
     flags.push({type:'hidden vertical overflow',text});
   if(e.tagName==='IMG'&&(!e.complete||!e.naturalWidth))
     flags.push({type:'missing image',text});
   if(innerWidth>=1400&&e.matches('p,li,td,th,.card,.layer')&&parseFloat(c.fontSize)<20&&text)
     flags.push({type:'small text review',text});
 }
 return {title:s.querySelector('h1,h2,h3')?.innerText||'',flags};
}"""
try:
 with sync_playwright() as p:
  browser=p.chromium.launch()
  decks=sorted(ROOT.glob("course/lecture-*/index.html"))
  if not decks:
   raise RuntimeError("No decks found")
  for deck in decks:
   for width,height in [(1400,800),(1920,1080),(390,844)]:
    page=browser.new_page(viewport={"width":width,"height":height})
    errors=[]
    page.on("pageerror",lambda err: errors.append(str(err)))
    page.route("**/*youtube*/**",lambda route:route.abort())
    try:
     page.goto(url+"/"+deck.relative_to(ROOT).as_posix(),wait_until="domcontentloaded",timeout=45000)
     page.wait_for_function("window.Reveal && Reveal.isReady()",timeout=30000)
     page.evaluate("document.fonts.ready")
     if not page.evaluate("Array.from(document.styleSheets).some(s=>s.href&&s.href.includes('/dist/reveal.css')&&!!s.ownerNode.sheet)"):
      raise RuntimeError("Reveal stylesheet unavailable")
     page.evaluate("Reveal.configure({transition:'none',backgroundTransition:'none',autoAnimate:false,scrollActivationWidth:0,view:'slide'})")
     slides=page.evaluate("Array.from(document.querySelectorAll('.reveal .slides > section')).flatMap((s,h)=>{const children=Array.from(s.children).filter(c=>c.tagName==='SECTION');return children.length?children.map((_,v)=>({h,v})):[{h,v:0}]})")
     for theme in ["dark","light"]:
      page.evaluate("t=>{document.documentElement.dataset.theme=t;Reveal.sync();Reveal.layout()}",theme)
      folder=OUT/deck.parent.name/f"{width}x{height}"/theme
      folder.mkdir(parents=True,exist_ok=True)
      for idx in slides:
       page.evaluate("i=>{Reveal.slide(i.h,i.v,0);const a=Reveal.getCurrentSlide().querySelectorAll('.fragment');Reveal.slide(i.h,i.v,a.length?999:0);Reveal.layout()}",idx)
       page.wait_for_timeout(100)
       page.evaluate("Promise.race([Promise.allSettled([...Reveal.getCurrentSlide().querySelectorAll('img')].map(i=>i.decode())),new Promise(r=>setTimeout(r,2500))])")
       shot=folder/f"{int(idx['h']):03d}-{int(idx['v']):02d}.png"
       page.screenshot(path=str(shot),animations="disabled")
       report["slides"].append({"deck":deck.parent.name,"viewport":[width,height],"theme":theme,"index":idx,"image":str(shot.relative_to(OUT)),**page.evaluate(measure)})
     if errors:
      report["errors"].append({"deck":deck.parent.name,"viewport":[width,height],"errors":sorted(set(errors))})
    except Exception as err:
     report["errors"].append({"deck":deck.parent.name,"viewport":[width,height],"error":str(err)})
    finally:
     page.close()
  browser.close()
finally:
 server.shutdown()
 (OUT/"report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
 print("Screenshots:",len(report["slides"]),"runtime errors:",len(report["errors"]))
 for err in report["errors"]:
  print("QA ERROR:",err)
 for row in report["slides"]:
  if row["flags"]:
   print(row["deck"],row["viewport"],row["theme"],row["index"],row["title"],row["flags"])
if report["errors"] or not report["slides"] or any(f["type"]!="small text review" for s in report["slides"] for f in s["flags"]):
 raise SystemExit(1)
