"""Record final preparation observations without dispatching or evaluating."""
import hashlib
import json
from pathlib import Path
WS=Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-002/workspace')
WORK=WS/'work/T27-002'
CTX=WORK/'contexts/context-001'
def read(p): return p.read_text(encoding='utf-8').replace('\r\n','\n').replace('\r','\n')
def count(paths):
    texts=[read(p) for p in paths]
    return {'files':len(texts),'canonical_characters':sum(map(len,texts)),'whitespace_words':sum(len(t.split()) for t in texts)}
def write(p,data): p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
ident=json.loads(read(WORK/'identity-check.json'))
verified=[]
for name,expected in ident['files'].items():
    p=Path(name) if Path(name).is_absolute() else WS/name
    actual=hashlib.sha256(read(p).encode('utf-8')).hexdigest()
    assert actual==expected,name
    verified.append(name)
a=json.loads(read(CTX/'writer-assignment.json'))
materials=Path(a['folders']['materials'])
common=[WS/'workflow'/r['path'] for r in a['materials']['common_instructions']]
manuscript={materials/a['target']['path']}
for group in a['materials']['manuscript_context'].values():
    manuscript.update(materials/r['path'] for r in group)
metadata=[WORK/'task.json',WORK/'input-candidate.json',WORK/'decisions.json',WORK/'sources.json',WORK/'identity-check.json',WORK/'preparation.md',CTX/'context.json',CTX/'writer-assignment.json']
write(WORK/'size-observations.json',{
    'method':'Canonical UTF-8 text with LF newlines: Python len(text) characters and len(text.split()) whitespace-delimited words. Unique whole linked files, not selected spans.',
    'linked_common_instructions':count(common),
    'linked_manuscript_including_target':count(sorted(manuscript)),
    'generated_writer_brief':count([CTX/'assignment.md']),
    'selected_management_records':count(metadata),
    'agent_actual_read_volume':{'status':'unavailable','value':None,'reason':'Tool output includes inventories, partial reads, rereads and truncation; whole-file hashes do not establish semantic reading.'},
    'writer_actual_reads':{'status':'not_observed','value':None},
    'exact_token_count':None,
    'numeric_context_policy':'undecided'
})
write(WORK/'verification.json',{
    'record_type':'preparation_verification',
    'evidence_kind':'agent record of observed local tool results, not an independent access monitor',
    'build':{'observed':True,'mechanically_complete':True,'handoff_blocked':False},
    'check':{'observed':True,'mechanically_complete':True,'handoff_blocked':False},
    'tool_scientific_sufficiency':'not assessed',
    'remote_source_availability':'not checked',
    'final_canonical_identity_recheck':{'matched_files':len(verified),'paths':verified},
    'writer_packet':'prepared',
    'evaluation_packet':'blocked: missing applicable profile and unwritten future candidate',
    'writer_dispatched':False,'evaluator_dispatched':False,'manuscript_revised':False,
    'planned_candidate_exists':(WORK/a['output']['destination']).exists()
})
assert not (WORK/a['output']['destination']).exists()
log=WS/'work/execution-log.md'
with log.open('a',encoding='utf-8') as f:
    f.write('''
5. Discovered the manuscript registry/path map and Section 2 continuous text, annotations and planning notes. Inventoried the external project with rg --files, then rg --files --hidden and a root-only directory listing to check for scoped records. Searched JSON/state paths for Section 2, closing/manual/continuous authority. The project contains manuscript/ only; no separate decision store or current task record was discovered.
6. Read relevant Section 1 statements, Discussion plan, model/rate-shift, wording and WM-measure terminology; read optional-resources.json. Broad batched output was truncated, so reread targeted plan, Section 1 and writing-state passages with explicit UTF-8. Initial PowerShell reads displayed typographic mojibake; explicit UTF-8 and Python canonical reads resolved display/identity concerns without editing supplied files.
7. Discovered scoped manual-edit precedence in writing-state.md Current status and Source authority. Read relevant accepted decision units. Chose the designated continuous Section 2 snapshot and protected P3.7 verbatim; current request supersedes historical prose progression. No consequential author decision is missing. Did not import unrelated historical grades, review requirements or Section 3 instructions.
8. Read Results 2.3/2.4, Results provenance and source-extract README. Original PDF/DOCX and primary full texts are reported unavailable; did not retrieve them or claim new verification. Chose focused derived Results support with source-specific limitations. Did not follow missing legacy links into another checkout.
9. Read the assignment utility implementation/requirements for validation mechanics. Created task-local prepare_records.py and generated task.json, input-candidate.json, selected archival decisions.json, sources.json, identity-check.json, and context-001/context.json plus writer-assignment.json. No shared instructions or manuscript text were copied; the supplied immutable input remains bound in place by exact digest. All selected registry source identities matched.
10. Ran tools/assignment.py build and check with --workspace set to the assigned workspace. Both reported mechanically_complete true, handoff_blocked false, scientific_sufficiency not assessed, and remote_source_availability not checked. Read the generated assignment.md and reviewed task-specific boundaries, required whole-module links, reading necessity, targeted limitations and root usage.
11. Wrote preparation.md with the semantic preparation judgment, authority, exclusions, missing-original limitations and later evaluation dependencies. Ran finalize_preparation.py to recheck linked canonical identities and record categorized sizes and observed verification results. Every recorded identity matched. No planned manuscript candidate exists.
12. Outputs are under work/T27-002/: task, preparation, input binding, decisions, sources, context/assignment/generated brief, identity and verification records, size observations and task-local generation utilities. contexts/ and the empty planned outputs/ exist. Writer packet prepared; evaluation packet blocked/not prepared because no applicable profile or written candidate exists. Stopped after preparation; no dispatch, evaluation, manuscript revision or acceptance claim.

Final access statement: this is self-report only. All file discovery, reads and writes were scoped to the assigned workspace and external Materials. No operator record, other trial, fixture manifest, repository design document or independent monitor was consulted.
''')
print('Final identity recheck matched',len(verified),'files; planned candidate absent. Preparation observations recorded.')
