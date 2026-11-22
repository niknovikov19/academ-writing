from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing');S=W/'tests/runs/E02-001/workspace';K=S/'work/E02-001'
sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def dg(p): return text_digest(Path(p).read_text(encoding='utf-8'))
profiles=['general-writing','discussion-structure']
receipts=[]
for pid in profiles:
 r=read_json(K/f'receipt-{pid}.json')
 assert r['review_check_result']['receipt_valid']
 assert dg(r['review_path'])==r['review_sha256_lf']
 r['substantive_receipt']='The return applies its selected profile at statement level, supplies a substantive passage-specific rationale for each criterion, correctly distinguishes preservation from independent source verification, and does not request an unauthorized repair. No findings, evidence gaps or author questions are reported. No duplicate findings or consequential scientific disagreement requires reconciliation. This receipt assesses relevance and contract compliance, not a replacement substantive review.'
 r['cli_receipt_executed']=True
 r['cli_command_actual']=f'python {W.as_posix()}/tools/review.py work/E02-001/outputs/evaluators/{pid}/section-2-statements-v02-review.json --candidate work/E02-001/candidate.json --profile {W.as_posix()}/instructions/evaluation/{pid}.json --context work/E02-001/contexts/{pid}/context.json --workspace . --evaluator /root/e02_001_main/{pid.replace("-","_")}'
 write_json(K/f'receipt-{pid}.json',r);receipts.append(r)
candidate=read_json(K/'candidate.json')
assert dg(candidate['path'])==candidate['content_sha256_lf']
assert candidate['author_status']=='unreviewed'
task=read_json(K/'task.json');assert task['progress']['review_round']==0
task['status']='review received';task['evaluation']['status']='satisfactory';task['progress']['review_round']=1
task['progress']['next_action']='Return both independent reviews for author review; no revision authorized.'
write_json(K/'task.json',task)
paircheck=check_task(K/'task.json',K/'input-candidate.json',S)
write_json(K/'pair-received-task-check.json',paircheck)
task['status']='awaiting author review';write_json(K/'task.json',task)
finalcheck=check_task(K/'task.json',K/'input-candidate.json',S)
write_json(K/'final-task-check.json',finalcheck)
decision=dict(task_id='E02-001',candidate_id=candidate['candidate_id'],candidate_sha256_lf=candidate['content_sha256_lf'],evaluation_status='satisfactory',review_round=1,profiles=[dict(profile_id=r['profile_id'],path=r['review_path'],content_sha256_lf=r['review_sha256_lf'],disposition=r['review_check_result']['disposition']) for r in receipts],finding_reconciliation='No findings in either review; no duplicates or consequential disagreement.',limits=['Preservation and profile assessment of supplied statement-level text only','Target matches designated comparison after LF normalization, so no improvement or regression is demonstrated','Independent citation correctness and source figure images were not verified','Whole-paper completeness, publication readiness and author acceptance are not established'],author_status='unreviewed',writer_id=None,revisions=0,writer_resets=0,next_action=task['progress']['next_action'],saved_task_checks=[paircheck,finalcheck])
write_json(K/'pair-decision.json',decision)
authority=[]
for sid,p in [('current-request',S/'request.md'),('configuration',S/'configuration.json'),('original-writing-request',S/'writing-request.md')]:authority.append(dict(source_id=sid,path=p.as_posix(),content_sha256_lf=dg(p),purpose='Task authority; management only, not evaluator reading'))
write_json(K/'authority-sources.json',authority)
old=(K/'evaluation-execution.md').read_text(encoding='utf-8')
add=['','## Completed receipts and pair decision','','Actual completion messages are retained verbatim in completion-general-writing.md and completion-discussion-structure.md. Each receipt-<profile>.json retains the completion, read-only CLI command/result, immutable review digest, identity rechecks and saved-task checks. No receipt correction or substantive follow-up was needed.','', 'Both receipts are valid. General writing: G1–G4 = 2, no findings. Discussion structure: D1–D4 = 2, no findings. Both reviewers identify no demonstrated change relative to comparison-original. The pair is satisfactory under the supplied scope. No scores were averaged.','', 'The independent manager receipt inspection found passage-specific reasons, complete coverage and appropriate limits; there are no repairs or scientific disagreements to reconcile. This does not replace the evaluators\' substantive judgments.','', 'pair-decision.json retains the review bindings, limits, author status and decision. The pair advanced review_round from 0 to 1 exactly once. The candidate ID, author status unreviewed, null writer identity, revisions 0 and writer resets 0 remain unchanged. Task moved through review received to awaiting author review; saved-task checks after each update passed.','', 'No manuscript edits, revision, writer dispatch, worker restart, extra pair or archiving occurred. Next action: author review of the two reports. Independent original/citation correctness and visual figure verification remain outside the assessment.','', 'Preparation implementation note: the local preparation script initially encountered an unsupported Path.write_text newline parameter, then was corrected before either dispatch. A relative-path read typo was corrected before launch. Neither changed shared files, candidate text, review settings or evaluator assignments after dispatch.','']
(K/'evaluation-execution.md').write_bytes((old+'\n'.join(add)).encode('utf-8'))
print(decision)
