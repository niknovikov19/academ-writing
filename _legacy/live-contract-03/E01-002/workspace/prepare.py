from pathlib import Path
import sys, subprocess, json
WF=Path('D:/WORK/Salvador/repo/writing')
WS=WF/'tests/runs/E01-002/workspace'
MAT=WF/'materials/paper-project-v1/project'
sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json
from assignment import text_digest
W=WS/'work/E01-002'
W.mkdir(parents=True,exist_ok=True)
(W/'outputs').mkdir(exist_ok=True)
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
def rel(p): return Path(p).relative_to(WS).as_posix()
def save(p,v): write_json(p,v)
request=(WS/'request.md').read_text(encoding='utf-8')
settings=read_json(WS/'evaluation-settings.json')
target=MAT/settings['target']['path']
snapshot=W/'input-snapshot.md'
if snapshot.exists(): raise RuntimeError('Refusing overwrite')
snapshot.write_bytes(target.read_bytes())
candidate=read_json(WF/'templates/candidate.json')
candidate.update(candidate_id='E01-002-input-v1',task_id='E01-002',origin='input_snapshot',source_id='section-2',path=rel(snapshot),content_sha256_lf=digest(target),level='statements',view='continuous')
save(W/'input-candidate.json',candidate)
candidate=dict(candidate, candidate_id='E01-002-shared-v1',parent_candidate_id='E01-002-input-v1',path=target.as_posix())
save(W/'candidate.json',candidate)
task=read_json(WF/'templates/task.json')
task.update(task_id='E01-002',manuscript_id='paper-project-v1',status='preparing',request=request,operation='evaluate',input_level='statements',output_level='statements',configuration_ref='evaluation-settings.json')
task['target'].update(source_id='section-2',view='continuous',editable_spans=[],protected_spans=[{'start':snapshot.read_text(encoding='utf-8').splitlines()[0],'end':None}])
task['authority']['source_ids']=['current-evaluation-request','evaluation-settings']
task['output']={'mode':'assessment','path':rel(W/'outputs')}
task['progress'].update(candidate_id=candidate['candidate_id'],next_action='Dispatch two prepared evaluators in parallel')
common=[('evaluator','instructions/evaluator.md','0.4'),('development-levels','instructions/development-levels.md','0.1'),('assignment-boundary','instructions/assignment-boundary.md','0.2'),('evaluator-sources','instructions/evaluator-sources.md','0.3'),('evaluation-policy','instructions/evaluation/README.md',None),('prototype-scoring','instructions/evaluation/scoring.json','0.1'),('review-skeleton','templates/review.json','0.3'),('review-contract','templates/README.md',None)]
manuscript=[(candidate['candidate_id'],target,'Fixed evaluation target'),('section-1',MAT/'manuscript/documents/statements/section-1.md','Preceding same-level argument and entry'),('section-2-contract',MAT/'manuscript/documents/planning-notes/section-2.md','Section role and development form; historical process is not new task authority'),('model-terminology',MAT/'manuscript/documents/terminology/model-and-rate-shifts.md','Mean-rate and state/regime distinctions'),('wm-measures',MAT/'manuscript/documents/terminology/wm-measures.md','Measured quantities and interpretation limits')]
manuscript += [('results-2-'+str(n),MAT/f'manuscript/documents/results/2-{n}.md','Existing derived Results context, not independently verified primary evidence') for n in (1,3,4,5,6,7)]
dispatch={'record_version':'0.1','task_id':'E01-002','management_only':True,'runtime':{'model':'gpt-6.1-sol','reasoning_effort':'medium','self_settings_source':'parent task configuration; runtime introspection unavailable'},'prechecks':[],'profiles':{},'events':[]}
for name in ('general_writing','discussion_structure'):
    profile_id=name.replace('_','-')
    profile_path=WF/f'instructions/evaluation/{profile_id}.json'
    profile=read_json(profile_path)
    task['evaluation']['profile_refs'].append({'id':profile_id,'version':profile['version'],'path':profile_path.as_posix(),'content_sha256_lf':digest(profile_path)})
    C=W/'contexts'/f'{name}-v1'
    C.mkdir(parents=True,exist_ok=True)
    cp=C/'context.json'; ap=C/'assignment.md'; output=W/'outputs'/f'{name}-review-v1.json'
    context=read_json(WF/'templates/context.json')
    context.update(context_id=f'E01-002-{name}-v1',task_id='E01-002',role='evaluator',candidate_id=candidate['candidate_id'],operation='evaluate',output_level='statements',scope_ref=rel(W/'task.json'),assignment_ref=rel(ap))
    guidance=common+[(profile_id,str(profile_path),'0.1')]+[(e['id'],e['path'],e['version']) for e in profile['instruction_refs']]
    readable=[]
    for sid,p,version in guidance:
        path=Path(p) if Path(p).is_absolute() else WF/p
        span='Review section only' if sid=='review-contract' else 'whole file'
        context['guidance_refs'].append({'module_id':sid,'version':version,'path':path.as_posix(),'content_sha256_lf':digest(path),'reason':'Required selected-profile guidance or return contract'})
        readable.append((sid,path,span))
    for sid,path,reason in manuscript:
        context['entries'].append({'source_id':sid,'path':path.as_posix(),'location':None,'content_sha256_lf':digest(path),'reason':reason})
        readable.append((sid,path,'whole file'))
    context['reading']={'mode':'listed','allowed_sources':[{'source_id':sid,'span':span} for sid,path,span in readable]}
    context['exclusions']=[{'category':'primary literature and original figures','reason':'Outside assigned evidence scope'},{'category':'recovery snapshot and management records','reason':'Management-only; evaluators read shared target directly'}]
    save(cp,context)
    quote='\n'.join('> '+line for line in request.splitlines())
    lines=['# Evaluator assignment','', 'Assess the fixed existing Section 2 candidate and return a review. Do not revise the manuscript.','',f'Materials: {MAT.as_posix()}\n\nWorkflow: {WF.as_posix()}\n\nWork: {W.as_posix()}','', '## Text to assess','',f'Title: Discussion Section 2 statements\n\nFile: {target.as_posix()}\n\nLocation: whole Section 2\n\nDevelopment level: statements; continuous view.','', '## Current evaluation request — reference for assessment','',quote,'',f'Origin: {(WS/"request.md").as_posix()} (current evaluation request; provenance only).','', 'This text is an existing manuscript input. No separate earlier draft or original writing request is supplied. Assess formulation and coherence against the listed manuscript context; no revision-preservation comparison can be claimed.','', '## Evaluation','',f'Profile: {profile_id}, version {profile["version"]}, {profile_path.as_posix()}.','', 'Check scientific formulation, relations and argument at statement level under the selected profile. The Section 2 planning note supplies its section contract and surrounding allocation of topics; historical approvals do not establish present acceptance or extra editing constraints. Assess the candidate itself; context cannot substitute for missing logic in it.','', 'Scientific evidence scope: formulation and coherence against existing manuscript context, without independent citation verification or an original-figure audit. Results files are derived manuscript text and may contain older wording; terminology supplies the current distinctions. Assess attribution and claim strength within this scope without treating cited papers as independently verified.','', '## Return','',f'Review file: {output.as_posix()}','',f'Use review format 0.3. task_id: E01-002; review_id: E01-002-{name}-review-v1; candidate_id: {candidate["candidate_id"]}; candidate_sha256_lf: {candidate["content_sha256_lf"]}; context_id: {context["context_id"]}; profile: {{"id":"{profile_id}","version":"{profile["version"]}"}}. The main agent will supply your actual evaluator_id in an identity-only follow-up.','', 'Each sources_used entry contains only source_id. Assess every criterion using the linked scale and contract. Write only your review file, preserving UTF-8. Return its path and consequential limitations. Do not edit manuscript files or workflow records.','', '## Permitted reading','', 'Only the individually listed sources below are permitted. All are whole-file access except review-contract, restricted to the Review section. Links within a permitted file do not extend permission. Request additional material through the main agent. These source IDs identify the files and boundaries for your review.','']
    lines += [f'- `{sid}`: [{sid}]({path.as_posix()})'+(' — Review section only.' if sid=='review-contract' else '') for sid,path,span in readable]
    ap.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    manifest={'sources':[{'id':sid,'path':path.as_posix(),'origin_path':path.as_posix(),'content_sha256_lf':digest(path),'role':'guidance' if sid in {x[0] for x in guidance} else 'manuscript','authority_limit':span} for sid,path,span in readable]}
    save(C/'sources.json',manifest)
    launch=f'Act as the evaluator. Read the Markdown assignment at {ap.as_posix()}. Use {WS.as_posix()} as the working directory for your file tools. The assignment identifies the fixed target, permitted manuscript context, shared evaluation profile and evaluator instructions. Read those files within the listed reading boundaries. Write the JSON review to the destination in the assignment\'s Return section, using its linked review skeleton and Review field contract. Request missing material through the main agent. Do not edit manuscript files or workflow records.'
    dispatch['profiles'][name]={'assignment':rel(ap),'assignment_sha256_lf':digest(ap),'context':rel(cp),'context_sha256_lf':digest(cp),'profile':profile_path.as_posix(),'profile_sha256_lf':digest(profile_path),'allowed_sources':manifest['sources'],'candidate_binding':rel(W/'candidate.json'),'candidate_binding_sha256_lf':digest(W/'candidate.json'),'review_format':'0.3','review_path':rel(output),'launch':launch,'actual_evaluator_id':None,'model':'gpt-6.1-sol','reasoning_effort':'medium','fork_turns':'none','prepared':True}
    assert not output.exists()
    task['context_ids'].append(context['context_id'])
task['evaluation']['status']='prepared'
save(W/'task.json',task)
save(W/'evaluation-execution.json',dispatch)
(W/'preparation.md').write_text('# Evaluation preparation\n\nCurrent request: request.md, retained exactly in task.json. Existing Section 2 is the fixed input, not a writer return. No earlier draft is supplied. Both contexts reference the shared absolute target directly; one recovery snapshot remains management-only.\n\nSelected context: preceding Section 1 establishes the entry; the focused Section 2 planning note states its role and handoff; model terminology and WM measures delimit meaning; Results 2.1 and 2.3–2.7 support rate shifts, bistability, loading, retention and rate separation. No annotations or broad historical plan are needed. References, profiles and return contracts remain shared. Both prepared packets have their own versioned context/source manifests.\n\nScientific scope excludes independent citation verification and original-figure audit. No consequential authority conflict identified during preparation. No writer or placement is authorized. Stop after one recorded review pair.\n',encoding='utf-8')
print(json.dumps({'work':W.as_posix(),'prepared':list(dispatch['profiles'])}))
