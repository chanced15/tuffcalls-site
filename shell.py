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

