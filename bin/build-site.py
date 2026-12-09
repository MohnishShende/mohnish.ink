#!/usr/bin/env python3
"""Native review/production builder. Uses existing Ruby/Bundler; installs nothing."""
from pathlib import Path
from urllib.parse import urlsplit
import argparse,json,re,shutil,subprocess,os,hashlib,sys,tempfile
SOURCE=Path(__file__).resolve().parents[1]
PAGES=['about','biography','publications','investigative-research','essays','manifesto','intelligence-osint','cv','404','licensing']
FIXED=['_pages/publications-feed.xml','_layouts/publication_record.liquid','_includes/site/publication-record.liquid','CNAME','LICENSE-CODE.md','LICENSE-CONTENT.md','THIRD-PARTY-NOTICES.md','_data/production.json','_data/local_assets.json','Gemfile','Gemfile.lock','.gitignore','LICENSE','robots.txt','_plugins/site_publication.rb','_layouts/research.liquid','_layouts/research_article.liquid','_layouts/manifesto_text.liquid','_pages/essays-no-exemption.html','_layouts/research_cv.liquid','_includes/site/article-card.liquid','_includes/site/approved-document.liquid','_includes/site/research-index.liquid','_data/cv.yml','_data/documents.yml','_data/socials.yml','_data/research_sections.json','_data/publication_allowlist.json','assets/identity/research.css','assets/identity/preferences.js','assets/identity/mohnish-illustration.webp','assets/identity/professional_portrait_cutout.webp','_data/identity_assets.json','assets/research/migration.css','assets/research/presentation.css','bin/build-site.py','bin/check-publication-documents.rb'] + ['_pages/'+n+'.md' for n in PAGES]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def die(message):raise SystemExit(message)
def front(p):return {k:json.loads(v.strip()) for k,v in (line.split(':',1) for line in p.read_text().split('---',2)[1].strip().splitlines())}
def compute_source_manifest():
 approvals=json.loads((SOURCE/'_data/publication_allowlist.json').read_text())
 if not isinstance(approvals,list):die('Allowlist must be a list.')
 routes={front(p)['permalink']:p for p in SOURCE.glob('_research/**/*.md')}
 selected={};assets=set();by_route={}
 for a in approvals:
  route=a.get('article_url');p=routes.get(route)
  if route in by_route or a.get('local_candidate_approved') is not True or not a.get('owner_approval_record') or not p or sha(p)!=a.get('source_sha256'):die('Missing or invalid owner local-candidate authorization/hash.')
  if a.get('publication_approved') is not True or not str(a.get('owner_publication_approval_record','')).strip():die('Production requires explicit owner publication approval: '+route)
  by_route[route]=a;selected[route]=p
  for asset in a.get('assets',[]):
   n=asset.get('path','');q=SOURCE/n
   if not n.startswith('assets/research/') or '..' in Path(n).parts or not q.is_file() or q.is_symlink() or sha(q)!=asset.get('sha256'):die('Invalid approved associated asset.')
   assets.add(n)
 documents=[d for d in json.loads((SOURCE/'_data/documents.yml').read_text()) if d['article_url'] in selected]
 for d in documents:
  q=SOURCE/d['path'].lstrip('/')
  if d.get('local_candidate_approved') is not True or not (d.get('publication_approved') is True and str(d.get('owner_publication_approval_record','')).strip()) or not d.get('safety_reviewed') or not d.get('metadata_reviewed') or not re.fullmatch(r'/assets/documents/[a-z0-9][a-z0-9.-]*\.pdf',d['path']) or not q.is_file() or q.is_symlink() or sha(q)!=d['sha256']:die('Invalid reviewed PDF asset.')
 local=json.loads((SOURCE/'_data/local_assets.json').read_text())['resources']
 for item in local:
  p=SOURCE/item['path']
  if not item['path'].startswith('assets/third-party/') or '..' in p.parts or p.is_symlink() or sha(p)!=item['sha256']:die('Invalid local third-party asset.')
 tracked=set(FIXED+[item['path'] for item in local]+[d['path'].lstrip('/') for d in documents]+[str(p.relative_to(SOURCE)) for p in selected.values()]+list(assets)+['_config.yml','README.md','_data/article_cards.json','_data/illustrations.json','_data/publication_catalog.json','.github/workflows/pages.yml'])
 return {rel:sha(SOURCE/rel) for rel in sorted(tracked)}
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
 shutil.copy2(SOURCE/'README.md', target/'README.md')
 manifest={str(p.relative_to(target)):sha(p) for p in sorted(target.rglob('*')) if p.is_file()};(target/'_release_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 return manifest
def assemble_proposed_review(proposed_dir,review_source):
 proposed_dir=proposed_dir.resolve()
 if not proposed_dir.is_dir():die('Proposed overlay directory not found: '+str(proposed_dir))
 ignore_top={'.git','.bundle','vendor','_site','.jekyll-cache','Material','.work','_review','.build-profiles'}
 review_source.mkdir(parents=True,exist_ok=True)
 for item in SOURCE.iterdir():
  if item.name in ignore_top or item.name.startswith('_site-'):continue
  dst=review_source/item.name
  if item.is_dir():shutil.copytree(item,dst)
  elif item.is_file():shutil.copy2(item,dst)
 # Overlay proposed _research, assets/documents, assets/research, and merge _data JSON registries
 for sub in ['_research','assets/documents','assets/research']:
  src_sub=proposed_dir/sub
  if src_sub.is_dir():
   for f in src_sub.rglob('*'):
    if f.is_file():
     dst_f=review_source/sub/f.relative_to(src_sub);dst_f.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,dst_f)
 for dict_file in ['article_cards.json','publication_catalog.json','illustrations.json']:
  pf=proposed_dir/'_data'/dict_file
  if pf.is_file():
   base_d=json.loads((review_source/'_data'/dict_file).read_text())
   base_d.update(json.loads(pf.read_text()))
   (review_source/'_data'/dict_file).write_text(json.dumps(base_d,ensure_ascii=False,indent=2)+'\n')
 for list_file in ['documents.yml']:
  pf=proposed_dir/'_data'/list_file
  if pf.is_file():
   base_l=json.loads((review_source/'_data'/list_file).read_text())
   base_l.extend(json.loads(pf.read_text()))
   (review_source/'_data'/list_file).write_text(json.dumps(base_l,ensure_ascii=False,indent=2)+'\n')
p=argparse.ArgumentParser();p.add_argument('--mode',choices=['local-review','production']);p.add_argument('--origin');p.add_argument('--baseurl');p.add_argument('--test-origin',action='store_true');p.add_argument('--release-tree',type=Path);p.add_argument('--destination',type=Path);p.add_argument('--prepare-only',action='store_true');p.add_argument('--sync-source-manifest',action='store_true');p.add_argument('--with-proposed',type=Path);a=p.parse_args()
if a.sync_source_manifest:
 manifest=compute_source_manifest()
 (SOURCE/'_release_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
 print(json.dumps({'synced_manifest_files':len(manifest)}))
 if not a.mode:sys.exit(0)
if not a.mode or not a.destination:die('--mode and --destination are required unless running --sync-source-manifest alone.')
if a.with_proposed and a.mode!='local-review':die('Proposed unapproved content (--with-proposed) is strictly prohibited in production mode.')
if a.mode=='production' and a.baseurl is None:die('Production requires an explicit --baseurl (empty for root).')
base=(a.baseurl if a.baseurl is not None else '').rstrip('/')
if base and (not base.startswith('/') or not re.fullmatch(r'/[A-Za-z0-9_/-]+',base) or '..' in base):die('Invalid baseurl.')
origin=a.origin or ('http://127.0.0.1:4000' if a.mode=='local-review' else '')
u=urlsplit(origin)
if u.path not in ['', '/'] or u.query or u.fragment or u.username or u.password:die('Origin must be scheme plus host only.')
tmp_review_dir=None
try:
 if a.mode=='production':
  if u.scheme!='https' or not u.hostname or u.hostname in ['localhost','127.0.0.1']:die('Explicit HTTPS production origin required.')
  if u.hostname.endswith('.invalid') and not a.test_origin:die('Reserved origin requires explicit --test-origin.')
  if a.test_origin and (not u.hostname.endswith('.invalid') or os.getenv('GITHUB_ACTIONS')=='true'):die('Test mode is only for reserved .invalid local validation.')
  if not a.release_tree:die('Production requires a separate release tree.')
  source=a.release_tree.resolve();manifest=assemble(source,origin.rstrip('/'),base,a.test_origin);config=source/'_config.yml';mode='production'
 else:
  mode='local_review'
  if a.with_proposed:
   tmp_review_dir=Path(tempfile.mkdtemp(prefix='mohnish-review-'))
   source=tmp_review_dir/'source';assemble_proposed_review(a.with_proposed,source)
   config=tmp_review_dir/'review.yml'
  else:
   source=SOURCE;profile=SOURCE/'.build-profiles';profile.mkdir(exist_ok=True);config=profile/('review-'+hashlib.sha256((origin+base+str(a.destination)).encode()).hexdigest()[:12]+'.yml')
  config.write_text(json.dumps({'publication_mode':mode,'url':origin.rstrip('/'),'baseurl':base}))
 if a.prepare_only:sys.exit(0)
 destination=a.destination.resolve()
 if mode=='production' and destination.exists():die('Production output destination must be fresh; previous output is preserved.')
 if destination==source or destination==SOURCE or (mode=='production' and destination.is_relative_to(SOURCE)):die('Unsafe build destination.')
 env=os.environ.copy();env['JEKYLL_ENV']='production' if mode=='production' else 'development'
 env.setdefault('BUNDLE_GEMFILE', str(SOURCE/'Gemfile'))
 if (SOURCE/'vendor/bundle').is_dir():env.setdefault('BUNDLE_PATH', str(SOURCE/'vendor/bundle'))
 configs=str(source/'_config.yml') if mode=='production' else str(source/'_config.yml')+','+str(config)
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
  allow=json.loads((source/'_data/publication_allowlist.json').read_text())
  if not allow:
   for folder in ['essays','publications','investigative-research','intelligence-osint']:
    if any(p.name!='index.html' or p.parent!=destination/folder for p in (destination/folder).rglob('*.html')):die('Unexpected research output with empty allowlist.')
   if any((destination/'assets/research').glob('*.webp')):die('Unapproved research illustration in production output.')
 print(json.dumps({'mode':mode,'origin':origin,'baseurl':base,'source':str(source),'destination':str(destination)}))
finally:
 if tmp_review_dir and tmp_review_dir.exists():shutil.rmtree(tmp_review_dir,ignore_errors=True)
