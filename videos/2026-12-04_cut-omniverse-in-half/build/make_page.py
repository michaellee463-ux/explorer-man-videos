"""Build the delivery page (review copy + download links + copy buttons) for the artifact.
Usage: python3 make_page.py OUT_DIR [COMMIT]   (expects OUT_DIR/review.mp4 and OUT_DIR/thumbnail.jpg; reads copy.json and stats.json;
pass the commit hash so the download links stay pinned to this exact file)"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
C = json.load(open(os.path.join(HERE, 'copy.json'))); S = json.load(open(os.path.join(HERE, 'stats.json')))
REF = sys.argv[2] if len(sys.argv) > 2 else 'main'
RAW = f'https://raw.githubusercontent.com/michaellee463-ux/explorer-man-videos/{REF}/videos/2026-12-04_cut-omniverse-in-half/'
BLOB = f'https://github.com/michaellee463-ux/explorer-man-videos/blob/{REF}/videos/2026-12-04_cut-omniverse-in-half/'
e = html.escape


def block(title, key, text):
    return f'<div class="block"><header><h3>{e(title)}</h3><button type="button" data-copy="{key}">Copy</button></header><p class="copy" id="{key}">{e(text)}</p></div>'


stops = [('0', 'The observable universe', '93 billion light-years', '100%'), ('7', 'Laniakea supercluster', 'about 520 million light-years', '72%'),
         ('14', 'Milky Way to Andromeda', '2.5 million light-years', '44%'), ('19', 'The Milky Way', 'about 100,000 light-years', '56%'),
         ('33', 'Sun to Proxima Centauri', 'about 4.2 light-years', '39%'), ('46', 'Neptune’s orbit', '9 billion km across', '72%'),
         ('58', 'The Sun', '1.39 million km', '46%'), ('60', 'Earth to the Moon', '384,400 km', '50%'), ('65', 'Earth', '12,742 km', '53%'),
         ('88', 'A person', '1.7 m', '60%'), ('106', 'Red blood cell', '7.8 micrometers', '72%'), ('112', 'Flu virus', 'about 100 nanometers', '59%'),
         ('118', 'DNA double helix', '2 nanometers wide', '76%'), ('121', 'Hydrogen atom', 'about 0.1 nanometers', '32%'),
         ('138', 'Proton', 'about 1.7 femtometers', '67%'), ('156', 'Deepest scale probed', 'about 10⁻²⁰ m', '104%'), ('205', 'Planck length', '1.6 × 10⁻³⁵ m', '94%')]
theory = [('Stand-in for the omniverse', 'more than 10^10^10^122 megaparsecs', 'Don Page, 2007 (JCAP; arXiv hep-th/0610199)', 'A lower limit for our universe alone in one speculative model. The omniverse can’t be smaller than a universe inside it.', 'https://arxiv.org/abs/hep-th/0610199'),
          ('Copy distance', 'about 10^10^115 meters', 'Max Tegmark, 2003 (arXiv astro-ph/0302131)', 'A thought experiment: how far away an identical copy of everything we can see should be, if space is infinite and evenly filled with matter.', 'https://arxiv.org/abs/astro-ph/0302131'),
          ('Our whole universe', 'at least 10^23 × larger than the part we can see', 'Alan Guth, The Inflationary Universe, 1997 (quoted here)', 'A worked example of inflation, not a measurement. The video starts this stretch at 1.41 × 10^34 light-years (2^77 ≈ 1.5 × 10^23 times what we can see), exactly 77 cuts above the observable universe.', 'https://www.physicsforums.com/threads/ratio-between-the-sizes-of-the-observed-and-the-entire-universe.963721/'),
          ('Observable universe', 'about 93 billion light-years', 'Standard cosmology (Wikipedia, Britannica)', 'From here down every cut is shown and every object is drawn to scale.', 'https://en.wikipedia.org/wiki/Observable_universe')]
rows_s = ''.join(f'<tr><td class="n">{a}</td><td>{e(b)}</td><td>{e(c)}</td><td class="n">{d}</td></tr>' for a, b, c, d in stops)
rows_t = ''.join(f'<tr><td>{e(a)}</td><td><strong>{e(b)}</strong></td><td><a href="{u}">{e(c)}</a><div class="q">{e(d)}</div></td></tr>' for a, b, c, d, u in theory)
checks = ''.join(f'<li class="{cls}"><span class="mark">{e(m)}</span><span>{e(t)}</span></li>' for cls, m, t in S['checks'])
page = f'''<title>Cutting the Omniverse</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap">
<style>
/* VOICE a review sheet Michael checks before a video goes out; same family as his other delivery pages
   LAYOUT laptop: wide player on top, download bar, then copy blocks beside the number tables; phone: one column
   COLOUR night navy ground, violet for the theory zone and gold for the measured zone, as in the video */
:root{{--bg:#f4f4fb;--panel:#ffffff;--fg:#141a33;--muted:#59607c;--line:#dadcec;--accent:#6a3fc4;--accent-ink:#ffffff;--gold:#9a6a00;--ok:#17794a;--chip:#e9e9f7;--display:"Space Grotesk","Segoe UI",system-ui,sans-serif;--body:"Inter","Segoe UI",system-ui,sans-serif}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--bg:#080b1c;--panel:#101633;--fg:#ecefff;--muted:#9da6c8;--line:#252e5c;--accent:#be8cff;--accent-ink:#1b0b3a;--gold:#ffcd5a;--ok:#5fd39a;--chip:#1a2250;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#080b1c;--panel:#101633;--fg:#ecefff;--muted:#9da6c8;--line:#252e5c;--accent:#be8cff;--accent-ink:#1b0b3a;--gold:#ffcd5a;--ok:#5fd39a;--chip:#1a2250;color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--fg);font-family:var(--body);font-size:16px;line-height:1.5;overflow-x:clip}}
.wrap{{max-width:1120px;margin:0 auto;padding-block:28px 56px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:flex;flex-direction:column;gap:28px}}
.sub{{font-size:14px;color:var(--muted);font-weight:500}}
h1{{font-family:var(--display);font-size:clamp(26px,4.4vw,40px);line-height:1.12;margin:6px 0 12px;text-wrap:balance}}
h2{{font-family:var(--display);font-size:20px;margin:0 0 12px}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip{{background:var(--chip);border-radius:999px;padding:4px 12px;font-size:13px;font-weight:500;font-variant-numeric:tabular-nums}}
.chip.hold{{background:var(--accent);color:var(--accent-ink)}}
video{{width:100%;aspect-ratio:16/9;background:#000;border-radius:14px;display:block}}
.note{{font-size:13px;color:var(--muted);margin:10px 0 0}}
.dl{{display:flex;flex-wrap:wrap;gap:12px;margin-top:14px}}
a.btn{{font:600 15px var(--body);background:var(--accent);color:var(--accent-ink);border-radius:10px;padding:11px 18px;text-decoration:none;display:inline-block}}
a.btn.alt{{background:transparent;color:var(--accent);border:1.5px solid var(--accent)}}
.grid{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px;align-items:start}}
@media (max-width:820px){{.grid{{grid-template-columns:minmax(0,1fr)}}}}
.stack{{display:flex;flex-direction:column;gap:16px}}
.block{{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}}
.block header{{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-bottom:8px}}
.block h3{{font-size:14px;color:var(--muted);margin:0;font-weight:600}}
.copy{{white-space:pre-wrap;overflow-wrap:anywhere;margin:0;font-size:15px}}
.copy.long{{max-height:340px;overflow-y:auto}}
button{{font:600 13px var(--body);background:var(--accent);color:var(--accent-ink);border:0;border-radius:8px;padding:7px 14px;cursor:pointer;flex:none}}
button:focus-visible,a:focus-visible{{outline:3px solid var(--accent);outline-offset:2px}}
a{{color:var(--accent)}}
.thumb{{display:flex;gap:16px;align-items:center;flex-wrap:wrap}}
.thumb img{{width:200px;border-radius:10px;border:1px solid var(--line)}}
table{{border-collapse:collapse;width:100%;font-size:14px}}
th,td{{text-align:left;padding:8px 10px;border-top:1px solid var(--line);vertical-align:top}}
th{{font-size:13px;color:var(--muted);border-top:0}}
td.n{{font-variant-numeric:tabular-nums;white-space:nowrap;font-weight:600;color:var(--gold)}}
.q{{color:var(--muted);font-size:13px;margin-top:4px}}
.scroll{{overflow-x:auto}}
ul.todo{{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:8px}}
ul.todo li{{display:flex;gap:10px;align-items:baseline}}
ul.todo .mark{{flex:none;width:72px;font-size:13px;font-weight:600;color:var(--muted)}}
ul.todo .done .mark{{color:var(--ok)}}
@media(max-width:600px){{table{{font-size:13px}}th,td{{padding:6px 4px}}}}
</style>
<div class="wrap">
 <div>
  <div class="sub">Explorer Man · long-form · made Dec 4, 2026</div>
  <h1>{e(C['title'])}</h1>
  <div class="chips"><span class="chip hold">Not posted · say “post it”</span><span class="chip">{S['duration']}</span><span class="chip">1920 × 1080, 30 fps</span><span class="chip">Sound effects and text, no voice</span><span class="chip">{S['cuts']} sword cuts, each on its sound’s frame</span><span class="chip">Graphics rendered in Blender</span></div>
 </div>
 <div>
  <video controls playsinline preload="metadata" poster="thumbnail.jpg" src="review.mp4"></video>
  <div class="dl"><a class="btn" href="{RAW}cut-omniverse-in-half.mp4">Download the full-quality video (MP4, {S['size_mb']} MB)</a><a class="btn alt" href="{RAW}thumbnail.jpg">Download the thumbnail (JPG)</a><a class="btn alt" href="{BLOB}cut-omniverse-in-half.mp4">Open the file on GitHub</a></div>
  <p class="note">The player above is a lighter review copy. The download button opens the full-quality file in a new tab; if it plays instead of saving, use your browser’s Save option or the GitHub page’s download button.</p>
 </div>
 <div class="grid">
  <div class="stack">
   {block('YouTube title', 't-title', C['title'])}
   {block('Pinned comment', 't-pin', C['pin'])}
   {block('Tags', 't-tags', C['tags'])}
   {block('TikTok caption', 't-tt', C['tiktok'])}
   {block('Instagram caption', 't-ig', C['insta'])}
   <div class="block thumb"><img src="thumbnail.jpg" alt="Thumbnail: a sword slicing a tile of bubble universes, with the words Cutting the Omniverse in Half"><div><h3>Thumbnail</h3><span>1280 × 720</span></div></div>
  </div>
  <div class="stack">
   <div class="block"><header><h3>YouTube description (with chapters)</h3><button type="button" data-copy="t-desc">Copy</button></header><p class="copy long" id="t-desc">{e(C['desc'])}</p></div>
   <div class="block"><h3 style="margin-bottom:8px">Checks</h3><ul class="todo">{checks}</ul></div>
  </div>
 </div>
 <div>
  <h2>How the omniverse got a size</h2>
  <div class="block scroll"><table><tr><th>Step</th><th>Size used</th><th>Where it comes from</th></tr>{rows_t}</table></div>
  <p class="note">Nobody knows the omniverse’s size, and it may be infinite. The video says so, shows that halving infinity changes nothing, then uses these published numbers, each labelled “theory zone · not measured” on screen.</p>
 </div>
 <div>
  <h2>The 205 measured cuts</h2>
  <div class="block scroll"><table><tr><th>Cut</th><th>What is in the piece</th><th>Its real size</th><th>Share of the piece’s width</th></tr>{rows_s}</table></div>
  <p class="note">After N cuts the piece is 93 billion light-years ÷ 2^N wide. Each stop is a whole cut at which the object fits inside the piece, so it can be drawn to scale. At cut 156 the piece itself is about 10⁻²⁰ m wide.</p>
 </div>
</div>
<script>
{{document.querySelectorAll("button[data-copy]").forEach(function(b){{b.addEventListener("click",function(){{var el=document.getElementById(b.dataset.copy),text=el.textContent;function done(){{b.textContent="Copied";setTimeout(function(){{b.textContent="Copy"}},1600)}}function fallback(){{var r=document.createRange();r.selectNodeContents(el);var s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent="Selected: press copy";setTimeout(function(){{b.textContent="Copy"}},2600)}}try{{navigator.clipboard.writeText(text).then(done,fallback)}}catch(err){{fallback()}}}})}})}}
</script>
'''
os.makedirs(OUT, exist_ok=True); open(os.path.join(OUT, 'index.html'), 'w').write(page); print('wrote', os.path.join(OUT, 'index.html'), len(page))
