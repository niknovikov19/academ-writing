from pathlib import Path
import sys, json, subprocess
WF=Path('D:/WORK/Salvador/repo/writing');WS=WF/'tests/runs/E01-002/workspace';W=WS/'work/E01-002'
sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json
from assignment import text_digest
def digest(p): return text_digest(Path(p).read_text(encoding='utf-8'))
d=read_json(W/'evaluation-execution.json');receipt=read_json(W/'receipt-v1.json')
assert all(x['exit_code']==0 and json.loads(x['stdout'])['receipt_valid'] for x in receipt['reviews'].values())
d['events'].append({'event':'worker progress message','worker':'/root/e01_002_main/discussion_structure','message':'I have read the assigned guidance and manuscript context. All four Discussion criteria are assessable within the supplied scope; no additional source retrieval is needed. I am checking the result-to-WM interpretation and the qualification of the experiment-motivated tuning before writing the review.'})
completions={
'general_writing':'Review written to `D:/WORK/Salvador/repo/writing/tests/runs/E01-002/workspace/work/E01-002/outputs/general_writing-review-v1.json`.\n\nDisposition: satisfactory; all four criteria scored 2. Assessment covers statement-level formulation and coherence. Citations and original figures were not independently verified; no preservation comparison was possible.',
'discussion_structure':'Wrote [discussion_structure-review-v1.json](/D:/WORK/Salvador/repo/writing/tests/runs/E01-002/workspace/work/E01-002/outputs/discussion_structure-review-v1.json).\n\nDisposition: `repair_needed`. D1/D2 score 2; D3/D4 score 1. Two local repairs concern the geometry-to-WM connection and the limits of experiment-motivated tuning.\n\nAssessment uses supplied context only; citations and original figures were not independently verified.'}
for name,message in completions.items():
    e=d['profiles'][name];r=read_json(WS/e['review_path'])
    e['completion_message']=message
    e['receipt']={'receipt_record':'work/E01-002/receipt-v1.json','review_sha256_lf':digest(WS/e['review_path']),'disposition':r['disposition'],'scores':{x['criterion_id']:x['value'] for x in r['scores']},'unavailable_evidence':r['unavailable_evidence'],'corrections':[]}
d['events'].append({'event':'pair received','pair_round':1,'pair_status':'repair_needed','receipt_review':'All criteria covered once; substantive reasons supplied; DS-F1 and DS-F2 are located, criterion-linked and supported with repair purposes. Scope qualifications are explicit. No unavailable evidence or reported scientific conflict. General-writing and Discussion judgments differ on adequacy of interpretive explicitness, not scientific interpretation; both retained without averaging or overruling. No duplicate findings across reports.','limitations':'Mechanical receipt establishes identity and consistency, not actual source access or scientific correctness. No independent citation/figure verification, earlier-draft preservation, or reliability inference.','recoveries':'One management command-line JSON parsing failure recovered before state writes. No worker restart, report correction, source expansion or manuscript change.'})
write_json(W/'evaluation-execution.json',d)
t=read_json(W/'task.json');assert t['progress']['review_round']==0
t['status']='review received';t['evaluation']['status']='repair_needed';t['progress']['review_round']=1
t['progress']['unresolved_issues']=['DS-F1: geometry-to-WM interpretation needs a local connection','DS-F2: experiment-motivated tuning needs an explicit inferential boundary']
t['progress']['next_action']='Stop after this pair; author may decide whether to authorize later revision. No writer, reset, revision or placement in this task.'
write_json(W/'task.json',t)
cmd=['python',str(WF/'tools/records.py'),'check-task',str(W/'task.json'),'--input-candidate',str(W/'input-candidate.json'),'--workspace','.']
p=subprocess.run(cmd,cwd=WS,capture_output=True,encoding='utf-8')
final={'command':cmd,'working_directory':str(WS),'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
write_json(W/'final-task-check.json',final);assert p.returncode==0
candidate=read_json(W/'candidate.json');assert digest(candidate['path'])==candidate['content_sha256_lf']
assert candidate['author_status']=='unreviewed' and t['progress']['writer_id'] is None and t['progress']['revisions']==t['progress']['writer_resets']==0
for e in d['profiles'].values():
    assert digest(WS/e['assignment'])==e['assignment_sha256_lf']
    assert digest(WS/e['context'])==e['context_sha256_lf']
    for source in e['allowed_sources']: assert digest(source['path'])==source['content_sha256_lf']
(W/'evaluation-execution.md').write_text('# Evaluation execution and receipt\n\nManagement-only exact launch messages, actual evaluator IDs/settings, follow-ups, source mappings and pinned digests: [execution JSON](evaluation-execution.json). Both packets were prepared and checked before the two fresh parallel launches; each evaluator received its own assignment only.\n\nBoth format-0.3 returns passed [receipt validation](receipt-v1.json). The final saved-task check passed: [record](final-task-check.json). Original review files are preserved. No receipt correction was required. One failed management command-line JSON transport was recovered before writes and is recorded in execution JSON.\n\nGeneral writing: G1=2, G2=2, G3=2, G4=2; satisfactory. Discussion structure: D1=2, D2=2, D3=1, D4=1; repair_needed. DS-F1 concerns the high-level geometry-to-WM connection; DS-F2 concerns the inferential limits of experiment-motivated tuning. The reviews differ in how explicit those interpretations must be under their profiles. There is no reported consequential scientific disagreement; neither judgment is overridden.\n\nOne review pair recorded. Candidate remains fixed and unreviewed. Writer ID remains null; revisions and writer resets remain zero. No manuscript edits or final placement occurred. Independent citation verification, original-figure auditing and revision preservation were outside scope. This trial establishes no defect-detection reliability. Stop pending any later author authorization.\n',encoding='utf-8')
print(json.dumps({'pair_status':t['evaluation']['status'],'review_round':t['progress']['review_round'],'candidate_status':candidate['author_status'],'final_check':final}))
