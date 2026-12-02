import os, subprocess
D = os.path.dirname(os.path.abspath(__file__))

def shell(title, file, tab, body, status, extra_css="", accent="var(--nascar)"):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="os.css">
<style>:root{{--acc:{accent}}}{extra_css}</style></head><body>
<div class="desk">
  <div class="icons">
    <div class="ico"><i style="background:var(--nascar)"></i>NASCAR</div>
    <div class="ico"><i style="background:var(--football)"></i>NFL</div>
    <div class="ico"><i style="background:var(--soccer)"></i>Soccer</div>
    <div class="ico"><i style="background:var(--basketball)"></i>NBA</div>
  </div>
  <div class="win">
    <div class="bar"><span class="t">{file}</span><span class="ctl">_</span><span class="ctl">□</span><span class="ctl">×</span></div>
    <div class="menu"><span><u>F</u>ile</span><span><u>E</u>dit</span><span><u>V</u>iew</span><span><u>S</u>tats</span><span><u>H</u>elp</span></div>
    <div class="well">{body}</div>
    <div class="status">{''.join(f'<div>{s}</div>' for s in status)}</div>
  </div>
</div>
<div class="task">
  <div class="start"><span class="logo4"><span style="background:var(--nascar)"></span><span style="background:var(--football)"></span><span style="background:var(--soccer)"></span><span style="background:var(--basketball)"></span></span>Start</div>
  <div class="tb">{tab}</div>
  <div class="clock">tuffcalls.com</div>
</div></body></html>"""

# ---------- 1. BELL ----------
bell_tracks = ["Daytona","Atlanta","COTA","Phoenix","Las Vegas","Darlington","Martinsville","Bristol","Kansas","Talladega","Texas","Watkins Glen","Charlotte","Nashville","Michigan","Pocono","San Diego","Sonoma","Chicago","Atlanta","Wilkesboro","Indy","Iowa","Richmond","Loudon","Daytona","Darlington","Gateway","Bristol","Kansas","Las Vegas","Charlotte","Phoenix","Talladega","Martinsville","Homestead"]
bell_fin = [35,21,3,2,4,19,7,27,20,17,38,21,2,2,31,26,39,5,2,2,19,2,2,7,4,17,1,19,4,6,23,2,4,35,10,4]
tiles = ""
for i,(t,f) in enumerate(zip(bell_tracks,bell_fin),1):
    cls = "p2" if f==2 else "w" if f==1 else ""
    lab = "WIN" if f==1 else f"P{f}"
    tiles += f'<div class="tile {cls}"><span class="n">{i:02d}</span><span class="f">{lab}</span><span class="trk">{t}</span></div>'
bell_css = """
.grid{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:24px}
.tile{height:84px;background:#1b1d24;border:2px solid;border-color:var(--lo) var(--hi) var(--hi) var(--lo);padding:8px 10px;display:flex;flex-direction:column;justify-content:space-between;position:relative;color:#5d6370}
.tile .n{font:600 14px Inter;position:absolute;top:6px;right:9px}
.tile .f{font:900 28px/1 Archivo}
.tile .trk{font-size:15px;font-weight:600;white-space:nowrap;overflow:hidden}
.tile.p2{background:#ff4f8b;border-color:#ffd0df #7a1c40 #7a1c40 #ffd0df;color:#16060c}
.tile.w{background:var(--nascar);border-color:#ffd9bf #7a3a10 #7a3a10 #ffd9bf;color:#160a02}
.legend{display:flex;gap:26px;margin-top:16px;font-size:19px;color:var(--ink2);align-items:center}
.legend b{display:inline-block;width:20px;height:20px;margin-right:8px;vertical-align:-3px}
.big{display:flex;gap:14px;margin-top:20px}
.big>div{flex:1;background:var(--win);border:2px solid;border-color:var(--hi) var(--lo) var(--lo) var(--hi);padding:14px 18px}
.big .v{font:900 52px/1 Archivo}
.big .k{font-size:17px;color:var(--muted);margin-top:6px;line-height:1.3}
"""
bell_body = f"""<span class="tag">NASCAR CUP · 2026</span>
<h1>Christopher Bell finished <em style="color:#ff4f8b">2nd</em> eight times.</h1>
<div class="grid">{tiles}</div>
<div class="legend"><span><b style="background:#ff4f8b"></b>Runner-up</span><span><b style="background:var(--nascar)"></b>Win</span><span style="color:var(--muted)">Every 2026 Cup race, in order</span></div>
<div class="big">
 <div><div class="v" style="color:#ff4f8b">7</div><div class="k">P2s before his first win. Ties Harry Gant's 1981 record.</div></div>
 <div><div class="v">33</div><div class="k">Race winless streak snapped at the Southern 500</div></div>
 <div><div class="v">2nd</div><div class="k">Final points position, 49 behind Larson</div></div>
</div>"""
open(f"{D}/bell.html","w").write(shell("Bell","season_of_seconds.exe","season_of_seconds.exe",bell_body,["36 races","8 runner-ups","1 win","16 top 5s"],bell_css))

# ---------- 2. HEIM ----------
rates = [("Tyler Reddick",6,36),("Corey Heim",2,13),("Denny Hamlin",4,36),("Ryan Blaney",4,36),("Kyle Larson",3,36),("Chase Briscoe",3,36)]
mx = 6/36
bars = ""
for n,w,s in rates:
    pct = w/s*100; hl = " hl" if n=="Corey Heim" else ""
    bars += f'<div class="br{hl}"><div class="nm">{n}<small>{w} wins / {s} starts</small></div><div class="track"><div class="fill" style="width:{w/s/mx*100:.1f}%"></div></div><div class="pc">{pct:.1f}%</div></div>'
heim_css = """
.cols{display:flex;gap:30px;margin-top:30px;flex:1}
.chart{flex:1}
.ch{font:600 17px Inter;letter-spacing:1.5px;color:var(--muted);margin-bottom:10px}
.br{display:grid;grid-template-columns:250px 1fr 110px;align-items:center;gap:14px;height:82px;border-top:1px solid var(--rule);padding:0 10px}
.nm{font:800 26px/1.1 Archivo}
.nm small{display:block;font:500 16px Inter;color:var(--muted);margin-top:4px}
.track{height:30px;background:#1b1d24;border:2px solid;border-color:var(--lo) var(--hi) var(--hi) var(--lo)}
.fill{height:100%;background:#454a57}
.pc{font:900 32px Archivo;text-align:right;color:var(--ink2)}
.br.hl{background:rgba(255,138,61,.14);outline:3px solid var(--nascar);outline-offset:-3px}
.br.hl .fill{background:var(--nascar)}
.br.hl .pc{color:var(--nascar)}
.club{margin-top:auto;display:flex;gap:16px}
.note{flex:1;background:#fff3a8;color:#1b1500;padding:18px 22px;box-shadow:4px 4px 0 #000;transform:rotate(-1deg)}
.note .h{font:22px Pixel;margin-bottom:8px}
.note ol{padding-left:26px;font:800 22px/1.4 Archivo}
.note .s{font-size:16px;margin-top:6px;font-weight:600}
.side2{flex:1;background:var(--win);border:2px solid;border-color:var(--hi) var(--lo) var(--lo) var(--hi);padding:18px 22px;display:flex;flex-direction:column;justify-content:center}
.side2 .v{font:900 54px/1 Archivo;color:var(--nascar)}
.side2 .k{font-size:19px;color:var(--ink2);margin-top:8px;line-height:1.35}
"""
heim_body = f"""<span class="tag">NASCAR CUP · 2026</span>
<h1>A part-timer had the <em>2nd-best win rate</em> in Cup.</h1>
<div class="chart" style="margin-top:24px;flex:none"><div class="ch">WIN RATE · 2026 CUP SERIES · MIN. 10 STARTS</div>{bars}</div>
<div class="club">
 <div class="note"><div class="h">club_of_four.txt</div><div class="s">Multiple Cup wins before a first full-time season:</div><ol><li>Darrell Waltrip</li><li>Tim Richmond</li><li>Davey Allison</li><li>Corey Heim</li></ol></div>
 <div class="side2"><div class="v">2027</div><div class="k">Heim goes full-time in the No. 35 for 23XI. Wins at Coronado and the Brickyard 400 in 2026.</div></div>
</div>"""
open(f"{D}/heim.html","w").write(shell("Heim","part_timer.exe","part_timer.exe",heim_body,["13 starts","2 wins","3 top 5s","Age 24"],heim_css))

# ---------- 3. REDDICK ----------
r_fin=[1,1,1,8,13,1,15,4,1,14,4,5,4,6,35,2,25,36,36,8,30,10,36,11,8,3,3,25,18,11,3,8,1,37,12,2]
W,H=900,250; n=len(r_fin)
xs=[30+i*(W-60)/(n-1) for i in range(n)]
ys=[18+(f-1)/(40-1)*(H-36) for f in r_fin]
pts=" ".join(f"{x:.1f},{y:.1f}" for x,y in zip(xs,ys))
dots="".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{9 if f==1 else 5}" fill="{"#ff8a3d" if f==1 else ("#eceef3" if i<9 else "#9aa1b0")}" stroke="#05060a" stroke-width="2"/>' for i,(x,y,f) in enumerate(zip(xs,ys,r_fin)))
split_x=(xs[8]+xs[9])/2
svg=f"""<svg style="width:100%;height:auto;display:block" viewBox="0 0 {W} {H+30}">
<rect x="0" y="0" width="{split_x:.1f}" height="{H}" fill="rgba(255,138,61,.12)"/>
<line x1="{split_x:.1f}" y1="0" x2="{split_x:.1f}" y2="{H}" stroke="#ff8a3d" stroke-width="2" stroke-dasharray="6 5"/>
{''.join(f'<line x1="0" x2="{W}" y1="{18+(p-1)/39*(H-36):.1f}" y2="{18+(p-1)/39*(H-36):.1f}" stroke="#2c303a"/><text x="{W-4}" y="{14+(p-1)/39*(H-36):.1f}" text-anchor="end" fill="#6b7180" font-size="15" font-family="Inter">P{p}</text>' for p in (1,10,20,30,40))}
<polyline points="{pts}" fill="none" stroke="#5d6370" stroke-width="2.5"/>
{dots}
<text x="{xs[0]:.1f}" y="{H+24}" fill="#9aa1b0" font-size="16" font-family="Inter">Race 1</text>
<text x="{split_x+8:.1f}" y="{H+24}" fill="#ff8a3d" font-size="16" font-family="Inter" font-weight="600">Race 10</text>
<text x="{xs[-1]:.1f}" y="{H+24}" fill="#9aa1b0" font-size="16" font-family="Inter" text-anchor="end">Race 36</text>
</svg>"""
rows=[("Wins","5","1"),("Win rate","56%","4%"),("Top 5 rate","67%","33%"),("Avg finish","5.0","14.6"),("Finishes 30th or worse","0","6")]
tbl="".join(f'<div class="tr"><div class="lab">{a}</div><div class="a">{b}</div><div class="arrow">→</div><div class="b">{c}</div></div>' for a,b,c in rows)
red_css = """
.h2{display:grid;grid-template-columns:1fr 150px 50px 150px;padding:0 12px 10px;font:600 17px Inter;letter-spacing:1.5px;color:var(--muted);margin-top:26px;border-bottom:2px solid var(--rule)}
.h2 span{text-align:center}
.tr{display:grid;grid-template-columns:1fr 150px 50px 150px;align-items:center;height:66px;padding:0 12px;border-bottom:1px solid var(--rule)}
.lab{font:800 25px Archivo}
.a{font:900 40px Archivo;color:var(--nascar);text-align:center}
.b{font:900 40px Archivo;color:var(--ink2);text-align:center}
.arrow{text-align:center;color:var(--muted);font-size:26px}
.chartbox{margin-top:26px;background:#101217;border:2px solid;border-color:var(--lo) var(--hi) var(--hi) var(--lo);padding:14px 12px 6px}
.chartbox .ch{font:600 16px Inter;letter-spacing:1.5px;color:var(--muted);margin:0 0 6px 4px}
.foot{margin-top:20px;font-size:21px;color:var(--ink2)}
.foot b{color:var(--ink)}
"""
red_body=f"""<span class="tag">NASCAR CUP · 2026</span>
<h1>Tyler Reddick had <em>two seasons</em> in one.</h1>
<div class="chartbox"><div class="ch">FINISH BY RACE · HIGHER = BETTER</div>{svg}</div>
<div class="h2"><span style="text-align:left">2026</span><span>RACES 1-9</span><span></span><span>RACES 10-36</span></div>
{tbl}
<div class="foot"><b>First driver ever to win the season's first 3 races.</b> Won 1 of the next 27. Finished 5th in points.</div>"""
open(f"{D}/reddick.html","w").write(shell("Reddick","reddick_2026.exe","reddick_2026.exe",red_body,["36 races","6 wins","595 laps led","Final: 5th"],red_css))

for k in ("bell","heim","reddick"):
    subprocess.run(["python3",f"{D}/render.py",f"{D}/{k}.html",f"{D}/{k}.png"],check=True)
print("done")
