#!/usr/bin/env python3
"""Promote one manually reviewed v1.00 candidate and build its matching PDF.

No commit, push or deployment. A complete full-tree build remains the release
checkpoint after this command. Preserve all prior PDF and archived TeX bytes.
"""
import argparse,hashlib,json,shutil,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];I18N=ROOT/'docs/i18n';PAGES=ROOT/'docs/pages'
GUIDES=['/introduction/getting-started','/protocol/overview','/governance/mechanics']
def read(path):return json.loads(path.read_text())
def save(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--workspace',type=Path,required=True);args=ap.parse_args();w=args.workspace;r=read(w/'final-review.json');locale=r['locale']
 if (w/'superseded-by.json').exists():raise ValueError('This candidate is superseded; use the complete reviewed successor workspace')
 if r['status']!='review-complete' or r.get('manualReview',{}).get('unitsReviewed')!=len(r['units']):raise ValueError('Every final unit needs manual meaning/clarity review before promotion')
 if any(not u.get('source') or not u.get('translation') or not u.get('backTranslation') for u in r['units']):raise ValueError('Independent back-translation must cover every final unit before promotion')
 low=sum(u['similarity']<.45 for u in r['units'])
 if r['manualReview'].get('lowConfidenceUnitsReviewed')!=low:raise ValueError('Low-confidence review is incomplete')
 release=read(I18N/'white-paper-release.json');software=read(I18N/'software-docs-rollout.json');manifest=read(I18N/f'translation-manifest.{locale}.json');date=r.get('translationPublicationDate','3 December 2026')
 production=read(I18N/'production-alignment.json')
 if production['locales'][locale]['status']=='current' and any(route in production['source']['routes'] for route in r['sources']):
  raise ValueError('Preserve newer production-reviewed guides: regenerate this publication candidate with --paper-only')
 changed_paths=[f'docs/pages/{locale}/{source}' for source in r['sources'].values()]+[f'docs/i18n/messages/{locale}.json',f'white-paper/clc_white_paper_{locale}.tex']
 previous_artifacts={path:digest(ROOT/path) for path in changed_paths if (ROOT/path).exists()}
 prior_report=I18N/f'publication-review.{locale}.json'
 if prior_report.exists():
  prior=read(prior_report)
  # Repeated review in the same release must retain the original protected
  # predecessor, after proving the actual files still match the prior review.
  proofs={f'docs/pages/{locale}/{r["sources"][route]}':entry['sha256'] for route,entry in prior.get('pages',{}).items() if route in r['sources']}
  proofs.update({f'docs/i18n/messages/{locale}.json':prior['splashSha256'],f'white-paper/clc_white_paper_{locale}.tex':prior['texSha256']})
  for path,original in prior.get('previousArtifacts',{}).items():
   if path not in previous_artifacts:continue
   if previous_artifacts[path]!=proofs.get(path):raise ValueError(f'{path}: actual predecessor differs from prior publication review')
   previous_artifacts[path]=original
  save(w/'previous-publication-review.json',prior)
 subprocess.run(['node',str(ROOT/'scripts/record_publication_aliases.mjs'),str(w.resolve())],cwd=ROOT,check=True)
 for route,source in r['sources'].items():shutil.copyfile(w/'pages'/source,PAGES/locale/source)
 for source,target in [('live-service.json',I18N/f'live-service.{locale}.json'),('splash.json',I18N/'messages'/f'{locale}.json'),('ui.json',I18N/'ui'/f'{locale}.json')]:shutil.copyfile(w/source,target)
 report_name=f'publication-review.{locale}.json'
 for route,e in manifest['pages'].items():
  if route not in r['sources']:continue
  e['sourceSha256']=digest(PAGES/e['source']);e['locales'][locale]['sha256']=digest(PAGES/locale/e['source'])
  units=[u for u in r['units'] if u['route']==route]
  e['locales'][locale]['review']={'status':'review-complete','date':date,'method':r['method'],'units':len(units),'lowConfidenceUnits':sum(u['similarity']<.45 for u in units),'report':report_name}
 # Carry unchanged prior review evidence; replace hashes only for guides with
 # actual reviewed changes, retaining their earlier record as history.
 reviewed_guides=[route for route in GUIDES if route in r['sources']]
 if reviewed_guides:
  previous=read(I18N/f'software-review.{locale}.json')
  history=previous.setdefault('followUpReviews',[])
  if not any(e['report']==report_name for e in history):
   history.append({'date':date,'report':report_name,'scope':'Live-service and GEF attribution; final units were independently back-translated and reviewed.','previousPages':{route:previous['pages'][route] for route in reviewed_guides}})
  for route in reviewed_guides:
   source=software['source']['routes'][route]['source'];previous['pages'][route]={'sourceSha256':digest(PAGES/source),'sha256':digest(PAGES/locale/source)}
  save(I18N/f'software-review.{locale}.json',previous)
  software['locales'][locale]['status']='current';software['locales'][locale]['readingNoteStatus']='current'
  save(I18N/'software-docs-rollout.json',software)
 save(I18N/f'translation-manifest.{locale}.json',manifest)
 release['locales'][locale].update(status='current',version='1.00',sourcePublicationDate=release['source']['publicationDate'],translationPublicationDate=date,reviewReport=report_name)
 save(I18N/'white-paper-release.json',release)
 # Export only the catalogs whose complete publication is promoted.
 ready=[code for code,state in release['locales'].items() if state['status']=='current'];aliases={code:'messages'+str(i) for i,code in enumerate(ready)}
 module="import type { SupportedLocale } from './locales'\n"+''.join(f"import {aliases[c]} from './live-service.{c}.json'\n" for c in ready)+"\nexport type LiveServiceMessages = typeof "+aliases['en']+"\n\nexport const liveServiceMessages: Partial<Record<SupportedLocale, LiveServiceMessages>> = {\n"+''.join(f"  '{c}': {aliases[c]},\n" for c in ready)+"}\n"
 (I18N/'live-service.ts').write_text(module)
 subprocess.run([sys.executable,str(ROOT/'scripts/build_white_paper_tex.py'),'--locale',locale],cwd=ROOT,check=True)
 subprocess.run([sys.executable,str(ROOT/'scripts/build_white_paper_pdfs.py'),'--locale',locale],cwd=ROOT,check=True)
 pub_report={k:v for k,v in r.items() if k not in ['sources','status']};pub_report.update(status='review-complete',reviewDate=date,previousArtifacts=previous_artifacts,contextSha256=digest(I18N/f'live-service.{locale}.json'),splashSha256=digest(I18N/'messages'/f'{locale}.json'),pages={},fullPaperSources={})
 for route,source in r['sources'].items():pub_report['pages'][route]={'sourceSha256':digest(PAGES/source),'sha256':digest(PAGES/locale/source)}
 for route,e in release['source']['allPaperSources'].items():
  if manifest['pages'][route]['sourceSha256']!=e['sha256']:raise ValueError(f'{route}: stale source in complete publication')
  pub_report['fullPaperSources'][route]={'sourceSha256':e['sha256'],'sha256':digest(PAGES/locale/e['source'])}
 pub_report['pdfSha256']=digest(ROOT/'docs/public/white-paper'/f'Cosmo-Local-Credit-CLC-White-Paper-v1.00-{locale}.pdf');pub_report['texSha256']=digest(ROOT/'white-paper'/f'clc_white_paper_{locale}.tex')
 save(I18N/report_name,pub_report)
 print(f'{locale}: reviewed web/catalog changes and matching v1.00 PDF/TeX promoted. Run heading/alias updates, full-tree validation and browser checks before a commit.',flush=True)
if __name__=='__main__':main()
