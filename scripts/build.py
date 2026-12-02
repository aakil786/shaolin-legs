"""Build a self-contained, phone-friendly workout guide (one page per exercise).

Source: "Shaolin Monks Never Did Squats. 6 Leg Stances at 72" (Grandpa Iron),
https://www.youtube.com/watch?v=8iB3Q93bwro
Usage: python3 -I build.py <img_dir> <out_html>
"""
import base64
import html
import sys
from pathlib import Path

IMG_DIR = Path(sys.argv[1])
OUT = Path(sys.argv[2])

# Each page: key (image prefix), title, subtitle, dose, timer seconds (0 = none),
# captions for start/middle/end, steps, tip lines.
PAGES = [
    dict(key="test", title="Rooster Test", sub="Do this first, then again in 4 weeks",
         dose="Both legs · score = weaker leg", timer=0, stopwatch=True,
         caps=("Knee up by the counter", "Switch legs", "Score yourself"),
         steps=[
             "Stand next to a counter or wall, hands on hips.",
             "Lift one knee to hip height, thigh flat. Start the timer.",
             "Stop when your foot touches down or your hand grabs the counter.",
             "Repeat on the other leg. Your score is the weaker leg.",
         ],
         tips=[("Score", "Under 10 s: weak link · 10–30 s: average · over 30 s: strong")]),
    dict(key="bow", title="1. Bow Stance", sub="Gong Bu", dose="Hold 20 s × 4 each side", timer=20,
         caps=("Long step, hands on hips", "Sink 1 inch more", "Turn, stay low"),
         steps=[
             "Take a long step forward. Front knee bends over the ankle.",
             "Back leg straight, back heel pressed flat. Chest tall.",
             "Sink 1 inch lower and hold. Breathe through your nose.",
             "Turn to face the other way without standing up. Hold again.",
         ],
         tips=[("Mistake", "Back heel lifts → it's just a lunge. Crush a bug under that heel."),
               ("Easier", "Shorter step, hand on a chair."),
               ("Harder", "Front thigh almost flat; head doesn't rise when you turn.")]),
    dict(key="empty", title="2. Empty Stance", sub="Xu Bu", dose="Hold 15 s × 4 each leg", timer=15,
         caps=("Feet together", "Small step, ball of foot", "Sit back like a cat"),
         steps=[
             "Start with your feet together.",
             "Small step forward, touching down with only the ball of the front foot.",
             "Bend the back knee and sit onto it. About 90% of your weight is on the back leg.",
         ],
         tips=[("Mistake", "Weight slides forward. Check: you can lift the front foot a finger off the floor."),
               ("Easier", "Don't go as low; hand on the counter."),
               ("Harder", "Sit lower, front foot hovering the whole hold.")]),
    dict(key="drop", title="3. Drop Stance", sub="Pu Bu", dose="6 slow shifts each side", timer=0,
         caps=("Feet very wide", "Bend one knee, hips over it", "Shift across, stay low"),
         steps=[
             "Stand with feet very wide (chair in front if you like).",
             "Bend one knee and shift your hips over that foot. Other leg straight, whole foot flat.",
             "Sink as low as feels strong, not as low as you can. Pause.",
             "Shift slowly to the other side, staying low the whole way.",
         ],
         tips=[("Mistake", "Heel pops up and knee rolls in. Both heels down, knee over middle toes."),
               ("Easier", "Halfway down, both hands on the chair."),
               ("Harder", "Pause 5 s at the bottom of each side.")]),
    dict(key="kick", title="4. Slow Front Kick", sub="Ti Tui", dose="8 each leg · 3 s up, 3 s down", timer=3,
         caps=("Tall, hand on support", "Lift slowly, knee straight", "Hold at the top"),
         steps=[
             "Stand tall, one hand on a counter or chair. Both legs straight.",
             "Slowly lift one leg forward, knee straight, toes pulled back.",
             "Go as high as you can without bending the knee or leaning back. Hold 3 s.",
             "Lower over 3 s. Don't let it drop.",
         ],
         tips=[("Mistake", "Leaning back to get higher. Lower kick + tall chest wins."),
               ("Easier", "Slightly bent knee, lift to knee height."),
               ("Harder", "No hands, hold 5 s at the top.")]),
    dict(key="plum", title="5. Plum Blossom Steps", sub="Mei Hua Zhuang", dose="1 min on, 1 min rest × 3", timer=60,
         caps=("5 tape marks, zigzag", "First mark: bow stance", "Next mark, head stays low"),
         steps=[
             "Put 5 tape marks on the floor in a wide zigzag, one long step apart.",
             "Step onto the first mark and sink into a bow stance.",
             "Step to the next mark, and the next. Your head never rises.",
             "Walk the pattern forward, then back.",
         ],
         tips=[("Mistake", "Bobbing up between steps. Put a hand on your head: if it rises, you rose."),
               ("Easier", "A little higher, only 3 marks."),
               ("Harder", "Stop on one leg for 2 s between every mark.")]),
    dict(key="gold", title="6. Golden Rooster", sub="Jin Ji Du Li", dose="5 each leg · 10 s up, 5 s down", timer=10,
         caps=("Start in empty stance", "Rise, knee to hip height", "Lower slowly (5 s)"),
         steps=[
             "Start in the empty stance, weight on the back leg.",
             "Push that leg straight, rise up, and bring the front knee to hip height. Arms out (or a finger on the counter).",
             "Hold 10 s.",
             "Bend the standing leg and lower back into the empty stance over 5 full seconds.",
         ],
         tips=[("Mistake", "Standing hip sags out (tired flamingo). Push the hip in, look at one spot."),
               ("Easier", "Finger on the counter the whole time, 5 s hold."),
               ("Harder", "No counter, 8 s on the way down.")]),
]

PLAN = """
<h2>The 4-week plan</h2>
<div class="card"><h3>Every morning (~10 min)</h3>
<ul><li>Bow stance: 20 s × 4 each side</li><li>Empty stance: 15 s × 4 each leg</li>
<li>Golden rooster: 5 each leg (10 s up, 5 s down)</li></ul></div>
<div class="card"><h3>3 days a week, add</h3>
<ul><li>Drop stance: 6 slow shifts each side</li><li>Front kicks: 8 each leg (3 s up, 3 s down)</li>
<li>Plum blossom steps: 1 min × 3</li></ul></div>
<div class="card"><h3>Progression</h3>
<ul><li><b>Week 1:</b> easier version of everything, hand on the counter</li>
<li><b>Week 2:</b> normal version</li>
<li><b>Week 3:</b> the move that feels easiest → harder version</li>
<li><b>Week 4:</b> one more harder version (plum steps: stop on one leg at each mark)</li></ul></div>
<div class="card warn"><h3>Pain rule</h3>
<p>If a knee or hip <i>joint</i> hurts (not the muscle), drop back one week.</p>
<p>Replaced hip/knee, or fallen before? Always work next to a counter and check with your doctor first. Stop on sharp pain.</p></div>
<p class="src">From “Shaolin Monks Never Did Squats” by Grandpa Iron (YouTube).</p>
"""


def img(name: str) -> str:
    data = base64.b64encode((IMG_DIR / f"{name}.jpg").read_bytes()).decode()
    return f"data:image/jpeg;base64,{data}"


def page(p: dict) -> str:
    e = html.escape
    labels = ("Start", "Middle", "End")
    pics = "".join(
        f'<figure><img src="{img(f"{p["key"]}_{i + 1}")}" alt="{e(c)}">'
        f'<figcaption><b>{labels[i]}</b> · {e(c)}</figcaption></figure>'
        for i, c in enumerate(p["caps"])
    )
    steps = "".join(f"<li>{e(s)}</li>" for s in p["steps"])
    tips = "".join(f'<p class="tip"><b>{e(k)}:</b> {e(v)}</p>' for k, v in p["tips"])
    if p.get("stopwatch"):
        timer = '<button class="timer" data-mode="up">▶ Stopwatch</button>'
    elif p["timer"]:
        timer = f'<button class="timer" data-secs="{p["timer"]}">▶ {p["timer"]} s timer</button>'
    else:
        timer = ""
    return f"""<section class="page">
<header><h2>{e(p["title"])}</h2><span class="sub">{e(p["sub"])}</span></header>
<div class="dose">{e(p["dose"])}{timer}</div>
{'<div class="laps"></div>' if p.get("stopwatch") else ''}
<div class="pics">{pics}</div>
<ol class="steps">{steps}</ol>
{tips}
</section>"""


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--bg:#fff;--fg:#1b1d2a;--mut:#666;--acc:#f26b1d;--card:#f6f3ef}
@media (prefers-color-scheme:dark){:root{--bg:#121214;--fg:#eee;--mut:#aaa;--card:#1f1f23}}
html,body{height:100%;background:var(--bg);color:var(--fg);font:16px/1.4 system-ui,-apple-system,sans-serif}
#deck{display:flex;height:100dvh;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none}
#deck::-webkit-scrollbar{display:none}
.page{flex:0 0 100%;height:100dvh;overflow-y:auto;scroll-snap-align:start;padding:14px 14px 80px;max-width:100vw}
.page>*{max-width:560px;margin-left:auto;margin-right:auto}
header{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
h2{font-size:1.45rem;color:var(--acc)}
h3{font-size:1.05rem;margin-bottom:6px}
.sub{color:var(--mut);font-style:italic}
.dose{display:flex;justify-content:space-between;align-items:center;gap:8px;margin:8px auto 10px;font-weight:700}
.timer{border:0;border-radius:999px;background:var(--acc);color:#fff;font:700 15px system-ui;padding:9px 14px;min-width:120px;white-space:nowrap;flex-shrink:0}
.timer.run{background:#1b1d2a}
.timer.done{background:#2e9e4f}
.laps:not(:empty){background:var(--card);border-radius:10px;padding:8px 12px;margin:0 auto 10px;font-size:.95rem}
.pics{display:flex;flex-direction:column;gap:8px}
figure{background:#fff;border-radius:10px;overflow:hidden;border:1px solid #0001}
figure img{display:block;width:100%;height:auto}
figcaption{font-size:.85rem;padding:4px 8px;color:#333;background:#f6f3ef}
.steps{margin:12px auto 8px;padding-left:22px}
.steps li{margin:4px 0}
.tip{font-size:.92rem;margin:4px auto;color:var(--fg)}
.tip b{color:var(--acc)}
.card{background:var(--card);border-radius:12px;padding:12px 14px;margin:10px auto}
.card ul{padding-left:20px}
.card li{margin:3px 0}
.warn{border-left:4px solid #d33}
.card p{margin:4px 0}
.src{color:var(--mut);font-size:.8rem;margin-top:14px}
nav{position:fixed;bottom:0;left:0;right:0;display:flex;align-items:center;justify-content:space-between;
 padding:8px 12px calc(8px + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid #8883}
nav button{border:0;background:var(--card);color:var(--fg);font-size:22px;width:52px;height:42px;border-radius:10px}
#dots{display:flex;gap:6px}
#dots i{width:8px;height:8px;border-radius:50%;background:#8886}
#dots i.on{background:var(--acc)}
"""

JS = """
const deck=document.getElementById('deck'),pages=[...deck.children],dots=document.getElementById('dots');
pages.forEach((_,i)=>{const d=document.createElement('i');d.onclick=()=>go(i);dots.appendChild(d)});
const cur=()=>Math.round(deck.scrollLeft/deck.clientWidth);
function go(i){i=Math.max(0,Math.min(pages.length-1,i));deck.scrollTo({left:i*deck.clientWidth,behavior:'smooth'});}
function mark(){const c=cur();[...dots.children].forEach((d,i)=>d.classList.toggle('on',i===c));
 try{localStorage.setItem('wg-page',c)}catch(e){}}
deck.addEventListener('scroll',()=>requestAnimationFrame(mark));
document.getElementById('prev').onclick=()=>go(cur()-1);
document.getElementById('next').onclick=()=>go(cur()+1);
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(cur()+1);if(e.key==='ArrowLeft')go(cur()-1)});
window.addEventListener('load',()=>{let s=0;try{s=+localStorage.getItem('wg-page')||0}catch(e){}
 const h=parseInt(location.hash.slice(1),10);if(h>0)s=h-1;
 deck.scrollLeft=s*deck.clientWidth;mark();});
if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js');
function beep(){try{const a=new (window.AudioContext||window.webkitAudioContext)(),o=a.createOscillator();
 o.frequency.value=880;o.connect(a.destination);o.start();o.stop(a.currentTime+0.35);}catch(e){}
 if(navigator.vibrate)navigator.vibrate([200,100,200]);}
document.querySelectorAll('.timer').forEach(b=>{let t=null;const label=b.textContent;
 const up=b.dataset.mode==='up',laps=[],lapBox=b.closest('.page').querySelector('.laps');let start=0;
 b.onclick=()=>{if(t){clearInterval(t);t=null;
   if(up){const s=(Date.now()-start)/1000;laps.push(s);if(laps.length>2)laps.shift();
    b.className='timer done';b.textContent='✓ '+s.toFixed(1)+' s · tap to restart';showLaps();}
   else{b.className='timer';b.textContent=label;}
   return;}
  const total=+b.dataset.secs||0;start=Date.now();b.className='timer run';
  const tick=()=>{const el=(Date.now()-start)/1000;
   if(up){b.textContent='■ '+el.toFixed(1)+' s';return;}
   const left=Math.ceil(total-el);
   if(left<=0){clearInterval(t);t=null;b.className='timer done';b.textContent='✓ Done – tap again';beep();
    setTimeout(()=>{if(!t){b.className='timer';b.textContent=label}},4000);return;}
   b.textContent='■ '+left+' s';};
  tick();t=setInterval(tick,100);};
 function showLaps(){if(!lapBox)return;
  const r=v=>v.toFixed(1)+' s',txt=laps.map((v,i)=>'Leg '+(i+1)+': <b>'+r(v)+'</b>').join(' · ');
  const lvl=v=>v<10?'weak link':v<=30?'average':'strong';
  lapBox.innerHTML=txt+(laps.length===2?'<br>Score (weaker leg): <b>'+r(Math.min(...laps))+'</b> · '+lvl(Math.min(...laps)):'');}});
"""


def main() -> None:
    body = "".join(page(p) for p in PAGES) + f'<section class="page">{PLAN}</section>'
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#f26b1d">
<meta name="apple-mobile-web-app-capable" content="yes">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">
<title>Shaolin Leg Stances</title><style>{CSS}</style></head><body>
<main id="deck">{body}</main>
<nav><button id="prev" aria-label="Previous">‹</button><div id="dots"></div>
<button id="next" aria-label="Next">›</button></nav>
<script>{JS}</script></body></html>"""
    OUT.write_text(doc, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size // 1024} KB, {len(PAGES) + 1} pages)")


main()
