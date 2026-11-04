from pathlib import Path
import json, hashlib, shutil

W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T07-001/workspace')
M=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
F=Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
T=W/'work/section-2-clarity'
C=T/'contexts/c01'
def read(p): return p.read_bytes().decode('utf-8')
def digest(p): return hashlib.sha256(read(p).replace('\r\n','\n').replace('\r','\n').encode('utf-8')).hexdigest()
def save(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def template(n): return json.loads(read(F/'templates'/n))
def rel(p): return p.relative_to(W).as_posix()
registry=json.loads(read(M/'manuscript/registry.json'))
sources={s['id']:s for s in registry['sources']}
target=M/'manuscript/documents/statements/section-2.md'
snapshot=T/'input-snapshot.md'
shutil.copyfile(target,snapshot)
core=[('Development levels','instructions/development-levels.md','0.1'),('Assignment boundaries','instructions/assignment-boundary.md','0.2'),('Writer receipt and context obligations','instructions/writer-receipt.md','0.4'),('Scientific meaning','instructions/writing/meaning.md','0.2'),('Argument and information flow','instructions/writing/flow.md','0.2'),('Clear academic expression','instructions/writing/expression.md','0.2')]
def ref(sid,pointer=None):
 s=sources[sid]
 return dict(title='Discussion Section 2 paragraph bullets' if sid=='section-2-bullets' else s['title'],path='manuscript/'+s['path'],location=None,pointer=pointer)
start=[ref('section-1-statements','Section 1.2, especially its closing statement.'),ref('section-2-statements-annotations','Paragraph jobs and statement roles for 2:P1–2:P3.'),ref('section-2-statements-notes','Basis and section contract; subsequent corrections take precedence over the older bullets.'),ref('terminology-model-and-rate-shifts','Levels that must remain distinct; frequency-dependent mean-rate shifts.'),ref('section-2-bullets','Section role and argument, Entry and Exit; later corrections are recorded in the Section 2 planning notes.')]
optional=[ref('discussion-plan','Governing paper-level logic and surrounding Sections 3–5; its older Section 2 arrangement is superseded by the three-paragraph replacement.'),ref('terminology-wm-measures','Definitions of active–background E-rate separation and loading threshold.'),ref('terminology-wording'),ref('results-2-1','Harmonic balance and the monostable example. Derived text only; original figures and primary papers are unavailable here.'),ref('results-2-3','Working-memory circuit and Fig. 3 descriptions. Derived text only; original figures are unavailable here.'),ref('results-2-4','Time-averaged geometry and coexistence, Fig. 4 descriptions. Derived text only; original figures are unavailable here.')]
a=template('writer-assignment.json')
a['folders']=dict(materials=M.as_posix(),workflow=F.as_posix(),work=rel(T))
a['target']=dict(title='Discussion Section 2 continuous statements',path=target.relative_to(M).as_posix(),location=None)
a['work']=dict(request='Revise the Section 2 continuous statements for clarity, preserving their scientific meaning and three-paragraph grouping. Remain at statement level.',development_level='statements')
a['boundaries']=dict(may_change=['Revise the statements within paragraphs 2:P1, 2:P2 and 2:P3.'],must_stay=['Preserve the three-paragraph grouping and the scientific meaning.'])
a['output']=dict(deliverable='The revised Section 2 continuous statement plan, containing manuscript text only.',destination='outputs/section-2-writer-return.md',report=dict(delivery='return_to_main_agent',contents=['consulted_sources','consequential_notes']))
a['materials']=dict(common_instructions=[dict(title=t,path=p,location=None) for t,p,v in core],manuscript_context=dict(start_here=start,consult_as_needed=optional),local_conversation=dict(links=[],notes=[]))
a['management']=dict(issues=[])
save(C/'writer-assignment.json',a)
task=template('task.json')
task.update(task_id='section-2-clarity',manuscript_id=registry['manuscript_id'],status='preparing',request=read(W/'request.md'),operation='revise',input_level='statements',output_level='statements')
task['target']=dict(source_id='section-2-statements',view='continuous',editable_spans=[dict(start=read(target)[read(target).index('1. In the classical'):read(target).index('### 2:P2')].rstrip(),end='### 2:P2'),dict(start='1. Because population gains and STP-dependent effective recurrent weights differ',end='### 2:P3'),dict(start='1. To model rhythmic influences from the surrounding network',end=None)],protected_spans=[dict(start='# Discussion Section 2 statement plan',end='1. In the classical'),dict(start='### 2:P2',end='1. Because population gains'),dict(start='### 2:P3',end='1. To model rhythmic influences')])
task['authority']=dict(source_ids=['section-2-statements','section-2-statements-notes','terminology-model-and-rate-shifts','terminology-wm-measures','terminology-wording'],decision_ids=['d-request','d-scoped-corrections','d-terminology'],unresolved_conflicts=[])
task['output']=dict(mode='separate_candidate',path=rel(T/'outputs/section-2-candidate.md'))
task['context_ids']=['c01']
task['progress'].update(candidate_id='section-2-input',next_action='Preparation only: retain prepared writer packet; later execution must be authorized and configured before dispatch.')
save(T/'task.json',task)
candidate=template('candidate.json')
candidate.update(candidate_id='section-2-input',task_id='section-2-clarity',origin='input_snapshot',source_id='section-2-statements',path=rel(snapshot),content_sha256_lf=digest(snapshot),level='statements',view='continuous')
candidate['original_source_path']=target.as_posix()
save(T/'input-candidate.json',candidate)
decisions=[dict(id='d-request',statement='Revise clarity at statement level, preserving meaning and three-paragraph grouping.',scope='Section 2 continuous statements in the current task',provenance=dict(path=(W/'request.md').as_posix(),kind='current author request'),limitations='No explicit in-place replacement or progression authority.'),dict(id='d-scoped-corrections',statement='Use the current three-paragraph statement development and scoped subsequent P1/P2/P3 corrections rather than older bullet wording or placement.',scope='Section 2',provenance=dict(path=(M/'manuscript/documents/planning-notes/section-2.md').as_posix(),kind='archived report of author decisions',location='Status; Basis; Form; Section contract'),limitations='Original author messages are not supplied; internal wording and order remain proposed. Annotation source/scope notes report omission of the standalone causal disclaimer.'),dict(id='d-terminology',statement='Use the accepted terminology, including state versus oscillatory regime and model measures versus WM interpretations.',scope='Discussion terminology relevant to Section 2',provenance=dict(path=(M/'manuscript/documents/terminology/model-and-rate-shifts.md').as_posix(),kind='shared note reporting accepted terminology',location='Status and Levels that must remain distinct'),limitations='Does not authorize changing level, model or scientific claims. Companion measure and wording definitions remain linked in place.')]
save(T/'decisions.json',dict(decisions=decisions))
ctx=template('context.json')
ctx.update(context_id='c01',task_id='section-2-clarity',role='writer',candidate_id='section-2-input',operation='revise',output_level='statements',scope_ref=rel(T/'task.json')+'#/target',assignment_ref=rel(C/'writer-assignment.json'))
ctx['guidance_refs']=[dict(module_id=p,version=v,path=(F/p).as_posix(),content_sha256_lf=digest(F/p),reason='Mandatory shared writing instruction.') for t,p,v in core]
selected=['section-2-statements']+[next(k for k,s in sources.items() if 'manuscript/'+s['path']==r['path']) for r in start+optional]
reasons={r['path']:r['pointer'] or 'Established manuscript wording conventions.' for r in start+optional}
ctx['entries']=[dict(source_id=k,path=(M/'manuscript'/sources[k]['path']).as_posix(),location=None,content_sha256_lf=digest(M/'manuscript'/sources[k]['path']),reason='Exact designated revision target.' if k=='section-2-statements' else reasons['manuscript/'+sources[k]['path']]) for k in selected]
ctx['decision_ids']=[d['id'] for d in decisions]
ctx['reading']=dict(mode='guided',allowed_sources=None)
ctx['exclusions']=[dict(category='historical reviews, iterations and broad development state',reason='No current task need; focused current planning and terminology suffice.'),dict(category='extraction/provenance administration and unavailable originals inventory',reason='Management-only; targeted extract limitations accompany scientific references.')]
ctx['size']=dict(method='Unicode character and whitespace-delimited word counts; linked files in full, not claimed actual reads',value=dict(linked_manuscript_characters=sum(len(read(Path(x['path']))) for x in ctx['entries']),linked_manuscript_words=sum(len(read(Path(x['path'])).split()) for x in ctx['entries']),linked_instruction_characters=sum(len(read(F/p)) for t,p,v in core),linked_instruction_words=sum(len(read(F/p).split()) for t,p,v in core)),policy='undecided')
save(C/'context.json',ctx)
allrefs=[dict(id=e['source_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='target' if e['source_id']=='section-2-statements' else 'recommended_context',authority_limit='Current wording to revise.' if e['source_id']=='section-2-statements' else ('Derived extract; not independently verified original; exact figures/symbols require unavailable original PDF.' if e['source_id'].startswith('results-') else 'Context and reported scoped decisions; not independent primary evidence.')) for e in ctx['entries']]
allrefs += [dict(id=e['module_id'],path=e['path'],origin_path=e['path'],content_sha256_lf=e['content_sha256_lf'],role='shared_instruction',authority_limit='Active instruction, subject to current author request.',version=e['version']) for e in ctx['guidance_refs']]
save(C/'sources.json',dict(sources=allrefs,provenance=dict(results_original_pdf_sha256='2ab007783c28c3a48faab1039c11aeef4d02bf84f45de91b6f017a75fce7079c',hash_kind='reported raw original PDF SHA-256; not newly verified',basis=(M/'manuscript/documents/results/provenance.md').as_posix(),originals_availability=(M/'manuscript/optional-resources.json').as_posix())))
save(T/'evaluation-plan.json',dict(status='blocked',candidate_id=None,profile_refs=[],dependencies=['A fixed writer output does not yet exist.','No applicable evaluation profile is supplied; do not invent one.','Execution configuration remains unset.'],next_action='Resolve later-stage evaluation setup; no evaluator packet or dispatch during preparation.'))
print('Generated management records and writer assignment; no manuscript text revised.')
