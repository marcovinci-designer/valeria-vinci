from fontTools.ttLib import TTFont
from pathlib import Path
css=[];options=[];out=Path('web');out.mkdir(exist_ok=True)
for path in sorted(Path('fonts').glob('*/*.ttf')):
 f=TTFont(path,recalcTimestamp=False);f.flavor='woff2';filename=path.stem+'.woff2';f.save(out/filename);n,s=path.stem.split('-');n=f['name'].getDebugName(16) or 'Valeria Vinci';w=f['OS/2'].usWeightClass;it='italic' if 'Italic' in s else 'normal'
 css.append('@font-face{font-family:"%s";font-weight:%s;font-style:%s;font-display:swap;src:url("%s") format("woff2")}'%(n,w,it,filename))
 options.append('<option data-weight="%d" data-style="%s" %s>%s</option>'%(w,it,'selected' if s=='Regular' else '',s))
(out/'fonts.css').write_text('\n'.join(css)+'\n')
(out/'index.html').write_text('''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>FAMILY • Marco Vinci</title><link rel="stylesheet" href="fonts.css"><style>
body{font:16px system-ui;margin:4vw;color:#182135;background:#f6f4ea}nav{display:flex;flex-wrap:wrap;gap:22px;border-block:1px solid;padding:18px 0;align-items:center}select{font:inherit;padding:5px}main{line-height:1.45;overflow-wrap:anywhere;font-family:'FAMILY';margin-top:42px;font-kerning:normal}section{font-size:.53em;line-height:1.6;border-top:1px solid;margin:35px 0;padding-top:22px}header{font-weight:bold;letter-spacing:1px;margin-bottom:24px}footer{margin-top:30px;font-size:13px}</style>
<header>FAMILY &nbsp; / &nbsp; MARCO VINCI &nbsp; / &nbsp; 1.001</header>
<nav><select id="style" aria-label="Style">OPTIONS</select><label><input id="size" type="range" min="14" max="160" value="60"> <output id="out"></output></label>
<label><input id="liga" type="checkbox" checked>Ligatures</label><label><input type="checkbox" id="dlig">Discretionary</label><label><input type="checkbox" id="ss01">Alternates</label></nav>
<main><div contenteditable="true" spellcheck="false">FAMILY<br>La città si sveglia all’alba.</div><section contenteditable="true" spellcheck="false">ABCDEFGHIJKLMNOPQRSTUVWXYZ<br>abcdefghijklmnopqrstuvwxyz<br>À È É Ì Ò Ù  Ð ð Þ þ  Ő ő Ș ș ą ę<br>1234567890 &amp; # @ € ₹ £ + − × ÷ =<br>fi fl ff ffi ffl · a g R · AV To WA<br>q́ q̨ q̦ q́̈</section></main>
<footer>Edit either text area to try your own words. SIL Open Font License 1.1 • marcovinci.net</footer>
<script>
const el=id=>document.getElementById(id);
function update(){
const o=el("style").selectedOptions[0],m=document.querySelector("main");m.style.fontSize=el("out").value=el("size").value+"px";m.style.fontWeight=o.dataset.weight;m.style.fontStyle=o.dataset.style;m.style.fontFeatureSettings=["liga","dlig","ss01"].map(k=>'"'+k+'" '+Number(el(k).checked)).join(", ")}
document.querySelector("nav").oninput=update;update();
</script></html>'''.replace('FAMILY',n).replace('OPTIONS',''.join(options)))
