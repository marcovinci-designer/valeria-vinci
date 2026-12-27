"""Regression tests. Execute at the repository root after build.py."""
from fontTools.ttLib import TTFont
import csv,hashlib,unicodedata as ud
from pathlib import Path
import glyphsets,uharfbuzz as hb,ots
core=set(glyphsets.unicodes_per_glyphset('GF_Latin_Core'))
samples=['Città, pioggia e caffè','Fjölskylda Þórðar','Știință și învățământ','Łódź, gęślą jaźń','Ősz és tűz','Dvořák žluťoučký','L’été à Noël','Straße ẞ','São João','¿Qué tal?','Příliš žluťoučký kůň','Ħal Għargħur']
out=Path('qa');out.mkdir(exist_ok=True)
data=[]
for path in sorted(Path('fonts').glob('*/*.ttf')):
 f=TTFont(path);m=f.getBestCmap();assert core<=set(m)
 assert not ots.sanitize(str(path),capture_output=True).returncode,path
 assert f['name'].getDebugName(9)=='Marco Vinci' and f['name'].getDebugName(5)=='Version 1.001'
 assert f['OS/2'].fsSelection&128 and f['OS/2'].achVendID=='MCVI'
 assert round(f['head'].fontRevision,3)==1.001 and f['head'].yMax<=1100 and f['head'].yMin>=-300
 assert all(x in f for x in ('fpgm','prep','STAT','GDEF','GSUB','GPOS'))
 assert f['GDEF'].table.LigCaretList.LigGlyphCount>=9
 assert len({f['hmtx'][m[ord(c)]][0] for c in '+−=÷×±<>'})==1
 H=hb.Font(hb.Face(path.read_bytes()))
 def run(s,**feat):
  b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(H,b,feat)
  assert all(i.codepoint for i in b.glyph_infos),(s,path)
  return [(i.codepoint,j.x_advance,j.x_offset,j.y_offset) for i,j in zip(b.glyph_infos,b.glyph_positions)]
 for s in samples:assert run(ud.normalize('NFC',s))==run(ud.normalize('NFD',s)),s
 for v in sorted(core):
  if ud.category(chr(v))=='Mn':
   a=run('q'+chr(v));assert len(a)==2 and a[-1][1]==0 and a[-1][2],(path,v,a)
 assert run('q́̈')[-1][3]>run('q́')[-1][3]
 assert run('j́')[0][0]==run('ȷ')[0][0]
 assert all(len(run(s))==1 for s in ['fi','ff','fl','ffi','ffl'])
 assert run('agR',ss01=True)!=run('agR') and run('AV')!=run('AV',kern=False)
 family=path.name.split('-')[0]
 for s in dict(Serenia='ct st Th tt',FedroVinci='VE TR IX XA',Morbia='fu or ra oo',ValeriaVinci='Ve um mi ia',QuadraVinci='tt ri ti rt')[family].split():assert len(run(s,dlig=True))==1
 data.append([path.name,len(core),len(m),len(f.getGlyphOrder()),len(samples),len([x for x in core if ud.category(chr(x))=='Mn']),'PASS',hashlib.sha256(path.read_bytes()).hexdigest()])
with open(out/'verification.csv','w') as w:
 writer=csv.writer(w);writer.writerow(['File','Latin Core','Unicode','Glyphs','NFC=NFD','Marks','OTS and shaping','SHA256']);writer.writerows(data)
print(len(data),'styles tested')
