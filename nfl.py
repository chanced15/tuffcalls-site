import subprocess
from shell import shell, D

BLUE = "var(--football)"

# ---------- 1. THE MISSING MIDDLE ----------
top = [("Patrick Mahomes","KC",64),("Dak Prescott","DAL",60),("Joe Burrow","CIN",55),("Josh Allen","BUF",55),
       ("Jordan Love","GB",55),("Baker Mayfield","TB",55),("Trevor Lawrence","JAX",55),("Matthew Stafford","LAR",55),
       ("Jared Goff","DET",53),("Brock Purdy","SF",53),("Justin Herbert","LAC",52.5),("Lamar Jackson","BAL",52),
       ("Jalen Hurts","PHI",51),("Deshaun Watson","CLE",46)]
mid = [("Sam Darnold","SEA",33.5),("Malik Willis","MIA",22.5),("Jacoby Brissett","BAL",15.5)]
def money(v): return f"${v:g}M"
toprows = "".join(f'<div class="r"><span class="nm">{n}</span><span class="tm">{t}</span><span class="v">{money(v)}</span></div>' for n,t,v in top)
midrows = "".join(f'<div class="r"><span class="nm">{n}</span><span class="tm">{t}</span><span class="v">{money(v)}</span></div>' for n,t,v in mid)
gap_css = """
.cols{display:grid;grid-template-columns:1.15fr 1fr;gap:22px;margin-top:26px;flex:1;min-height:0}
.box{background:#1b1d24;border:2px solid;border-color:var(--lo) var(--hi) var(--hi) var(--lo);display:flex;flex-direction:column}
.bh{display:flex;justify-content:space-between;align-items:baseline;padding:12px 16px;border-bottom:2px solid var(--rule)}
.bh .k{font:600 16px Inter;letter-spacing:1.5px;color:var(--muted)}
.bh .c{font:900 34px Archivo;color:var(--football)}
.r{display:grid;grid-template-columns:1fr 50px 86px;align-items:center;padding:0 16px;height:46px;border-bottom:1px solid var(--rule)}
.r .nm{font:800 20px Archivo}
.r .tm{font:600 15px Inter;color:var(--muted)}
.r .v{font:900 22px Archivo;text-align:right;color:var(--ink2)}
.r.hl{background:rgba(77,141,255,.16)}
.right{display:flex;flex-direction:column;gap:22px}
.empty{flex:1;background:repeating-linear-gradient(-45deg,#14161c 0 14px,#1b1e26 14px 28px);border:3px dashed #ff4f8b;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.empty .z{font:900 120px/1 Archivo;color:#ff4f8b}
.empty .zl{font:800 26px Archivo;margin-top:6px}
.empty .zs{font:600 16px Inter;letter-spacing:1.5px;color:var(--muted);margin-bottom:10px}
.src{margin-top:16px;font-size:16px;color:var(--muted)}
"""
gap_body = f"""<span class="tag" style="background:var(--football)">NFL · QB CONTRACTS</span>
<h1>The NFL's quarterback <em>middle class</em> is gone.</h1>
<div class="cols">
 <div class="box"><div class="bh"><span class="k">OVER $45M / YEAR</span><span class="c">14</span></div>{toprows.replace('<div class="r"><span class="nm">Baker Mayfield','<div class="r hl"><span class="nm">Baker Mayfield')}</div>
 <div class="right">
  <div class="empty"><div class="zs">$35M – $45M / YEAR</div><div class="z">0</div><div class="zl">quarterbacks</div></div>
  <div class="box"><div class="bh"><span class="k">$15M – $35M / YEAR</span><span class="c">3</span></div>{midrows}</div>
 </div>
</div>
<div class="src">Average annual value of current contracts. Source: Over the Cap.</div>"""
open(f"{D}/qb_gap.html","w").write(shell("QB","qb_contracts.exe","qb_contracts.exe",gap_body,["17 QBs over $15M","14 over $45M","0 from $35M-45M","NFL 2026"],gap_css,BLUE))

# ---------- 2. BAKER VS DARNOLD ----------
vs_css = """
.same{margin-top:30px;background:#1b1d24;border:2px solid;border-color:var(--lo) var(--hi) var(--hi) var(--lo);padding:16px 18px}
.same .k{font:600 16px Inter;letter-spacing:1.5px;color:var(--muted);margin-bottom:12px}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{font:800 21px Archivo;padding:8px 14px;background:var(--win);border:2px solid;border-color:var(--hi) var(--lo) var(--lo) var(--hi)}
.chip.hl{background:var(--football);color:#06101f;border-color:#bcd4ff #1d3f80 #1d3f80 #bcd4ff}
.duel{display:grid;grid-template-columns:1fr 70px 1fr;gap:0;margin-top:32px;align-items:stretch}
.card{background:var(--win);border:3px solid;border-color:var(--hi) var(--lo) var(--lo) var(--hi);padding:26px 24px}
.card .who{font:900 34px Archivo}
.card .tm{font:600 17px Inter;color:var(--muted);margin-top:2px}
.card .v{font:900 76px/1 Archivo;margin-top:16px}
.card .per{font:600 17px Inter;color:var(--muted)}
.card ul{list-style:none;margin-top:20px;font-size:19px;color:var(--ink2);line-height:1.7}
.card li::before{content:"▸ ";color:var(--football)}
.vs{display:grid;place-items:center;font:900 30px Archivo;color:var(--muted)}
.diff{margin-top:32px;display:grid;grid-template-columns:1fr 1fr;gap:16px}
.diff>div{background:#101217;border:2px solid #4d8dff;padding:22px 22px}
.diff .v{font:900 54px/1 Archivo;color:var(--football)}
.diff .k{font-size:18px;color:var(--ink2);margin-top:8px;line-height:1.35}
.src{margin-top:auto;font-size:16px;color:var(--muted)}
"""
chips = "".join(f'<span class="chip{" hl" if n=="Baker Mayfield" else ""}">{n}</span>' for n in ["Josh Allen","Joe Burrow","Jordan Love","Trevor Lawrence","Matthew Stafford","Baker Mayfield"])
vs_body = f"""<span class="tag" style="background:var(--football)">NFL · QB CONTRACTS</span>
<h1>Same money as Josh Allen. <em>Is he worth it?</em></h1>
<div class="same"><div class="k">EVERY QB MAKING $55M A YEAR</div><div class="chips">{chips}</div></div>
<div class="duel">
 <div class="card"><div class="who">Baker Mayfield</div><div class="tm">Buccaneers</div><div class="v" style="color:var(--football)">$55M</div><div class="per">per year</div>
  <ul><li>Two NFC South titles</li><li>Was making $33M before this deal</li></ul></div>
 <div class="vs">VS</div>
 <div class="card"><div class="who">Sam Darnold</div><div class="tm">Seahawks</div><div class="v">$33.5M</div><div class="per">per year</div>
  <ul><li>Super Bowl champ last season</li><li>Signed in 2025 after a rough finish</li></ul></div>
</div>
<div class="diff">
 <div><div class="v">$21.5M</div><div class="k">more per year for Baker. That's another quality starter or two.</div></div>
 <div><div class="v">$64.5M</div><div class="k">difference over the length of their three-year deals</div></div>
</div>
<div class="src">Average annual value. Source: Over the Cap.</div>"""
open(f"{D}/qb_vs.html","w").write(shell("QB","same_paycheck.exe","same_paycheck.exe",vs_body,["Baker: $55M","Darnold: $33.5M","Gap: $21.5M/yr","NFL 2026"],vs_css,BLUE))

for k in ("qb_gap","qb_vs"):
    subprocess.run(["python3",f"{D}/render.py",f"{D}/{k}.html",f"{D}/{k}.png"],check=True)
print("done")
