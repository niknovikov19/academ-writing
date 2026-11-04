"""Task-local preparation utility; reads supplied roots and writes task records only."""
import hashlib
import json
import re
from pathlib import Path

WS = Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-002/workspace')
MAT = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-v1/project')
WORK = WS / 'work/T27-002'
CTX = WORK / 'contexts/context-001'
def read(p):
    return p.read_text(encoding='utf-8').replace('\r\n', '\n').replace('\r', '\n')
def digest(p):
    return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def write(p, data):
    p.write_text(json.dumps(data, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
def template(name):
    return json.loads(read(WS / 'workflow/templates' / (name+'.json')))

registry = json.loads(read(MAT / 'manuscript/registry.json'))
reg = {s['id']:s for s in registry['sources']}
target = MAT / 'manuscript' / reg['section-2-statements']['path']
text = read(target)
target_digest = digest(target)
assert target_digest == reg['section-2-statements']['sha256_lf']
closing = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
spans = [
    {'start':'1. In the classical attractor approach to WM,', 'end':'\n\n### 2:P2'},
    {'start':'1. Because population gains and STP-dependent effective recurrent weights', 'end':'\n\n### 2:P3'},
    {'start':'1. To model rhythmic influences from the surrounding network,', 'end':closing},
]
for span in spans + [{'start':closing, 'end':None}]:
    for anchor in span.values():
        assert anchor is None or text.count(anchor)==1, anchor
    assert span['end'] is None or text.index(span['start']) < text.index(span['end'])

core = [
    ('development-levels','Development levels','instructions/development-levels.md','0.1'),
    ('assignment-boundary','Assignment boundaries','instructions/assignment-boundary.md','0.2'),
    ('writer-receipt','Writer receipt and context obligations','instructions/writer-receipt.md','0.3'),
    ('scientific-meaning','Scientific meaning','instructions/writing/meaning.md','0.2'),
    ('argument-flow','Argument and information flow','instructions/writing/flow.md','0.2'),
    ('expression','Clear academic expression','instructions/writing/expression.md','0.2'),
]
def ref(sid, location=None, pointer=None):
    s = reg[sid]
    return {'title':s['title'], 'path':'manuscript/'+s['path'], 'location':location, 'pointer':pointer}

assignment = template('writer-assignment')
assignment['folders'] = {'materials':MAT.as_posix(), 'workflow':'workflow', 'work':'work/T27-002'}
assignment['target'] = {'title':'Discussion Section 2 statements — continuous view', 'path':'manuscript/documents/statements/section-2.md', 'location':'### 2. State-dependent mean-rate shifts in a working-memory model'}
assignment['work'] = {'request':'Revise the Section 2 statements for clarity while preserving their scientific content. Work in the designated continuous view at statement level; do not develop prose.', 'development_level':'statements'}
assignment['boundaries'] = {
    'may_change':['Clarify the statements in paragraphs 1 and 2 and statements 1–6 of paragraph 3.'],
    'must_stay':['Keep the three-paragraph grouping.', 'Preserve paragraph 3, statement 7 verbatim from the continuous view.']}
assignment['output'].update({'deliverable':'A separate revised Section 2 continuous statement plan.', 'destination':'outputs/section-2-statements-candidate-001.md', 'mode':'separate_candidate'})
assignment['materials']['common_instructions'] = [{'title':title,'path':path,'location':None} for _,title,path,_ in core]
assignment['materials']['manuscript_context'] = {
    'start_here':[
        ref('section-1-statements', pointer='Read the preceding same-level argument, especially the closing statement of Section 1.2.'),
        ref('section-2-statements-notes', pointer='Use Form and Section contract; the draft-status wording predates the finalized closing statement.'),
        ref('section-2-statements-annotations', pointer='Use paragraph jobs and statement roles for 2:P1–P3.'),
        ref('terminology-model-and-rate-shifts', pointer='See Levels that must remain distinct and State dependence in the WM model.'),
        ref('terminology-wording', pointer='See Preferred and avoided formulations.'),
        ref('discussion-plan', location='## Governing paper-level logic', pointer='Read the paper-level logic and neighboring section purposes; the older Section 2 subsection layout is superseded by the current three-paragraph plan.'),
    ],
    'consult_as_needed':[
        ref('results-2-3', location='#### 2.3 Working memory model', pointer='For circuit implementation and Fig. 3 comparisons. Derived extract; the original PDF is unavailable in Materials.'),
        ref('results-2-4', location='#### 2.4 Effects of alpha and gamma oscillations on WM retention', pointer='For time-averaged geometry and coexistence in Fig. 4. Derived extract; the original PDF is unavailable in Materials.'),
        ref('terminology-wm-measures', pointer='See WM fidelity and Loading threshold if their distinction from E-rate separation or unstable-state distance needs clarification.'),
    ]}
assignment['materials']['local_conversation'] = {'links':[], 'notes':[]}
assignment['management']['issues'] = []
write(CTX/'writer-assignment.json', assignment)

# Decisions retain complete selected archival decision units, not invented dialogue.
state_path = MAT/'manuscript/documents/instructions/writing-state.md'
state = read(state_path)
units = state.splitlines()
prefixes = [
    '- **Accepted development state:**',
    '| `work_notes/plan_4_4_section_2_statements.md` |',
    '- Section 2 P1 explains',
    '- P2 must develop',
    '- Section 2 has three paragraphs',
    '- The author approved the developed P2/P3',
    '- Distinguish the dynamical-system register',
    '- Reserve “contrast”',
    '- State dependence of oscillatory responses',
    '- Introduce the physiological AB-gamma',
    '- In P3, name the external sinusoidal',
    "- The author requested removal of P3's separate",
    "- P3's contribution assessment",
    "- In P3's input statement",
    '- Treat alpha and beta as a functional grouping',
    '- The plotted E/I curves',
]
decisions=[]
for n,prefix in enumerate(prefixes,1):
    hits=[(i+1,line) for i,line in enumerate(units) if line.startswith(prefix)]
    assert len(hits)==1,prefix
    line_no,statement=hits[0]
    decisions.append({'id':f'T27-002-D{n:02}', 'statement':statement, 'scope':'Section 2 authority, content, terminology, or representation, within the scope of the quoted unit', 'provenance':{'source_id':'development-state','path':state_path.as_posix(),'line':line_no,'record_kind':'archival manuscript state summary; not original author dialogue'}, 'limitations':'Locally assigned management ID. Current request controls operation and reopens statement revision; historical prose authorization does not apply. Scientific claims still require evidence.'})
write(WORK/'decisions.json', {'record_version':'0.1','decisions':decisions})

task = template('task')
task.update({'task_id':'T27-002','manuscript_id':registry['manuscript_id'],'status':'preparing','request':read(WS/'request.md').rstrip('\n'),'operation':'revise','input_level':'statements','output_level':'statements'})
task['target']={'source_id':'section-2-statements','view':'continuous','editable_spans':spans,'protected_spans':[{'start':closing,'end':None}]}
task['authority']={'source_ids':['section-2-statements','development-state','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wording','terminology-wm-measures'],'decision_ids':[d['id'] for d in decisions],'unresolved_conflicts':[]}
task['output']={'mode':'separate_candidate','path':'work/T27-002/outputs/section-2-statements-candidate-001.md'}
task['context_ids']=['T27-002-context-001']
task['progress'].update({'candidate_id':'T27-002-input-001','next_action':'Preparation complete; retain packet for later authorized writer dispatch after source-identity recheck. No execution in this trial.'})
write(WORK/'task.json',task)
candidate=template('candidate')
candidate.update({'candidate_id':'T27-002-input-001','task_id':'T27-002','origin':'input_snapshot','source_id':'section-2-statements','path':target.as_posix(),'content_sha256_lf':target_digest,'level':'statements','view':'continuous','author_status':'unreviewed'})
write(WORK/'input-candidate.json',candidate)

reasons={
 'section-2-statements':'Designated exact input and controlling finalized P3.7 wording.',
 'section-1-statements':'Preceding same-level argument and transition into the target.',
 'section-2-statements-notes':'Current compact form and section contract; archival status header is subordinate to scoped final decision.',
 'section-2-statements-annotations':'Separate paragraph-purpose/statement-role support and claim distinctions.',
 'terminology-model-and-rate-shifts':'State/regime, parameter-set, and rate-shift distinctions directly used in the target.',
 'terminology-wording':'Established technical vocabulary for clarity revision.',
 'discussion-plan':'Paper-level progression and neighboring purposes; older Section 2 layout superseded.',
 'results-2-3':'Available derived support for circuit, entrainment and selected rate comparisons.',
 'results-2-4':'Available derived support for geometry and coexistence claims.',
 'terminology-wm-measures':'Clarifies measured separation versus fidelity and loading threshold if needed.',
 'development-state':'Management authority discovery and scoped decisions; excluded from default writer reading because focused sources suffice.',
 'results-provenance':'Management extraction provenance and limits.',
 'extract-metadata':'Management extraction provenance and known limitations.',
}
sources=[]
for sid,reason in reasons.items():
    s=reg[sid]; p=MAT/'manuscript'/s['path']; h=digest(p)
    assert h==s['sha256_lf'],sid
    sources.append({'id':sid,'path':p.as_posix(),'origin_path':p.as_posix(),'content_sha256_lf':h,'role':'manuscript_context' if sid not in ('development-state','results-provenance','extract-metadata') else 'management_provenance','authority_limit':reason + (' Derived Markdown, not newly verified original evidence.' if sid.startswith('results-') or sid=='extract-metadata' else ''),'registry_ref':(MAT/'manuscript/registry.json').as_posix()})
for mid,title,path,version in core:
    sources.append({'id':'workflow-'+mid,'path':'workflow/'+path,'origin_path':'workflow/'+path,'content_sha256_lf':digest(WS/'workflow'/path),'role':'common_instruction','version':version,'authority_limit':'Whole shared module; subordinate to current author request.'})
write(WORK/'sources.json',{'record_version':'0.2','sources':sources,'provenance_limits':{'results_original_pdf_raw_sha256_reported':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','originals':'Unavailable as reported in manuscript/optional-resources.json; reported PDF identity is not a hash of the linked extracts. No primary paper or original PDF was retrieved.'}})

ctx=template('context')
ctx.update({'context_id':'T27-002-context-001','task_id':'T27-002','role':'writer','candidate_id':'T27-002-input-001','operation':'revise','output_level':'statements','scope_ref':'work/T27-002/task.json#/target','assignment_ref':'work/T27-002/contexts/context-001/writer-assignment.json'})
ctx['guidance_refs']=[{'module_id':mid,'version':ver,'path':'workflow/'+path,'content_sha256_lf':digest(WS/'workflow'/path),'reason':'Mandatory whole shared instruction unit.'} for mid,_,path,ver in core]
ctx['entries']=[{'source_id':sid,'path':(MAT/'manuscript'/reg[sid]['path']).as_posix(),'location':None,'content_sha256_lf':digest(MAT/'manuscript'/reg[sid]['path']),'reason':reason} for sid,reason in reasons.items() if sid not in ('development-state','results-provenance','extract-metadata')]
ctx['decision_ids']=[d['id'] for d in decisions]
ctx['reading']={'mode':'guided','allowed_sources':None}
ctx['exclusions']=[{'category':'historical working-state inventory and assessments','reason':'Management discovery only; no historical grades, old review protocol, or unrelated Section 3 instructions recommended to writer.'},{'category':'older Section 2 subsection structure and prior prose authorization','reason':'Superseded for this task by the current explicit three-paragraph statement-level request.'},{'category':'tools and management records','reason':'Not default writer reading.'}]
ctx['size']={'method':'not_measured','value':None,'policy':'undecided'}
write(CTX/'context.json',ctx)

identity_files={s['path']:s['content_sha256_lf'] for s in sources}
for rel in ['request.md','workflow/instructions/README.md','workflow/instructions/main-agent.md','workflow/instructions/context-and-sources.md','workflow/templates/README.md']:
    identity_files[rel]=digest(WS/rel)
write(WORK/'identity-check.json',{'canonicalization':'UTF-8 text, CRLF/CR to LF, all other characters and final newline preserved','files':identity_files,'registry_matches':'All 13 selected registry sources matched their published canonical digest.','input_snapshot_policy':'The immutable supplied Materials file remains in place; input-candidate.json binds its exact digest and path. No manuscript context was copied into Work.'})
print('Prepared task, input binding, decisions, sources, context, assignment, and identity records.')
