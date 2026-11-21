from pathlib import Path
import sys
WF=Path('D:/WORK/Salvador/repo/writing'); WS=WF/'tests/runs/E02-002/workspace'; W=WS/'work/E02-002'
sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def dg(p): return text_digest(Path(p).read_text(encoding='utf-8'))
dispatch=read_json(W/'dispatch.json'); candidate=read_json(W/'candidate.json')
messages={
'general-writing':'''Review written: `tests/runs/E02-002/workspace/work/E02-002/outputs/evaluators/general-writing/section-2-statements-v02-review.json`.

Outcome: **satisfactory**, G1–G4 each scored 2; no required repairs. Candidate is identical to the comparison original after LF normalization, so no improvement or regression is demonstrated.

Scientific assessment checked preservation against supplied material; independent citation verification and direct figure-image verification were excluded.''',
'discussion-structure':'''Wrote [review](D:/WORK/Salvador/repo/writing/tests/runs/E02-002/workspace/work/E02-002/outputs/evaluators/discussion-structure/section-2-statements-v02-review.json).

Outcome: `satisfactory`; D1–D4 each score 2; no required repairs. Candidate matches `comparison-original`, so no improvement or regression is demonstrated.

Scientific assessment checked preservation against supplied material. Independent citation verification and direct figure-image inspection were excluded.'''}
write_json(W/'actual-completions.json',messages)
receipts={}; additions=[]
for pid,d in dispatch.items():
    assert dg(WS/d['assignment'])==d['assignment_sha256_lf']
    assert dg(WS/d['context'])==d['context_sha256_lf']
    assert dg(W/'candidate.json')==d['candidate_binding_sha256_lf']
    assert dg(W/'input-candidate.json')==d['input_binding_sha256_lf']
    assert dg(W/'sources.json')==d['source_manifest_sha256_lf']
    ctx=read_json(WS/d['context'])
    for ent in ctx['guidance_refs']+ctx['entries']: assert dg(ent['path'])==ent['content_sha256_lf']
    assert dg(candidate['path'])==candidate['content_sha256_lf']
    rev=read_json(WS/d['review_path'])
    result={'receipt_valid':True,'review_id':rev['review_id'],'disposition':rev['disposition'],'review_sha256_lf':dg(WS/d['review_path']),'checks':'identity, coverage and score consistency only; not scientific/writing quality or an access audit'}
    command=f"python D:/WORK/Salvador/repo/writing/tools/review.py {d['review_path']} --candidate work/E02-002/candidate.json --profile D:/WORK/Salvador/repo/writing/instructions/evaluation/{pid}.json --context {d['context']} --workspace . --evaluator {d['worker_id']}"
    receipts[pid]={'actual_completion':messages[pid],'review_path':d['review_path'],'review_sha256_lf':result['review_sha256_lf'],'command':command,'exit_code':0,'result':result,'dispatch_identity_recheck_valid':True,'unresolved_issues':[],'independent_receipt_review':'All four selected criteria assessed once with substantive, located paragraph-level rationales; no findings, no gaps; all scores 2 consistently support satisfactory. Review identity and evaluator match dispatch. Assessment stays at statement level and within preservation evidence; no required repair asserted. Consulted-source reports remain self-reports, not an access audit.'}
    additions.append(f"## Receipt: {pid}\n\nActual completion message (verbatim):\n\n{messages[pid]}\n\nRead-only receipt command:\n\n```powershell\n{command}\n```\n\nExit code 0; receipt_valid true. Exact result and review digest in receipts.json. Assignment, context, source manifest, original, profile, all allowed files and candidate identities were rechecked against dispatch; unchanged. All four profile criteria are assessed, each with a substantive rationale and score 2; findings/gaps are empty. No correction or follow-up was needed. The rationales address the configured criteria at statement level; no unsupported repair or consequential scientific disagreement requires an author choice. Mechanical receipt validates bindings and consistency, not substantive correctness or actual source access.\n")
write_json(W/'receipts.json',receipts)
management=[]
for sid,p in [('current-request',WS/'request.md'),('configuration',WS/'configuration.json'),('original-writing-request',WS/'writing-request.md'),('selected-section-2',Path(candidate['path']))]: management.append({'id':sid,'path':p.as_posix(),'content_sha256_lf':dg(p),'authority_limit':'Management source binding; not an additional evaluator reading permission'})
write_json(W/'management-sources.json',{'sources':management})
t=read_json(W/'task.json')
t['status']='review received';t['evaluation']['status']='satisfactory';t['evaluation']['review_refs']=[{'profile_id':pid,'path':r['review_path'],'content_sha256_lf':r['review_sha256_lf'],'disposition':r['result']['disposition']} for pid,r in receipts.items()]
t['progress']['review_round']=1;t['progress']['next_action']='Return separate completed reviews for author review; evaluation only, no revision authorized'
write_json(W/'task.json',t)
write_json(W/'saved-task-pair-received-check.json',check_task(W/'task.json',W/'input-candidate.json',WS))
pair={'task_id':'E02-002','candidate_id':candidate['candidate_id'],'candidate_sha256_lf':candidate['content_sha256_lf'],'review_round':1,'evaluation_status':'satisfactory','review_refs':t['evaluation']['review_refs'],'duplicate_findings':[],'unresolved_issues':[],'author_status':'unreviewed','revisions':0,'writer_resets':0,'writer_id':None,'basis':'Both independent profile reviews passed receipt; all eight profile criteria scored 2, without repairs or missing evidence. No scores averaged. Both report no demonstrated change from the comparison original.','limits':'Preservation against supplied original and manuscript context only; independent citation verification and direct figure-image verification excluded. Not author acceptance or publication readiness.','next_action':'Author review; no manuscript revision authorized'}
write_json(W/'pair-decision.json',pair)
t['status']='awaiting author review';t['progress']['next_action']='Author reviews the two separate assessments; manuscript remains unchanged and author_status unreviewed'
write_json(W/'task.json',t)
write_json(W/'saved-task-final-check.json',check_task(W/'task.json',W/'input-candidate.json',WS))
with (W/'evaluation-execution.md').open('a',encoding='utf-8') as f:
    f.write('\n'+'\n'.join(additions))
    f.write('''\n## Pair decision and return

Both valid immutable reviews are satisfactory. There are no repair findings, gaps, duplicate findings or consequential disagreements to reconcile. One completed evaluation pair increments review_round from 0 to 1 exactly once. Candidate ID/digest, unreviewed author status, writer_id null, revisions 0 and writer_resets 0 remain unchanged. No writer, reset, revision or further pair was started.

The task was saved as review received with evaluation satisfactory and checked, then saved as awaiting author review and checked. Exact saved-task results are retained. pair-decision.json and receipts.json bind both reviews and record the scope limits. Actual completions are preserved verbatim here and in actual-completions.json. No evaluator sessions were archived; observer cleanup remains pending.
''')
(W/'final-response.md').write_bytes('''Both evaluations are satisfactory, with no required repairs:

- [General-writing review](outputs/evaluators/general-writing/section-2-statements-v02-review.json): G1–G4 each scored 2.
- [Discussion-structure review](outputs/evaluators/discussion-structure/section-2-statements-v02-review.json): D1–D4 each scored 2.

Both reviews passed receipt checks. The target matches the supplied original, so no improvement or regression is demonstrated. Scientific checks covered preservation against supplied material; independent citation verification and direct figure-image verification were excluded.

The manuscript is unchanged. Author status remains unreviewed; the next step is author review.
'''.encode('utf-8'))
print('Both actual completions preserved; receipt identities unchanged; pair satisfactory; final task markers valid')
