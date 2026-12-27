"""Rebuild a static family from zipped UFO 3 masters. Run at repository root."""
import os,sys,math,subprocess,tempfile,logging
from pathlib import Path
from multiprocessing import Pool
os.environ['SOURCE_DATE_EPOCH']='1798329600'
from fontTools.ttLib import TTFont,newTable
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib.tables.O_S_2f_2 import calcCodePageRanges
from fontmake.font_project import FontProject
from gftools.fix import fix_hinted_font
from ttfautohint import ttfautohint
import ufoLib2
logging.basicConfig(level=logging.ERROR)
def refine(f):
 for g in f['glyf'].glyphs.values():
  g.expand(f['glyf'])
  if g.numberOfContours<1:continue
  start=0;contours=[]
  for end in g.endPtsOfContours:
   arr=[[int(g.coordinates[j][0]),int(g.coordinates[j][1]),int(g.flags[j])] for j in range(start,end+1)];start=end+1
   for rnd in range(3):
    for k in range(len(arr)-1,-1,-1):
     if len(arr)<4:break
     a,b,c=arr[k-1],arr[k],arr[(k+1)%len(arr)]
     if not b[2]&1:continue
     dx=b[0]-a[0];dy=b[1]-a[1];ex=c[0]-b[0];ey=c[1]-b[1]
     if a[2]&1:
      if abs(dx)<abs(dy)*.019:b[0]=a[0]
      if abs(dy)<abs(dx)*.019:b[1]=a[1]
     u=math.hypot(dx,dy);v=math.hypot(ex,ey)
     dot=dx*ex+dy*ey
     if a[2]&c[2]&1 and (u*v==0 or dot>u*v*.996 and abs(dx*ey-dy*ex)<(u+v)*3.5):arr.pop(k);continue
     if u*v and dot<-.94*u*v and min(u,v)<13:
      if a[2]&c[2]&1:arr.pop(k)
      elif u<v and not a[2]&1:a[0],a[1]=b[0]-round(ex/v*min(5,u)),b[1]-round(ey/v*min(5,u))
      elif not c[2]&1:c[0],c[1]=b[0]+round(dx/u*min(5,v)),b[1]+round(dy/u*min(5,v))
   contours.append(arr)
  from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
  from array import array
  g.coordinates=GlyphCoordinates([(a,b) for co in contours for a,b,v in co]);g.flags=array('B',[v for co in contours for a,b,v in co]);g.endPtsOfContours=[];k=-1
  for co in contours:k+=len(co);g.endPtsOfContours.append(k)
  g.recalcBounds(f['glyf'])
def polish(f,src):
 import json
 import pathops as po
 from fontTools.pens.ttGlyphPen import TTGlyphPen
 from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
 from array import array
 targets=json.loads(Path('polish.json').read_text()).get(src.stem,[])
 for name in targets:
  if name not in f['glyf']:continue
  old=f['glyf'][name];p=po.Path();old.draw(p.getPen(),f['glyf']);p.simplify(clockwise=True)
  pen=TTGlyphPen(None);p.draw(pen);g=pen.glyph()
  if g.numberOfContours<=0:continue
  start=0;cc=[]
  for end in g.endPtsOfContours:
   arr=[[int(g.coordinates[j][0]),int(g.coordinates[j][1]),int(g.flags[j])] for j in range(start,end+1)];start=end+1
   for rnd in range(4):
    for k in range(len(arr)-1,-1,-1):
     if len(arr)<3:break
     a,b,c=arr[k-1],arr[k],arr[(k+1)%len(arr)]
     if b[:2]==a[:2]:
      a[2]|=b[2];arr.pop(k);continue
     if not b[2]&1:continue
     dx=b[0]-a[0];dy=b[1]-a[1];ex=c[0]-b[0];ey=c[1]-b[1]
     u=math.hypot(dx,dy);v=math.hypot(ex,ey)
     dot=dx*ex+dy*ey
     if not u*v:continue
     if a[2]&c[2]&1 and dot>u*v*.994 and abs(dx*ey-dy*ex)<(u+v)*5:arr.pop(k);continue
     if dot<-.94*u*v:
      if min(u,v)<4:
       arr.pop(k);continue
      # trim the two sides at the cusp and bridge with a short flat.
      r=min(4,u*.38,v*.38)
      x,y=round(dx/u*r),round(dy/u*r);z,h=round(ex/v*r),round(ey/v*r)
      bx,by=b[:2];ln=math.hypot(dx,dy)
      sx,sy=round(-dy/ln*1.6),round(dx/ln*1.6)
      sign=1 if dx*ey-dy*ex>0 else -1
      arr[k:k+1]=[[bx-x-sign*sx,by-y-sign*sy,1],[bx+z+sign*sx,by+h+sign*sy,1]]
   if len(arr)>=3:cc.append(arr)
  if not cc:continue
  g.coordinates=GlyphCoordinates([(x,y) for a in cc for x,y,z in a]);g.flags=array('B',[z for a in cc for x,y,z in a]);g.endPtsOfContours=[];k=-1
  for a in cc:k+=len(a);g.endPtsOfContours.append(k)
  g.numberOfContours=len(cc);g.recalcBounds(f['glyf'])
  if max(abs(getattr(g,key)-getattr(old,key)) for key in ['xMin','yMin','xMax','yMax'])<=10:
   f['glyf'][name]=g

def build(src):
 with tempfile.TemporaryDirectory() as td:
  raw=Path(td)/'source.ttf'
  FontProject().run_from_ufos([str(src)],output=('ttf',),output_path=str(raw),use_production_names=False,overlaps_backend='pathops')
  f=TTFont(raw,recalcTimestamp=False);nm=f['name'];n=src.stem.split('-')[0];sty=src.stem.split('-')[1];it='Italic' in sty;os2=f['OS/2'];w=os2.usWeightClass
  refine(f)
  polish(f,src)
  for g in f.getGlyphOrder():
   glyph=f['glyf'][g]
   if glyph.numberOfContours>0:f['hmtx'][g]=(f['hmtx'][g][0],glyph.xMin)
  os2.setCodePageRanges(calcCodePageRanges(set(f.getBestCmap())));os2.recalcUnicodeRanges(f)
  f['meta']=newTable('meta');f['meta'].data={'dlng':'Latn','slng':'Latn'}
  weight=['','Thin','ExtraLight','Light','Regular','Medium','SemiBold','Bold','ExtraBold','Black'][w//100]
  wt=dict(value=w,name=weight,flags=2 if w==400 else 0)
  if w==400:wt['linkedValue']=700
  ital=dict(value=int(it),name='Italic' if it else 'Roman',flags=0 if it else 2)
  if not it:ital['linkedValue']=1
  buildStatTable(f,[dict(tag='wght',name='Weight',values=[wt]),dict(tag='ital',name='Italic',values=[ital])],macNames=False)
  f['head'].created=f['head'].modified=int(os.environ['SOURCE_DATE_EPOCH'])+2082844800
  f.save(raw)
  hinted=Path(td)/'hint.ttf'
  ttfautohint(in_file=str(raw),out_file=str(hinted),no_info=True,default_script='latn')
  f=TTFont(hinted,recalcTimestamp=False);fix_hinted_font(f)
  f['head'].created=f['head'].modified=int(os.environ['SOURCE_DATE_EPOCH'])+2082844800
  target=Path('fonts')/n.lower();target.mkdir(parents=True,exist_ok=True)
  f.save(target/(src.stem+'.ttf'))
  print(src.stem,flush=True)
if __name__=='__main__':
 sources=sorted(Path('sources').glob('*.ufoz'))
 assert sources
 with Pool(int(os.environ.get('JOBS',4))) as pool:pool.map(build,sources,1)
