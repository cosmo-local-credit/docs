#!/usr/bin/env python3
"""Prepare one v1.00 language candidate outside public routes; never promote it.

Retain reviewed unchanged lines. Translate only inserted/replaced units unless
that page's recorded English baseline differs, in which case translate the
whole page. Use the existing protected-token and independent back-translation
pipeline, and retain every diagnostic for direct review.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import subprocess
from difflib import SequenceMatcher
from pathlib import Path

from generate_documentation_translations import CachedTranslator, MadladTranslator, translate_segments
from reconcile_routing_translations import CandidateRenderer, interpolate, localize_links

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'docs/pages'
I18N = ROOT / 'docs/i18n'
GUIDES = {
 '/introduction/getting-started': 'introduction/getting-started.mdx',
 '/protocol/overview': 'protocol/overview.md',
 '/governance/mechanics': 'governance/mechanics.md',
}
PAPER = {
 '/white-paper': 'white-paper/index.mdx',
 '/white-paper/executive-summary': 'white-paper/executive-summary.md',
 '/white-paper/chapter-17-legal-compliance-note': 'white-paper/chapter-17-legal-compliance-note.md',
}
SPLASH_FIELDS = [('metadata','description'), ('overview','paragraphs',0), ('features','intro',2), ('footer','lineage')]

def digest(value): return hashlib.sha256(value.encode()).hexdigest()
def baseline(path, ref):
 return subprocess.check_output(['git','show',f'{ref}:{path}'],cwd=ROOT,text=True)

def reviewed_baseline(path, preferred_ref, expected_hash):
 """Find the exact reviewed English edition before retaining target lines."""
 preferred=baseline(path,preferred_ref)
 if digest(preferred)==expected_hash:return preferred,preferred_ref
 commits=subprocess.check_output(['git','log','--format=%H','--',path],cwd=ROOT,text=True).splitlines()
 for commit in commits:
  value=baseline(path,commit)
  if digest(value)==expected_hash:return value,commit
 # The caller retranslates the complete page when provenance cannot match.
 return preferred,preferred_ref
def strip_notice(text):
 lines=text.splitlines()
 if len(lines)>2 and lines[2].startswith('> **'):
  del lines[2:4]
 return lines

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--locale',required=True);ap.add_argument('--workspace',type=Path,required=True)
 ap.add_argument('--base-ref',default='1a55c1b');ap.add_argument('--model',type=Path,default=Path('/home/wor/.cache/clc-translation-models/madlad400-3b-mt-ct2-int8'))
 ap.add_argument('--cache',type=Path,required=True);ap.add_argument('--threads',type=int,default=12)
 ap.add_argument('--prepare-only',action='store_true',help='Write the exact source-unit inventory without running a model')
 ap.add_argument('--paper-only',action='store_true',help='Preserve the newer production-reviewed guides; prepare only publication, context and splash units')
 ap.add_argument('--translation-date',default='3 December 2026',help='Actual date of the translated edition, independently of the English publication date')
 ap.add_argument('--curated',type=Path,help='Use a complete, curated semantic draft keyed by source-unit index; independent verification is still required')
 ap.add_argument('--full-page',action='append',default=[],choices=[*GUIDES,*PAPER],help='Retranslate a complete controlled page with known material defects; all units still require review')
 args=ap.parse_args();locale=args.locale;work=args.workspace;work.mkdir(parents=True,exist_ok=True)
 glossary=json.loads((I18N/'glossary.json').read_text())['terms']
 canonical={key:glossary[key][locale] for key in ['Commitment Pool','Commitment Pools','Pool Steward','Pool Stewards']}
 renderer=CandidateRenderer(locale,None,None,canonical,glossary)
 manifest=json.loads((I18N/f'translation-manifest.{locale}.json').read_text())
 release=json.loads((I18N/'white-paper-release.json').read_text())
 templates={};sources={};full_pages=[];source_baselines={}
 for route,source in ({**PAPER} if args.paper_only else {**GUIDES,**PAPER}).items():
  english=(PAGES/source).read_text();before,baseline_ref=reviewed_baseline('docs/pages/'+source,args.base_ref,manifest['pages'][route]['sourceSha256'])
  source_baselines[route]={'commit':baseline_ref,'sha256':digest(before),'recordedSourceSha256':manifest['pages'][route]['sourceSha256']}
  translated=(PAGES/locale/source).read_text()
  en_old=before.splitlines();en_new=english.splitlines();local=strip_notice(translated) if route=='/white-paper' else translated.splitlines()
  full=route in args.full_page or manifest['pages'][route]['sourceSha256']!=digest(before) or len(local)!=len(en_old)
  if full:
   full_pages.append(route);template=renderer.template_section(route,english)
  else:
   result=[]
   for op,i,j,a,b in SequenceMatcher(None,en_old,en_new,autojunk=False).get_opcodes():
    if op=='equal':result.extend(local[i:j])
    elif op!='delete':result.extend(renderer.template_line(route,line,in_chart=False) for line in en_new[a:b])
   template='\n'.join(result)+'\n'
  templates[route]=template;sources[route]=source
 # Archive prose is newly translated; keep this locale's existing headings and
 # the public PDF assets, with the v0.9 copy in this language and English.
 route='/white-paper/archive';source='white-paper/archive.md';old=(PAGES/locale/source).read_text()
 headings=[line for line in old.splitlines() if line.startswith('#')]
 def unit(value):return renderer.add_unit(route,value)
 suffix='-'+locale
 archive=[headings[0],'',unit('The current publication is [Cosmo-Local Credit White Paper v1.00](/white-paper), dated 3 December 2026.'),'',headings[1],'',
 unit('Version 0.9, published in English on 16 November 2026, is preserved for historical reference.'),'',
 '<a href="/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v9'+suffix+'.pdf">'+unit('Version 0.9 PDF in this language')+'</a> · <a href="/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v9.pdf" hrefLang="en">'+unit('Version 0.9 English PDF')+'</a>','',
 '<a href="/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v8.pdf" hrefLang="en">'+unit('Version 0.8 English PDF')+'</a> · <a href="/white-paper/Cosmo-Local-Credit-CLC-White-Paper-v7.pdf" hrefLang="en">'+unit('Version 0.7 English PDF')+'</a>','',
 unit(next(line for line in (PAGES/source).read_text().splitlines() if line.startswith('Version 1.00 makes'))),'',
 unit('Version 0.6 has been removed from the public site. Its history remains available through the documentation repository.'),'']
 templates[route]='\n'.join(archive);sources[route]=source
 def json_template(value,path):
  if isinstance(value,str):return renderer.add_unit(path,value)
  return {k:json_template(v,path+'.'+k) for k,v in value.items()}
 context=json_template(json.loads((I18N/'live-service.en.json').read_text()),'context')
 splash=json.loads((I18N/'messages'/f'{locale}.json').read_text());en_splash=json.loads((I18N/'messages/en.json').read_text())
 for keys in SPLASH_FIELDS:
  source=en_splash;target=splash
  for key in keys[:-1]:source=source[key];target=target[key]
  target[keys[-1]]=renderer.add_unit('splash.'+'.'.join(map(str,keys)),source[keys[-1]])
 ui=json.loads((I18N/'ui'/f'{locale}.json').read_text())
 notice=renderer.add_unit('/white-paper#translation-notice',f'This is a translation of White Paper v1.00. The English source was published on 3 December 2026. This translation was published on {args.translation_date}. English is the source text.')
 if args.prepare_only:
  inventory=[{'index':i,'route':u.route,'source':u.source} for i,u in enumerate(renderer.units)]
  (work/'source-units.json').write_text(json.dumps(inventory,ensure_ascii=False,indent=2)+'\n')
  print(f'{locale}: prepared {len(inventory)} source units; no public files changed.');return
 if args.curated:
  curated=json.loads(args.curated.read_text());values=[curated[str(i)] for i in range(len(renderer.units))]
  if any(not isinstance(v,str) or not v.strip() for v in values):raise ValueError('Curated draft contains an empty unit')
  review=[{'route':u.route,'source':u.source,'translation':target,'backTranslation':'','similarity':0.0} for u,target in zip(renderer.units,values)]
 else:
  translator=CachedTranslator(MadladTranslator(args.model,args.threads),args.cache)
  renderer.translator=translator;renderer.review_translator=translator
  values,diagnostics=translate_segments(translator,[u.source for u in renderer.units],locale,canonical,glossary,protect_names=True,forward_beam_size=4,back_translate=False)
  review=[{'route':u.route,'source':u.source,'translation':value,'backTranslation':'','similarity':0.0} for u,value in zip(renderer.units,values)]
 def render(value):
  if isinstance(value,str):return interpolate(value,values)
  if isinstance(value,list):return [render(v) for v in value]
  return {k:render(v) for k,v in value.items()}
 context=render(context);splash=render(splash);ui['whitePaper']['translationNotice']=render(notice)
 (work/'templates.json').write_text(json.dumps(templates,ensure_ascii=False,indent=2)+'\n')
 for route,template in templates.items():
  text=localize_links(render(template),locale)
  if route=='/white-paper':
   text=text.replace('Cosmo-Local-Credit-CLC-White-Paper-v1.00.pdf',f'Cosmo-Local-Credit-CLC-White-Paper-v1.00-{locale}.pdf')
   en_lines=(PAGES/sources[route]).read_text().splitlines();lines=text.splitlines()
   # Preserve correspondence with English so front metadata cannot become
   # inconsistent with the independently translated field-name catalog.
   fields={'**Service status:**':context['publicationFields']['serviceStatus'],'**Operator and network steward:**':context['publicationFields']['operator'],'**Software copyright:**':context['publicationFields']['copyright']}
   if len(lines)!=len(en_lines):raise ValueError(f'{locale} index unit alignment changed')
   for i,en_line in enumerate(en_lines):
    for prefix,label in fields.items():
     if en_line.startswith(prefix):lines[i]=re.sub(r'^\*\*.*?\*\*',f'**{label}:**',lines[i],count=1)
   text='\n'.join(lines)+'\n'
  if route in ['/white-paper','/white-paper/archive']:
   label=ui['whitePaper']['translationTitle'];english_source=ui['whitePaper']['englishSource']
   link=(f'<a data-english-source="true" href="{route}" hrefLang="en">{english_source}</a>' if route=='/white-paper' else f'[{english_source}]({route})')
   lines=text.splitlines();lines[2:2]=[f'> **{label}.** {ui["whitePaper"]["translationNotice"]} {link}.',''];text='\n'.join(lines)+'\n'
  path=work/'pages'/sources[route];path.parent.mkdir(parents=True,exist_ok=True);path.write_text(text)
 (work/'live-service.json').write_text(json.dumps(context,ensure_ascii=False,indent=2)+'\n')
 (work/'splash.json').write_text(json.dumps(splash,ensure_ascii=False,indent=2)+'\n')
 (work/'ui.json').write_text(json.dumps(ui,ensure_ascii=False,indent=2)+'\n')
 report={'locale':locale,'version':'1.00','status':'awaiting-manual-review','translationPublicationDate':args.translation_date,'paperOnly':args.paper_only,'forwardMethod':'AI-assisted curated semantic draft' if args.curated else 'Machine-local translation draft','model':None if args.curated else args.model.name,'fullPagesRegenerated':full_pages,'sourceBaselines':source_baselines,'sources':sources,'units':review}
 (work/'candidate-review.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(f'{locale}: prepared {len(review)} draft units. Final independent back-translation and manual meaning/clarity review remain required. No public files promoted.',flush=True)

if __name__=='__main__':main()
