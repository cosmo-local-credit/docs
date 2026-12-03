#!/usr/bin/env python3
"""Apply curated candidate corrections and back-translate the final units.

Works only in the supplied non-public workspace. JSON overrides are keyed by
candidate unit index. Additional clarity edits can be recorded separately as
{route,line,source,translation}, with English line numbers excluding notices.
"""
import argparse,json,re,hashlib
from pathlib import Path
from difflib import SequenceMatcher
from generate_documentation_translations import CachedTranslator,MadladTranslator,NllbTranslator
from reconcile_routing_translations import interpolate,localize_links
from review_software_translation import prose
ROOT=Path(__file__).resolve().parents[1]

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--workspace',type=Path,required=True);ap.add_argument('--cache',type=Path,required=True);ap.add_argument('--model',type=Path,default=Path('/home/wor/.cache/clc-translation-models/madlad400-3b-mt-ct2-int8'));ap.add_argument('--threads',type=int,default=12);args=ap.parse_args()
 w=args.workspace;r=json.loads((w/'candidate-review.json').read_text());locale=r['locale'];units=r['units'];overrides=json.loads((w/'corrections.json').read_text());context=json.loads((w/'live-service.json').read_text());splash=json.loads((w/'splash.json').read_text());ui=json.loads((w/'ui.json').read_text())
 # Always start from the original candidate, so repeated review is deterministic.
 original=w/'original';original.mkdir(exist_ok=True)
 for name in ['live-service.json','splash.json','ui.json']:
  p=original/name
  if not p.exists():p.write_bytes((w/name).read_bytes())
 context=json.loads((original/'live-service.json').read_text());splash=json.loads((original/'splash.json').read_text());ui=json.loads((original/'ui.json').read_text())
 texts={}
 for route,source in r['sources'].items():
  op=original/source;op.parent.mkdir(parents=True,exist_ok=True)
  if not op.exists():op.write_bytes((w/'pages'/source).read_bytes())
  text=op.read_text();lines=text.splitlines()
  if len(lines)>2 and lines[2].startswith('> **'):del lines[2:4]
  texts[route]=lines
 def set_path(obj,path,value):
  for key in path[:-1]:obj=obj[int(key)] if isinstance(obj,list) else obj[key]
  obj[int(path[-1]) if isinstance(obj,list) else path[-1]]=value
 templates=json.loads((w/'templates.json').read_text()) if (w/'templates.json').exists() else None
 final=[]
 for i,unit in enumerate(units):
  target=overrides.get(str(i),unit['translation'])
  # Keep code literal. Outside code, trim invalid whitespace inside strong
  # delimiters and separate punctuation-ending labels from CJK/Tibetan prose.
  if not unit['route'].startswith(('context.','splash.')):
   parts=re.split(r'(`[^`]*`)',target)
   target=''.join(part if part.startswith('`') else re.sub(r'\*\*([^*\n]+)\*\*',lambda m:' **'+m[1].strip()+'** ',part) for part in parts).strip()
  route=unit['route'];new=dict(unit,translation=target)
  if route.startswith('context.'):
   set_path(context,route.split('.')[1:],target)
  elif route.startswith('splash.'):
   set_path(splash,route.split('.')[1:],target)
  elif route=='/white-paper#translation-notice':ui['whitePaper']['translationNotice']=target
  elif templates:
   pass
  elif route=='/white-paper/archive':
   old=localize_links(unit['translation'],locale);target_local=localize_links(target,locale)
   text='\n'.join(texts[route]);assert old in text,(i,'archive unit not found');texts[route]=text.replace(old,target_local,1).splitlines()
  else:
   source=(ROOT/'docs/pages'/r['sources'][route]).read_text().splitlines()
   matches=[n for n,line in enumerate(source) if line.strip()==unit['source'].strip()]
   assert len(matches)==1,(i,'source line ambiguous',unit['source'])
   assert len(texts[route])==len(source),(route,'candidate alignment differs')
   texts[route][matches[0]]=localize_links(target,locale)
   new['line']=matches[0]+1
  final.append(new)
 if templates:
  values=[u['translation'] for u in final]
  texts={route:localize_links(interpolate(template,values),locale).splitlines() for route,template in templates.items()}
  fields={'**Service status:**':context['publicationFields']['serviceStatus'],'**Operator and network steward:**':context['publicationFields']['operator'],'**Software copyright:**':context['publicationFields']['copyright']}
  english=(ROOT/'docs/pages/white-paper/index.mdx').read_text().splitlines()
  if len(texts['/white-paper'])!=len(english):raise ValueError('Full publication line alignment differs')
  for i,line in enumerate(english):
   for prefix,label in fields.items():
    if line.startswith(prefix):texts['/white-paper'][i]=re.sub(r'^\*\*.*?\*\*',f'**{label}:**',texts['/white-paper'][i],count=1)
 extras=json.loads((w/'additional-corrections.json').read_text()) if (w/'additional-corrections.json').exists() else []
 for extra in extras:
  route=extra['route'];line=extra['line'];english=(ROOT/'docs/pages'/r['sources'][route]).read_text().splitlines()[line-1];assert english==extra['source']
  texts[route][line-1]=localize_links(extra['translation'],locale);final.append(extra)
 for route,lines in texts.items():
  if route in ['/white-paper','/white-paper/archive']:
   label=ui['whitePaper']['translationTitle'];src=ui['whitePaper']['englishSource'];link=(f'<a data-english-source="true" href="{route}" hrefLang="en">{src}</a>' if route=='/white-paper' else f'[{src}]({route})');lines[2:2]=[f'> **{label}.** {ui["whitePaper"]["translationNotice"]} {link}.','']
  text='\n'.join(lines)+'\n'
  if route=='/white-paper/archive':
   text=re.sub(r'<a\b[^>]*href="([^"]+)"[^>]*>([^<]+)</a>',r'[\2](\1)',text)
   # Vocs 1.4.1 treats root-relative Markdown assets as page routes. Canonical
   # same-origin asset URLs remain real links without bypassing dead-link checks.
   text=text.replace('](/white-paper/Cosmo-Local-','](https://docs.cosmolocal.credit/white-paper/Cosmo-Local-')
   # Native names are identifiers, not translated prose. Keep the complete
   # previous-edition language chooser available in every archive.
   choices=next(line for line in (ROOT/'docs/pages/white-paper/archive.md').read_text().splitlines() if line.startswith('[English]'))
   text=text.rstrip()+'\n\n'+choices+'\n'
  if route=='/white-paper':text=text.replace('Cosmo-Local-Credit-CLC-White-Paper-v1.00.pdf',f'Cosmo-Local-Credit-CLC-White-Paper-v1.00-{locale}.pdf')
  (w/'pages'/r['sources'][route]).write_text(text)
 for name,value in [('live-service.json',context),('splash.json',splash),('ui.json',ui)]: (w/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
 engine=NllbTranslator if (args.model/'sentencepiece.bpe.model').exists() else MadladTranslator
 translator=CachedTranslator(engine(args.model,args.threads),args.cache)
 back=translator.translate_many([prose(u['translation']) for u in final],locale,'en',beam_size=1)
 for u,b in zip(final,back):u['backTranslation']=b;u['similarity']=round(SequenceMatcher(None,prose(u['source']).casefold(),b.casefold(),autojunk=False).ratio(),4)
 out=dict(r,status='awaiting-final-review',method='Curated semantic and clarity revision, followed by independent plain-prose back-translation of all final changed units.',backTranslationModel=args.model.name,units=final)
 (w/'final-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(f'{locale}: independently checked {len(final)} final units; {sum(u["similarity"]<.45 for u in final)} low-confidence results require direct comparison.',flush=True)
if __name__=='__main__':main()
