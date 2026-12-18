"""画像名・文章・配置を分離した、2枚組資料テンプレート。"""
from pathlib import Path
import argparse, json, io, re, os
import fitz
from PIL import Image

ROOT=Path(__file__).resolve().parent
def sections(path):
 result={};key=None;lines=[]
 for line in path.read_text(encoding='utf-8-sig').splitlines():
  m=re.fullmatch(r'\[([^]]+)\]',line)
  if m:
   if key is not None:result[key]='\n'.join(lines).strip('\n')
   key=m[1];lines=[]
  elif key is not None:lines.append(line)
 if key is not None:result[key]='\n'.join(lines).strip('\n')
 return result
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--frames',action='store_true');ap.add_argument('--scale',type=float);ap.add_argument('--font');ap.add_argument('--bold-font');args=ap.parse_args()
 layout=json.loads((ROOT/'layout.json').read_text(encoding='utf-8'))
 content=json.loads((ROOT/'content.json').read_text(encoding='utf-8'))
 palette=json.loads((ROOT/'colors.json').read_text(encoding='utf-8'))
 copy={k:v['text'] for k,v in content['texts'].items()}
 if (ROOT/'captions.txt').exists():copy.update(sections(ROOT/'captions.txt'))
 paths={k:v['file'] for k,v in content['images'].items()}
 if (ROOT/'images.txt').exists():
  for line in (ROOT/'images.txt').read_text(encoding='utf-8-sig').splitlines():
   if line.strip() and not line.lstrip().startswith('#'):
    k,v=line.split('=',1);paths[k.strip()]=v.strip()
 font=args.font or os.environ.get('AYA_TEMPLATE_FONT')
 regular=[font,'/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc','C:/Windows/Fonts/meiryo.ttc','/System/Library/Fonts/ヒラギノ角ゴシック W3.ttc']
 font=next((p for p in regular if p and Path(p).is_file()),None)
 if not font:raise SystemExit('日本語フォントが必要です。--font でTTF/OTF/TTCファイルを指定してください。')
 bold=args.bold_font or '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
 if not Path(bold).is_file():bold=font
 ff=fitz.Font(fontfile=font);doc=fitz.open();can=layout['canvas'];out=ROOT/'output';out.mkdir(exist_ok=True)
 # CJKのCFFフォントはglyph IDを維持して埋め込み用に縮小する。
 from fontTools import subset
 from fontTools.ttLib import TTFont
 chars=''.join(e.get('label','') for e in layout['elements'])+''.join(v.get('description','') for v in content['images'].values())+'色'+''.join(copy.values())+''.join(paths.keys())+'0123456789. × px'
 used_fonts=[]
 for index,source in enumerate([font,bold]):
  face=TTFont(source,fontNumber=0)
  opts=subset.Options();opts.retain_gids=True
  sub=subset.Subsetter(options=opts);sub.populate(text=chars);sub.subset(face)
  target=out/f'font_{index}.otf';face.save(target);used_fonts.append(str(target))
 font,bold=used_fonts
 def color(s):return tuple(int(s.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))
 images={};group={};warnings=[]
 if not args.frames:
  for e in layout['elements']:
   if e['type']!='image':continue
   k=e['content_key'];name=paths.get(k,'')
   if not name:continue
   p=ROOT/name
   if not p.is_file():raise FileNotFoundError(f'{k}: {p}')
   im=Image.open(p).convert('RGBA')
   if e.get('trim_alpha'):
    bb=im.getbbox()
    if not bb:raise ValueError(f'{k}: 全面透明の画像です')
    im=im.crop(bb)
   images[k]=im
   if e.get('scale_group'):
    s=min(e['w']/im.width,e['h']/im.height);g=e['scale_group'];group[g]=min(group.get(g,s),s)
 for num in sorted(set(e['page'] for e in layout['elements'])):
  p=doc.new_page(width=can['width'],height=can['height']);p.insert_font(fontname='jp',fontfile=font);p.insert_font(fontname='jpB',fontfile=bold)
  for e in (v for v in layout['elements'] if v['page']==num):
   x,y,w,h=[e[k] for k in ['x','y','w','h']];r=fitz.Rect(x,y,x+w,y+h)
   if e['type']=='rect':
    fill=palette.get(e.get('color_key'),{}).get('hex') or e['fill']
    p.draw_rect(r,color=color(e['stroke']) if e.get('stroke') else None,fill=color(fill),width=.65)
    if args.frames and e.get('palette_chip'):
     p.insert_textbox(r,'色',fontname='jp',fontsize=8,color=(.2,.4,.55),align=1)
   elif e['type']=='image':
    k=e['content_key']
    if args.frames:
     p.draw_rect(r,color=(.25,.47,.64),fill=(.94,.97,.99),width=.8,dashes='[5 3]')
     label=content['images'].get(k,{}).get('description',k)+'\n'+k+'\n'+f'{w:g} × {h:g} px'
     p.insert_textbox(fitz.Rect(x+6,y+h/2-25,x+w-6,y+h/2+30),label,fontname='jp',fontsize=9,color=(.2,.4,.55),align=1)
    elif k in images:
     im=images[k];s=group.get(e.get('scale_group'),min(w/im.width,h/im.height));iw,ih=im.width*s,im.height*s
     xx=x+(w-iw)/2;yy=y+h-ih if e.get('anchor')=='bottom_center' else y+(h-ih)/2
     b=io.BytesIO();im.save(b,format='PNG');p.insert_image(fitz.Rect(xx,yy,xx+iw,yy+ih),stream=b.getvalue())
   else:
    k=e['content_key']
    if args.frames and e.get('editable'):
     p.draw_rect(r,color=(.55,.67,.74),fill=(.96,.98,.99),width=.6,dashes='[3 2]')
     p.insert_textbox(fitz.Rect(x+3,y+2,x+w-3,y+h),e.get('label',k),fontname='jp',fontsize=min(8,e['size']),color=(.3,.45,.52))
     continue
    value=copy.get(k,'');size=e['size'];leading=e.get('leading',1.65);lines=[];line=''
    for char in value:
     if char=='\n' or ff.text_length(line+char,fontsize=size)>w:
      lines.append(line);line='' if char=='\n' else char
     else:line+=char
    if line:lines.append(line)
    used=len(lines)*size*leading
    if used>h+max(1,size*.1):warnings.append(f'{k}: 文章が枠の高さを超過（必要{used:.1f}px / 枠{h:.1f}px）')
    for i,line in enumerate(lines):
     p.insert_text((x,y+size+i*size*leading),line,fontname='jpB' if e.get('bold') else 'jp',fontsize=size,color=color(e['color']))
  stem=('frames' if args.frames else 'sheet')+f'_{num:02d}'
  p.get_pixmap(matrix=fitz.Matrix(args.scale or can['export_scale'],args.scale or can['export_scale']),alpha=False).save(out/(stem+'.png'))
  if args.frames:(out/(stem+'.svg')).write_text(p.get_svg_image(text_as_path=False),encoding='utf-8')
 dest=out/('layout_frames.pdf' if args.frames else 'character_sheets.pdf');doc.save(dest,garbage=4,deflate=True)
 (out/('frames_warnings.txt' if args.frames else 'warnings.txt')).write_text('\n'.join(warnings) if warnings else '文字の枠超過は検出されませんでした。',encoding='utf-8')
 print(dest);print('\n'.join(warnings) if warnings else 'OK: no text overflow')
 if warnings:raise SystemExit(2)
if __name__=='__main__':main()
