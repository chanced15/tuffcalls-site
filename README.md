# Tuff Calls graphics kit

Branch `graphics-kit` of chanced15/tuffcalls-site. This branch is NOT the website (the site is `main`).
Used by Claude's daily "Tuff Calls morning drafts" run to make stat graphics in the Tuff Calls OS look.

## Making a graphic
1. `from shell import shell, D` — `shell(title, file, tab, body, status, extra_css, accent)` returns a full HTML page:
   a retro OS window (title bar named like `something.exe`, menu bar, body "well", status bar cells) on a dark desktop
   with the four sport icons and a taskbar that says tuffcalls.com.
2. Write the HTML to a file in this folder (it links `os.css`, which loads the fonts from `fonts/`).
3. Render: `python3 render.py /abs/path/page.html /abs/path/out.jpg` → 1080x1350 (4:5, X/Instagram portrait).
   Needs Playwright for Python + Chrome at /usr/bin/google-chrome (`pip install playwright --break-system-packages` if missing;
   if Chrome is missing use `python3 -m playwright install chromium` and drop executable_path).
4. Look at the result with the Read tool before shipping. Check nothing overflows or overlaps.

## Style rules
- Accent per sport: NASCAR `var(--nascar)` #ff8a3d, NFL `var(--football)` #4d8dff, soccer `var(--soccer)` #2ee68a, NBA `var(--basketball)` #ff4f8b.
- Fonts: Archivo 800/900 for headlines and big numbers, Inter 500/600 for labels. Pixel font ONLY in title bars (its C's and 5's look bad).
- One idea per graphic. A big headline with the key word in the accent color, then the numbers. Big numbers beat tables.
- Always a small source line (e.g. "Source: Over the Cap", "Source: Racing Reference") and real, checked numbers only.
- See `examples/` (HTML + rendered JPG) and `nfl.py` / `build.py` for working code. Match that look.

## Voice rules for captions and replies (Chance's voice)
- Casual, like a fan who knows his stuff. Not "AI tone", no hype words, no hashtags spam, no emojis beyond maybe one.
- One tight block of text. NEVER stacked one-line sentences with blank lines between them.
- Stat-graphic posts: short caption, let the graphic do the talking.
- Links go in a reply, not the main post.
