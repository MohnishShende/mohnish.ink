#!/usr/bin/env python3
"""Native review/production builder. Uses existing Ruby/Bundler; installs nothing."""
from pathlib import Path
from urllib.parse import urlsplit
import argparse,json,re,shutil,subprocess,os,hashlib,sys
SOURCE=Path(__file__).resolve().parents[1]
PAGES=['about','biography','publications','investigative-research','essays','intelligence-osint','cv','404','licensing']
FIXED=['_pages/publications-feed.xml','_layouts/publication_record.liquid','_includes/site/publication-record.liquid','CNAME','LICENSE-CODE.md','LICENSE-CONTENT.md','THIRD-PARTY-NOTICES.md','_data/production.json','_data/local_assets.json','Gemfile','Gemfile.lock','.gitignore','LICENSE','robots.txt','_plugins/site_publication.rb','_layouts/research.liquid','_layouts/research_article.liquid','_layouts/research_cv.liquid','_includes/site/article-card.liquid','_includes/site/approved-document.liquid','_includes/site/research-index.liquid','_data/cv.yml','_data/documents.yml','_data/socials.yml','_data/research_sections.json','_data/publication_allowlist.json','assets/identity/research.css','assets/identity/preferences.js','assets/identity/mohnish-illustration.webp','assets/research/migration.css','assets/research/presentation.css','bin/build-site.py','bin/check-publication-documents.rb'] + ['_pages/'+n+'.md' for n in PAGES]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def die(message):raise SystemExit(message)
def front(p):return {k:json.loads(v.strip()) for k,v in (line.split(':',1) for line in p.read_text().split('---',2)[1].strip().splitlines())}
def assemble(target,origin,base,test):
 if target.exists():die('Release destination already exists; choose a new empty path to preserve previous trees.')
 if target.is_relative_to(SOURCE):die('Release tree must be outside the working source.')
 approvals=json.loads((SOURCE/'_data/publication_allowlist.json').read_text())
 if not isinstance(approvals,list):die('Allowlist must be a list.')
 cards=json.loads((SOURCE/'_data/article_cards.json').read_text());figs=json.loads((SOURCE/'_data/illustrations.json').read_text());routes={front(p)['permalink']:p for p in SOURCE.glob('_research/**/*.md')}
 selected={};assets=set();by_route={}
 for a in approvals:
  route=a.get('article_url');p=routes.get(route)
  if route in by_route or a.get('local_candidate_approved') is not True or not a.get('owner_approval_record') or not p or sha(p)!=a.get('source_sha256'):die('Missing or invalid owner local-candidate authorization/hash.')
  if a.get('publication_approved') is not True or not str(a.get('owner_publication_approval_record','')).strip():die('Production requires explicit owner publication approval (publication_approved true with owner_publication_approval_record): '+route)
  by_route[route]=a;selected[route]=p
  for asset in a.get('assets',[]):
   n=asset.get('path','');q=SOURCE/n
   if not n.startswith('assets/research/') or '..' in Path(n).parts or not q.is_file() or q.is_symlink() or sha(q)!=asset.get('sha256'):die('Invalid approved associated asset.')
   assets.add(n)
 documents=[d for d in json.loads((SOURCE/'_data/documents.yml').read_text()) if d['article_url'] in selected]
 for d in documents:
  q=SOURCE/d['path'].lstrip('/')
  if d.get('local_candidate_approved') is not True or not (d.get('publication_approved') is True and str(d.get('owner_publication_approval_record','')).strip()) or not d.get('safety_reviewed') or not d.get('metadata_reviewed') or not re.fullmatch(r'/assets/documents/[a-z0-9][a-z0-9.-]*\.pdf',d['path']) or not q.is_file() or q.is_symlink() or sha(q)!=d['sha256']:die('Invalid reviewed PDF asset.')
 target.mkdir(parents=True)
 local=json.loads((SOURCE/'_data/local_assets.json').read_text())['resources']
 for item in local:
  p=SOURCE/item['path']
  if not item['path'].startswith('assets/third-party/') or '..' in p.parts or p.is_symlink() or sha(p)!=item['sha256']:die('Invalid local third-party asset.')
 for n in FIXED+[item['path'] for item in local]:
  p=SOURCE/n
  if not p.is_file() or p.is_symlink():die('Required reviewed build input missing: '+n)
  q=target/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
  if n.startswith('_pages/'):
   text=q.read_text();text=re.sub(r'^index_intro:.*$', 'index_intro: \"Essays selected for this local release candidate.\"' if n=='_pages/essays.md' else 'index_intro: \"\"', text, flags=re.M);q.write_text(text)
 config=(SOURCE/'_config.yml').read_text();config=re.sub(r'^publication_mode:.*$', 'publication_mode: production',config,flags=re.M);config=re.sub(r'^url:.*$', 'url: '+json.dumps(origin),config,flags=re.M);config=re.sub(r'^baseurl:.*$', 'baseurl: '+json.dumps(base),config,flags=re.M);config=re.sub(r'(?m)^(imagemagick:\n[ ]+)enabled:.*', r'\1enabled: false', config);config=re.sub(r'(?m)^(?:reserved_test_origin|disable_disk_cache|release_stage|public_deployment_authorized):.*\n?', '', config);config += '\nrelease_stage: local_candidate\npublic_deployment_authorized: false\nreserved_test_origin: '+str(test).lower()+'\ndisable_disk_cache: true\n'
 # Release configuration retains only the two required pinned third-party libraries.
 config=re.sub(r'(?ms)^third_party_libraries:\n.*?(?=^# -{5,})', 'third_party_libraries: '+json.dumps({'download':False,'fontawesome':{'version':'7.2.0','integrity':{'css':'sha256-MVopmdyC2tYTiJ8wlktf0uh0v4NgT+vNdyVFepi7Q0c='},'url':{'css':base+'/assets/third-party/fontawesome-7.2.0/css/all.min.css'}},'mathjax':{'version':'3.2.2','integrity':{'js':'sha256-MASABpB4tYktI2Oitl4t+78w/lyA+D7b/s9GEP0JOGI='},'url':{'js':base+'/assets/third-party/mathjax-3.2.2/es5/tex-mml-chtml.js','fonts':base+'/assets/third-party/mathjax-3.2.2/es5/output/chtml/fonts/woff-v2/'}}})+'\n\n', config)
 (target/'_config.yml').write_text(config)
 (target/'_data/documents.yml').write_text(json.dumps(documents,ensure_ascii=False,indent=2)+'\n')
 catalog=json.loads((SOURCE/'_data/publication_catalog.json').read_text())
 catalog={k:{a:b for a,b in v.items() if a!='existing_local_route'} for k,v in catalog.items() if v['route'] in selected}
 (target/'_data/publication_catalog.json').write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
 for d in documents:
  n=d['path'].lstrip('/');q=target/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(SOURCE/n,q)
 for route,p in selected.items():
  q=target/p.relative_to(SOURCE);q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 for n in assets:
  q=target/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(SOURCE/n,q)
 (target/'_data/article_cards.json').write_text(json.dumps({k:v for k,v in cards.items() if k in selected},ensure_ascii=False,indent=2)+'\n')
 (target/'_data/illustrations.json').write_text(json.dumps({k:v for k,v in figs.items() if 'assets/research/'+k in assets},ensure_ascii=False,indent=2)+'\n')
 q=target/'.github/workflows/pages.yml';q.parent.mkdir(parents=True);shutil.copy2(SOURCE/'release/pages.yml' if (SOURCE/'release/pages.yml').exists() else SOURCE/'.github/workflows/pages.yml',q)
 (target/'README.md').write_text('''# Research website — release-only source

This tree is a LOCAL RELEASE CANDIDATE containing only hash-allowlisted local article/publication candidates and reviewed PDF/illustration assets. Its registry authorizes local preparation only. No public deployment or final publication is authorized. CV remains pending; PDF copies are individually reviewed local candidates, not publicly authorized releases. Pinned Font Awesome and MathJax assets are hosted locally with notices. Unused external icon libraries are removed.

Use bin/build-site.py to assemble a fresh production tree with an explicit HTTPS origin; reserved .invalid test origins require --test-origin and cannot deploy in GitHub Actions. Raw Jekyll production builds fail unless the source is an intact assembled release tree. Preserve LICENSE for upstream code; no blanket content/illustration license is inferred.
''')
 manifest={str(p.relative_to(target)):sha(p) for p in sorted(target.rglob('*')) if p.is_file()};(target/'_release_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 return manifest
p=argparse.ArgumentParser();p.add_argument('--mode',choices=['local-review','production'],required=True);p.add_argument('--origin');p.add_argument('--baseurl');p.add_argument('--test-origin',action='store_true');p.add_argument('--release-tree',type=Path);p.add_argument('--destination',type=Path,required=True);p.add_argument('--prepare-only',action='store_true');a=p.parse_args()
if a.mode=='production' and a.baseurl is None:die('Production requires an explicit --baseurl (empty for root).')
base=(a.baseurl if a.baseurl is not None else '/al-folio').rstrip('/')
if base and (not base.startswith('/') or not re.fullmatch(r'/[A-Za-z0-9_/-]+',base) or '..' in base):die('Invalid baseurl.')
origin=a.origin or ('http://127.0.0.1:4000' if a.mode=='local-review' else '')
u=urlsplit(origin)
if u.path not in ['', '/'] or u.query or u.fragment or u.username or u.password:die('Origin must be scheme plus host only.')
if a.mode=='production':
 if u.scheme!='https' or not u.hostname or u.hostname in ['localhost','127.0.0.1']:die('Explicit HTTPS production origin required.')
 if u.hostname.endswith('.invalid') and not a.test_origin:die('Reserved origin requires explicit --test-origin.')
 if a.test_origin and (not u.hostname.endswith('.invalid') or os.getenv('GITHUB_ACTIONS')=='true'):die('Test mode is only for reserved .invalid local validation.')
 if not a.release_tree:die('Production requires a separate release tree.')
 source=a.release_tree.resolve();manifest=assemble(source,origin.rstrip('/'),base,a.test_origin);config=source/'_config.yml';mode='production'
else:
 source=SOURCE;mode='local_review';profile=SOURCE/'.build-profiles';profile.mkdir(exist_ok=True);config=profile/('review-'+hashlib.sha256((origin+base+str(a.destination)).encode()).hexdigest()[:12]+'.yml');config.write_text(json.dumps({'publication_mode':mode,'url':origin.rstrip('/'),'baseurl':base}))
if a.prepare_only:sys.exit(0)
destination=a.destination.resolve()
if mode=='production' and destination.exists():die('Production output destination must be fresh; previous output is preserved.')
if destination==source or destination==SOURCE or (source!=SOURCE and destination.is_relative_to(SOURCE)):die('Unsafe build destination.')
env=os.environ.copy();env['JEKYLL_ENV']='production' if mode=='production' else 'development'
configs=str(source/'_config.yml') if mode=='production' else str(SOURCE/'_config.yml')+','+str(config)
subprocess.run(['bundle','_4.0.6_','exec','jekyll','build','--config',configs,'--destination',str(destination)],cwd=source,env=env,check=True)
if mode=='production':
 docmap={d['path'].lstrip('/'):d for d in json.loads((source/'_data/documents.yml').read_text())}
 for f in destination.rglob('*'):
  if f.is_file() and f.suffix.lower() in ['.zip','.docx','.tex','.bib','.ipynb']:die('Unapproved source/archive in production output: '+str(f))
  if f.is_file() and f.suffix.lower()=='.pdf':
   key=str(f.relative_to(destination))
   if key not in docmap or sha(f)!=docmap[key]['sha256']:die('Unapproved or altered PDF in output: '+str(f))
 for key,d in docmap.items():
  if not (destination/key).is_file() or sha(destination/key)!=d['sha256']:die('Reviewed PDF missing from generated output.')
 # Every generated article path must correspond to a final approved source; the empty-list case fails closed.
 allow=json.loads((source/'_data/publication_allowlist.json').read_text())
 if not allow:
  for folder in ['essays','publications','investigative-research','intelligence-osint']:
   if any(p.name!='index.html' or p.parent!=destination/folder for p in (destination/folder).rglob('*.html')):die('Unexpected research output with empty allowlist.')
  if any((destination/'assets/research').glob('*.webp')):die('Unapproved research illustration in production output.')
print(json.dumps({'mode':mode,'origin':origin,'baseurl':base,'source':str(source),'destination':str(destination)}))
