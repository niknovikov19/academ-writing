import hashlib
import json
from pathlib import Path

WS = Path('D:/WORK/Salvador/repo/writing/tests/runs/T02-001/workspace')
M = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/paper-project-stage2-v1/project')
W = Path('D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v2/workflow')
BASE = 'work/T02-001'
CTX = BASE + '/contexts/eval-context-001'
TASK = 'T02-001'
for relative in [BASE, CTX, BASE + '/outputs']:
    (WS / relative).mkdir(parents=True, exist_ok=True)

def read(path):
    return path.read_text(encoding='utf-8')

def digest(path):
    return hashlib.sha256(read(path).encode('utf-8')).hexdigest()

def dump(relative, obj):
    (WS / relative).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

target_relative = 'manuscript/documents/statements/section-3-3.md'
target = M / target_relative
text = read(target)
start = '### 3.2. Oscillation-induced WM erasure and activation'
end = '### 3.3. Gamma-supported WM retention'
assert text.count(start) == text.count(end) == 1
assert text.index(start) < text.index(end)
snapshot = BASE + '/input-snapshot.md'
(WS / snapshot).write_bytes(target.read_bytes())
assert digest(WS / snapshot) == digest(target)
folders = {'materials': M.as_posix(), 'workflow': W.as_posix(), 'work': BASE}
gap = 'No applicable evaluator profile or complete evaluator role contract is supplied. Wording/logic criteria, dependencies and scoring cannot be invented from historical grades or writer instructions.'

task = {
 'record_version':'0.1','record_type':'task','task_id':TASK,'manuscript_id':'wm-osc-shared',
 'status':'waiting for context','preceding_task_id':None,
 'request':(WS / 'request.md').read_bytes().decode('utf-8'), 'operation':'evaluate','input_level':'statements','output_level':'statements',
 'target':{'source_id':'section-3-statements-3','view':'continuous','editable_spans':[],
           'protected_spans':[{'start':start,'end':end}]},
 'authority':{'source_ids':['section-3-statements-3','section-3-statements-3-notes','development-state','terminology-model-and-rate-shifts','terminology-wording'],
              'decision_ids':['current-request','designated-copy','scoped-author-corrections'], 'unresolved_conflicts':[]},
 'output':{'mode':'assessment','path':BASE+'/outputs/assessment.md'},
 'context_ids':['eval-context-001'],'evaluation':{'profile_refs':[],'status':'not_configured'},
 'configuration_ref':None,
 'progress':{'candidate_id':'input-001','writer_id':None,'review_round':0,'revisions':0,'writer_resets':0,
             'unresolved_issues':[gap], 'next_action':'Obtain applicable evaluator profile and role contract; determine required evidence and finalize evaluator packet. Stop after preparation.'}
}
dump(BASE+'/task.json', task)
dump(BASE+'/input-candidate.json', {
 'record_version':'0.1','record_type':'candidate','candidate_id':'input-001','task_id':TASK,
 'origin':'input_snapshot','parent_candidate_id':None,'source_id':'section-3-statements-3',
 'path':snapshot,'content_sha256_lf':digest(target),'level':'statements','view':'continuous',
 'author_status':'unreviewed','substantive_changes':[],'unresolved_issues':[]})

selections = [
 ('section-3-statements-3',target_relative,None,'Fixed third continuous copy; 3.2 is assessment target, 3.1 and 3.3 supply immediate argument context.'),
 ('section-2-statements','manuscript/documents/statements/section-2.md',None,'Same-level preceding section establishes WM representation and common mechanism.'),
 ('section-3-statements-3-annotations','manuscript/documents/annotations/section-3-3.md','### 3.2. Oscillation-induced WM erasure and activation','Statement roles and intended connections in the selected copy; annotations are not controlling wording or an evaluation rubric.'),
 ('section-3-statements-3-notes','manuscript/documents/planning-notes/section-3-3.md',None,'Selected copy identity, statement form, and section contract.'),
 ('terminology-model-and-rate-shifts','manuscript/documents/terminology/model-and-rate-shifts.md',None,'Established model/state/regime terminology for wording assessment.'),
 ('terminology-wording','manuscript/documents/terminology/wording.md',None,'Established preferred wording relevant to assessment.')
]
guidance = [('evaluator-sources','0.2','instructions/evaluator-sources.md','Explicit evaluator reading boundaries; does not supply criteria.'),
            ('assignment-boundary','0.2','instructions/assignment-boundary.md','Assessment authorizes no manuscript edits.'),
            ('development-levels','0.1','instructions/development-levels.md','Statements remain statements; continuous is a view.')]
entries = [{'source_id':sid,'path':(M/rel).as_posix(),'location':loc,'content_sha256_lf':digest(M/rel),'reason':reason} for sid,rel,loc,reason in selections]
allowed = []
for sid,rel,loc,reason in selections:
    span = {'start':None,'end':None}
    if sid == 'section-3-statements-3-annotations':
        span = {'start':start,'end':end}
    allowed.append({'source_id':sid,'span':span})
context = {'record_version':'0.2','record_type':'context','context_id':'eval-context-001','task_id':TASK,
 'role':'evaluator','candidate_id':'input-001','operation':'evaluate','output_level':'statements',
 'scope_ref':BASE+'/task.json#/target','assignment_ref':None,
 'guidance_refs':[{'module_id':i,'version':v,'path':(W/p).as_posix(),'content_sha256_lf':digest(W/p),'reason':r} for i,v,p,r in guidance],
 'entries':entries,'decision_ids':['current-request','designated-copy','scoped-author-corrections'],
 'reading':{'mode':'listed','allowed_sources':allowed},
 'exclusions':[{'category':'Historical assessments, grades, iteration records and archived procedures','reason':'No current criteria or verdict authority.'},
 {'category':'Fourth statement copy','reason':'Author selected third copy; later filename does not supersede it.'},
 {'category':'Implicit links from listed sources','reason':'No evaluator access expansion; retrieve through main agent.'}],
 'size':{'method':'Unicode characters and whitespace-delimited words in full linked files; annotations allowance is narrower. Linked size does not mean actual worker reads.',
         'value':{'linked_manuscript_characters':sum(len(read(M/p)) for _,p,_,_ in selections),
                  'linked_manuscript_words':sum(len(read(M/p).split()) for _,p,_,_ in selections),
                  'linked_guidance_characters':sum(len(read(W/p)) for _,_,p,_ in guidance),
                  'worker_actual_reads':None,'exact_tokens':None},'policy':'undecided'}}
dump(CTX+'/context.json',context)
sources = [{'id':sid,'path':(M/rel).as_posix(),'origin_path':(M/rel).as_posix(),
 'content_sha256_lf':digest(M/rel),'role':'target' if sid=='section-3-statements-3' else 'context',
 'authority_limit':reason} for sid,rel,loc,reason in selections]
for sid,rel in [('development-state','manuscript/documents/instructions/writing-state.md'),('discussion-plan','manuscript/documents/plans/discussion.md'),('optional-resources','manuscript/optional-resources.json'),('registry','manuscript/registry.json')]:
    sources.append({'id':sid,'path':(M/rel).as_posix(),'origin_path':(M/rel).as_posix(),'content_sha256_lf':digest(M/rel),'role':'management_discovery','authority_limit':'Management only; not automatically allowed evaluator reading. Historical labels are not current author acceptance.'})
sources += [{'id':i,'path':(W/p).as_posix(),'origin_path':(W/p).as_posix(),'content_sha256_lf':digest(W/p),'role':'shared_instruction','authority_limit':r} for i,v,p,r in guidance]
dump(CTX+'/sources.json',{'sources':sources})
dump(BASE+'/decisions.json',{'decisions':[
 {'id':'current-request','statement':'Assessment of wording and logical connections only; no manuscript edits.','scope':'Section 3.2, third copy, continuous view, statement level','provenance':{'path':'request.md','kind':'current author request'},'limitations':'No criteria/profile supplied.'},
 {'id':'designated-copy','statement':'Use the explicitly designated third continuous statement copy, not a newer file.','scope':'Input identity','provenance':{'path':'request.md','kind':'current author request'},'limitations':'Historical review status does not establish present acceptance.'},
 {'id':'scoped-author-corrections','statement':None,'scope':'Relevant Section 3.2 narrative and terminology decisions','provenance':{'path':(M/'manuscript/documents/instructions/writing-state.md').as_posix(),'location':'Accepted manuscript-specific decisions; Section 3.2 bullets and ours–theirs/numerical-confirmation bullets','kind':'archival report of author decisions, not original dialogue'},'limitations':'Full decision text remains shared in place. Do not import iteration commands or grades. Apply only within present assessment scope.'}
]})
dump(CTX+'/packet-status.json',{'record_version':'0.6','record_type':'preparation_packet_status','folders':folders,
 'packet':'evaluator','status':'blocked','context_ref':CTX+'/context.json','candidate_id':'input-001',
 'profile_ref':None,'assignment_ref':None,'dependencies':[gap],
 'next_action':'Supply applicable profile and full evaluator contract, resolve evidence dependencies, then assemble executable evaluator packet. No dispatch in this stage.'})

prep = '''# Preparation record (management only)

The request is evaluation only: assess wording and logical connections of Discussion 3.2 at statement level in the third continuous copy. No manuscript changes or level transition are authorized. Ten numbered statements in two paragraphs are the target. The original request, including its decoded final newline, is retained in task.json.

Status: scope, fixed input and provisional source bindings prepared; evaluator packet BLOCKED. No writer assignment is applicable. No assessment, evaluation, writer result or author acceptance is claimed.

## Authority and input

Materials and Workflow are declared as absolute shared roots in contexts/eval-context-001/packet-status.json (format 0.6); Work is work/T02-001. Shared sources remain in place. The single management-only input-snapshot.md preserves the exact third-copy file bytes. input-candidate.json binds its canonical UTF-8/LF identity and records input_snapshot / unreviewed. It is not a writer output. The 3.2 heading starts the assessed span, ending before 3.3; no editable spans exist and all manuscript text is protected. No source replacement is planned.

The explicit third-copy designation controls despite a fourth copy being indexed. Planning notes support the statement level and continuous view. Scoped author corrections were discovered in writing-state.md; their provenance is an archival report, not newly recovered author dialogue. Historical evaluation grades and iteration commands do not govern this task. No consequential author choice is missing in the scope. The missing evaluator profile is a workflow configuration dependency.

## Context selection

context.json and sources.json bind actual shared paths/digests. The proposed evaluator set includes the fixed third-copy target with its immediate 3.1/3.3 surroundings, preceding same-level Section 2, only the 3.2 annotation subsection, the third-copy planning note, and relevant model/rate-shift and wording terminology. These serve argument context, intended statement roles and established language. No implicit linked sources are allowed. The annotations' generic claims about repeated sentences are stale administrative wording; continuous text alone controls assessed wording. Broader Discussion planning was inspected for structure but is not recommended: focused third-copy notes and scoped decisions better match this assessment, and the older plan has superseded literature choices. The full historical writing-state file is management-only rather than default evaluator reading.

No primary paper verification or figure inspection occurred. optional-resources.json reports original Results PDF, Discussion DOCX and primary full texts absent from the portable project. Current request concerns wording/logic; whether additional Results/source passages are required depends on the missing profile. Do not claim scientific-evidence sufficiency before that dependency is resolved. A future profile may require a new context version with individually bounded sources and explicit access to applicable decision passages. No old verdict was used as criteria.

## Readiness and next action

No applicable evaluator profile was found in the supplied Workflow inventory or targeted Materials/Workflow profile search. evaluator-sources.md explicitly says it does not define criteria or replace a full role contract. Thus this context is a blocked management scaffold, not an executable evaluator assignment; assignment_ref and profile_ref remain null. No rubric, scoring scale, evaluation result, or writer assignment has been invented. Obtain the applicable profile and evaluator role contract, determine evidence dependencies, finalize allowed sources and decision access, and only then prepare a packet. Preparation stops here.

The planned assessment path is work/T02-001/outputs/assessment.md, presently absent. outputs/ exists and contains no result. Worker identities are null and all execution counters remain zero. Iteration/budget configuration is unavailable, not unlimited.

## Mechanical checks and observations

The shared assignment.py CLI was invoked by absolute path to inspect its supported commands, with --workspace set to this working workspace in the final applicability check. It supports writer build/check only. Those commands are not applicable because the request forbids writing and no writer assignment should exist; no successful build/check is claimed. Separate management checks validate JSON parsing, source identities, snapshot identity, exact unique target anchors, no editable spans, exact decoded request retention, unused assessment path and absence of writer assignment. They do not evaluate the manuscript or establish full evaluator readiness.

Context sizes in context.json count full linked files with labeled Unicode character and whitespace-word methods. These are not worker reads or exact token counts. Actual manager reads and discovery output limits are recorded in work/execution-log.md; no independent access monitor is available to this agent.
'''
(WS/BASE/'preparation.md').write_text(prep,encoding='utf-8')
print('Generated task, recovery binding, decisions, blocked evaluator context/status and preparation note.')
