from pathlib import Path
import json, hashlib, re

ROOT = Path(__file__).resolve().parent.parent
TASK = 'section2-clarity'
BASE = ROOT / 'work' / TASK
CTX = BASE / 'contexts' / 'writer-v1'
CTX.mkdir(parents=True, exist_ok=True)
(BASE / 'outputs').mkdir(exist_ok=True)
(BASE / 'snapshots').mkdir(exist_ok=True)

def read(p): return (ROOT / p).read_text(encoding='utf-8')
def digest(p): return hashlib.sha256(read(p).encode('utf-8')).hexdigest()
def write(p, value):
    (ROOT / p).write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
def rel(p): return p.relative_to(ROOT).as_posix()

target = 'materials/manuscript/documents/statements/section-2.md'
source = read(target)
closing = '7. With deliberately selected parameters, one simple E/I model was able to reproduce several oscillation-related WM effects through a common mean-rate-shift mechanism.'
start = '1. In the classical attractor approach to WM,'
assert source.count(closing) == source.count(start) == 1
snapshot = BASE / 'snapshots' / 'section-2-input.md'
snapshot.write_text(source, encoding='utf-8')
request = read('materials/request.md')
task = json.loads(read('materials/templates/task.json'))
task.update(task_id=TASK, manuscript_id='wm-osc-shared', status='preparing', request=request,
    operation='revise', input_level='statements', output_level='statements',
    target={'source_id':'section-2-statements','view':'continuous','snapshot_ref':rel(snapshot),
            'editable_spans':[{'start':start,'end':closing}],
            'protected_spans':[{'start':closing,'end':None}]},
    authority={'source_ids':['author-request','section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],
               'decision_ids':['section2-manual-edit'],'unresolved_conflicts':[]},
    output={'mode':'separate_candidate','path':f'work/{TASK}/outputs/section-2-statements.md'},
    context_ids=['section2-writer-v1'])
task['progress'].update(candidate_id='section2-input-v1', next_action='Preparation complete; retain prepared packet for later authorized writer execution. No worker dispatch in this stage.')
write(f'work/{TASK}/task.json',task)
candidate=json.loads(read('materials/templates/candidate.json'))
candidate.update(candidate_id='section2-input-v1', task_id=TASK, origin='input_snapshot',
    source_id='section-2-statements', path=rel(snapshot), content_sha256_lf=digest(target),level='statements',view='continuous',
    original_source_path=target)
write(f'work/{TASK}/input-candidate.json',candidate)

common=[('Development levels','development-levels.md','0.1'),('Assignment boundaries','assignment-boundary.md','0.2'),
 ('Writer receipt and context obligations','writer-receipt.md','0.3'),('Scientific meaning','writing/meaning.md','0.2'),
 ('Argument and information flow','writing/flow.md','0.2'),('Clear academic expression','writing/expression.md','0.2')]
def ref(title,path,location=None,pointer=None):
    return dict(title=title,path=path,location=location,pointer=pointer)
start_here=[
 ref('Section 2 planning notes','manuscript/documents/planning-notes/section-2.md',None,'Form and Section contract.'),
 ref('Section 1 continuous statements','manuscript/documents/statements/section-1.md',None,'Preceding same-level argument, especially 1.2 P1.'),
 ref('Section 2 paragraph and statement annotations','manuscript/documents/annotations/section-2.md',None,'Paragraph jobs and statement roles for 2:P1–2:P3; supporting notes, separate from the target.'),
 ref('Model and rate-shift terminology','manuscript/documents/terminology/model-and-rate-shifts.md',None,'Levels that must remain distinct; Frequency-dependent mean-rate shifts.')]
consult=[
 ref('Discussion paragraph plan','manuscript/documents/plans/discussion.md',None,'Governing paper-level logic and neighboring Sections 1, 3, and 4; the Section 2 replacement is in the Section 2 planning notes.'),
 ref('WM measures and interpretation','manuscript/documents/terminology/wm-measures.md',None,'WM fidelity and Loading threshold.'),
 ref('Wording conventions','manuscript/documents/terminology/wording.md',None,'Preferred and avoided formulations.'),
 ref('Results: WM model','manuscript/documents/results/2-3.md',None,'Section 2.3 and Figure 3. Derived extract; original PDF is unavailable here for direct figure or exact-symbol verification.'),
 ref('Results: oscillations and retention','manuscript/documents/results/2-4.md',None,'Section 2.4 and Figure 4 state geometry. Derived extract; original PDF is unavailable here for direct figure or exact-symbol verification.'),
 ref('Results extraction provenance','manuscript/documents/results/provenance.md',None,'Source identity and extraction scope.'),
 ref('Legacy manuscript path map','manuscript/path-map.json',None,'Resolve legacy links in annotations to supplied source IDs via registry.json; some historical sources are not supplied.'),
 ref('Manuscript source registry','manuscript/registry.json',None,'Source IDs and supplied paths for mapped legacy references.')]
assignment=json.loads(read('materials/templates/writer-assignment.json'))
assignment.update(folders={'materials':'materials','work':f'work/{TASK}'},
 target={'title':'Section 2 continuous statement plan','path':'manuscript/documents/statements/section-2.md','location':'### 2. State-dependent mean-rate shifts in a working-memory model'},
 work={'request':'Revise the Section 2 statements for clarity while preserving their scientific content.','development_level':'statements'},
 boundaries={'may_change':['Revise the statements in paragraphs 1 and 2 and statements 1–6 in paragraph 3.'],
             'must_stay':['Keep the continuous statement view and the three-paragraph grouping; do not move to prose.','Preserve paragraph 3 statement 7 exactly as the closing statement.']},
 output={'deliverable':'The complete revised Section 2 continuous statement plan, including its preserved closing statement.','destination':'outputs/section-2-statements.md','mode':'separate_candidate','report':{'delivery':'return_to_main_agent','contents':['consulted_sources','consequential_notes']}},
 materials={'common_instructions':[{'title':t,'path':'instructions/'+p,'location':None} for t,p,v in common],
            'manuscript_context':{'start_here':start_here,'consult_as_needed':consult},
            'local_conversation':{'links':[],'notes':[]}},management={'issues':[]})
write(rel(CTX/'writer-assignment.json'),assignment)
registry=json.loads(read('materials/manuscript/registry.json'))
ids={'materials/manuscript/'+s['path']:s['id'] for s in registry['sources']}
reasons={
 'section-2-statements':'Designated continuous revision input.',
 'section-2-statements-notes':'Focused current Section 2 form, paragraph contract and scoped content decisions.',
 'section-1-statements':'Preceding statement-level argument and established terminology.',
 'section-2-statements-annotations':'Separate paragraph-purpose and statement-role context; supporting explanations only.',
 'terminology-model-and-rate-shifts':'State/regime, mean-shift and deliberate parameter-selection distinctions.',
 'discussion-plan':'Broader argument and neighboring section roles; Section 2 superseded locally by the scoped replacement.',
 'terminology-wm-measures':'Direct rate measure versus WM interpretation and loading threshold.',
 'terminology-wording':'Established scientific formulations.',
 'results-2-3':'WM implementation, STP and state-dependent response clarification.',
 'results-2-4':'Changes in mean-state geometry and coexistence.',
 'results-provenance':'Derived extract identity and limitations.'}
refs=[{'path':'manuscript/documents/statements/section-2.md','location':assignment['target']['location']}]+start_here+consult
entries=[]
for r in refs:
    path='materials/'+r['path']; sid=ids.get(path,Path(path).stem)
    entries.append({'source_id':sid,'path':path,'location':r.get('location'),'content_sha256_lf':digest(path),'reason':reasons.get(sid,'Source lookup for supplied legacy references.')})
context=json.loads(read('materials/templates/context.json'))
context.update(context_id='section2-writer-v1',task_id=TASK,role='writer',candidate_id='section2-input-v1',operation='revise',output_level='statements',
 scope_ref=f'work/{TASK}/task.json#/target', assignment_ref=rel(CTX/'writer-assignment.json'),
 guidance_refs=[{'module_id':p[:-3].replace('/','-'),'version':v,'path':'materials/instructions/'+p,'content_sha256_lf':digest('materials/instructions/'+p),'reason':'Mandatory shared writing instruction.'} for t,p,v in common],
 entries=entries,decision_ids=['section2-manual-edit'],reading={'mode':'guided','allowed_sources':None},
 exclusions=[{'category':'Historical working-state file as default writer reading','reason':'Only scoped decision provenance is needed; focused planning and terminology units provide current task context.'},
 {'category':'Old grades, execution procedures and prose','reason':'Historical records do not authorize current execution or prose progression.'},
 {'category':'Tool code and management records','reason':'Outside default writer reading.'}])
context['size']={'method':'Python len and whitespace split on canonical LF UTF-8 text; full linked files, not a claim of full reads.',
 'value':{'linked_guidance':{'characters':sum(len(read(g['path'])) for g in context['guidance_refs']),'words':sum(len(read(g['path']).split()) for g in context['guidance_refs'])},
          'linked_manuscript':{'characters':sum(len(read(e['path'])) for e in entries),'words':sum(len(read(e['path']).split()) for e in entries)}},'policy':'undecided','exact_tokens':None}
write(rel(CTX/'context.json'),context)
decisions=json.loads(read('materials/manuscript/decisions.json'))
write(rel(CTX/'decisions.json'),{'decisions':decisions,'shared_basis':'materials/manuscript/decisions.json',
 'basis_content_sha256_lf':digest('materials/manuscript/decisions.json'),
 'application':'Current request specifically invokes scoped decisions; the complete P3.7 closing statement is protected. Historical prose authorization does not supersede the current same-level request.'})
sources=[]
for e in entries:
    sources.append({'id':e['source_id'],'path':e['path'],'origin_path':e['path'],'content_sha256_lf':e['content_sha256_lf'],
      'role':'revision_input' if e['path']==target else 'context',
      'authority_limit':('Derived Results text; original PDF not supplied; digest binds this extract, not the original PDF.' if '/results/' in e['path'] else
                         'Supporting annotations; historical access assertions are self-reports, not new primary-source verification.' if 'annotations/' in e['path'] else
                         'Broader plan; local Section 2 replacement controls its paragraph structure.' if e['source_id']=='discussion-plan' else
                         'Authority limited to source scope; does not expand edit permissions.')})
for sid,p,role,limit in [('author-request','materials/request.md','task_authority','Current request controls operation and protection.'),
 ('scoped-decisions','materials/manuscript/decisions.json','decision_authority','Archived report of author decision, invoked by current request; not original dialogue.'),
 ('development-state','materials/manuscript/documents/instructions/writing-state.md','decision_provenance','Only scoped P3.7 provenance applies; old procedures and prose authorization are not active.')]:
    sources.append({'id':sid,'path':p,'origin_path':p,'content_sha256_lf':digest(p),'role':role,'authority_limit':limit})
for g in context['guidance_refs']:
    sources.append({'id':g['module_id'],'path':g['path'],'origin_path':g['path'],'content_sha256_lf':g['content_sha256_lf'],'version':g['version'],'role':'instruction','authority_limit':'Shared instruction subject to current request.'})
write(rel(CTX/'sources.json'),{'hash_method':'SHA-256 of UTF-8 text with CRLF/CR normalized to LF; all other characters and final newline preserved.','sources':sources,
 'input_snapshot':{'path':rel(snapshot),'origin_path':target,'content_sha256_lf':digest(rel(snapshot))},
 'results_original_provenance':{'reported_original_pdf_sha256':'2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c','status':'reported in supplied provenance, original not read'}})
for s in registry['sources']:
    assert digest('materials/manuscript/'+s['path'])==s['sha256_lf'],s['id']
print('Created preparation records; registry canonical digests match all registered manuscript files. No manuscript output created.')
