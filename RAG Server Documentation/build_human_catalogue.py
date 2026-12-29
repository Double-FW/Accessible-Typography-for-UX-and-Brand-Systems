"""Reproduce a reviewed, source-located human catalogue; fail on source drift."""
import argparse, hashlib, json, re
from pathlib import Path
from urllib.parse import quote
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
CONFIG=HERE/'human_catalogue.json'
OUT=HERE/'Human_Readable_Catalogue.md'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def slug(s):return re.sub(r'[^\w\- ]','',s.lower()).replace(' ','-')
def anchors(text):
    seen={}; result={}
    in_fence=False
    for line in text.splitlines():
        if re.match(r'^\s*(```|~~~)',line):in_fence=not in_fence;continue
        if in_fence:continue
        m=re.match(r'^#{1,6} (.+?)\s*#*\s*$',line)
        if m:
            h=m.group(1);a=slug(h);i=seen.get(a,0);seen[a]=i+1
            result.setdefault(h,[]).append(a if i==0 else f'{a}-{i}')
    return result
def cell(s):return s.replace('|',r'\|').replace('\n',' ')
def link(path,heading,label):
    p=ROOT/path;assert p.is_file(),path
    frag=''
    if heading:
        aa=anchors(p.read_text(encoding='utf-8')).get(heading,[])
        assert len(aa)==1,(path,heading,aa);frag='#'+aa[0]
    return f'[{cell(label)}](../{quote(path,safe="/")}{frag})'
def render(c):
    for path,sha in c['source_sha256'].items():
        assert digest(ROOT/path)==sha,f'Review source drift: {path}'
    if 'inventory_glob' in c:
        assert {p.relative_to(ROOT).as_posix() for p in ROOT.glob(c['inventory_glob'])}==set(c['inventory_paths']),'Review changed guide inventory'
    rows=c['rows'];seen=set();groups=list(dict.fromkeys(r['group'] for r in rows))
    lines=['# '+c['title'],'',c['intro'],'',f'Coverage: {len(rows)} reviewed navigation entries; these are guide/section routes, not fabricated test IDs.','',
           '## Contents','']+['- ['+g+'](#'+slug(g)+')' for g in groups]+['']
    for g in groups:
        lines+=['## '+g,'','| Source locator | Intended use or outcome | Method, evidence or next route |','| --- | --- | --- |']
        for r in [x for x in rows if x['group']==g]:
            key=(r['path'],r.get('heading',''))
            assert key not in seen,key;seen.add(key)
            if r.get('id'):
                assert re.search(r'^guide_id:\s*["\']?'+re.escape(r['id'])+r'["\']?\s*$',(ROOT/r['path']).read_text(),re.M),r['id']
            name=(r['id']+' — ' if r.get('id') else '')+r['label']
            method=r['evidence']
            if r.get('evidence_heading'):
                method+='; '+link(r['path'],r['evidence_heading'],'Source method')
            lines.append('| '+link(r['path'],r.get('heading',''),name)+' | '+cell(r['description'])+' | '+cell(method)+' |')
        lines.append('')
    lines+=['## Maintenance','','This is a review-only derivative navigation aid. Canonical sources, original attribution, source identities, evidence and status retain their authority. It is outside the approved export and ingestion sources. A changed source requires editorial review of the affected rows and source digest before regeneration. Run this script with --check to verify source drift and generated content.','']
    return '\n'.join(lines)
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    c=json.loads(CONFIG.read_text(encoding='utf-8'));body=render(c)
    if args.check:
        assert OUT.read_text(encoding='utf-8')==body,'Catalogue does not match metadata'
        print(f'Checked {len(c["rows"])} catalogue entries and {len(c["source_sha256"])} source blobs')
    else:OUT.write_text(body,encoding='utf-8')
if __name__=='__main__':main()
