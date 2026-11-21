from pathlib import Path
import sys,re
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def h(p): return text_digest(Path(p).read_text(encoding='utf-8'))
reviews=[]
for profile in ['general-writing','discussion-structure']:
 D=B/'contexts'/('eval-1-'+profile); receipt=read_json(D/'receipt.json'); assert receipt['validation_result']['receipt_valid']; p=B/f'outputs/review-1-{profile}.json'; review=read_json(p); assert review['disposition']=='satisfactory'; assert not review['findings'] and not review['coverage']['not_assessed']; reviews.append({'profile_id':profile,'path':p.relative_to(S).as_posix(),'content_sha256_lf':h(p),'disposition':review['disposition'],'receipt_ref':(D/'receipt.json').relative_to(S).as_posix(),'unresolved_issues':[]})
# Supplemental precise message text preserves the runtime completion independently of the shell's UTF-8 BOM/newline serialization in the first completion file.
write_json(B/'contexts/eval-1-discussion-structure/completion-exact.json',{'message':'''Wrote `work/C01-001/outputs/review-1-discussion-structure.json`.

Disposition: `satisfactory`; D1–D4 each score 2. Assessment covers preservation against supplied context; cited studies and figures were not independently verified.''','serialization_note':'Original completion.txt and receipt remain intact; this record retains exact runtime message text without a shell-added BOM/final newline.'})
write_json(B/'evaluation-round-01.json',{'task_id':'C01-001','candidate_id':'C01-001-candidate-01','review_round':1,'status':'satisfactory','reviews':reviews,'duplicate_findings':[],'remaining_findings':[],'unassessed_criteria':[],'relevance_and_authority_check':'Both reports address their configured criteria and requested passage at statement level. Reasons cite original/context preservation and appropriate passage roles; neither proposes new author requirements or contains an author question, scientific disagreement, or evidence gap. No repairs to reconcile. This management check does not replace evaluator scientific judgment.','limits':'Preservation against supplied original and context only; no independent citation or figure verification. Prototype profiles are not a complete publication evaluation. Author status unreviewed.'})
t=read_json(B/'task.json'); t['status']='review received'; t['evaluation']['status']='satisfactory'; t['progress']['review_round']=1; t['progress']['next_action']='Return satisfactory candidate and its own pair for author review'; write_json(B/'task.json',t); write_json(B/'task-check-review-received.json',check_task(B/'task.json',B/'input-candidate.json',S))
t['status']='awaiting author review'; t['progress']['next_action']='Author reviews separate candidate-01 and its two satisfactory reviews; no replacement of shared manuscript.'; write_json(B/'task.json',t); write_json(B/'task-check-final.json',check_task(B/'task.json',B/'input-candidate.json',S))
assert read_json(B/'candidate-01.json')['author_status']=='unreviewed'; assert t['progress']['revisions']==0
assert h(W/'materials/paper-project-v1/project/manuscript/documents/statements/section-2.md')==read_json(B/'input-candidate.json')['content_sha256_lf']
versions=[]
for e in read_json(B/'contexts/writer-01/context.json')['guidance_refs']:
 text=Path(e['path']).read_text(encoding='utf-8'); match=re.search(r'version ([0-9.]+)',text.splitlines()[0],re.I); versions.append({'module_id':e['module_id'],'version':match.group(1).rstrip('.') if match else None,'path':e['path'],'content_sha256_lf':h(e['path'])})
write_json(B/'instruction-version-supplement.json',{'writer_guidance_versions':versions,'note':'Explicit versions supplement immutable contexts whose version label is current; digests provide exact identity.'})
with (B/'evaluation-execution.md').open('a',encoding='utf-8') as f: f.write('\n## Completed pair and stopping decision\n\nBoth immutable reviews passed review.py receipt against unchanged dispatch contexts, assignments, profiles, candidate and listed sources. All eight selected criteria assessed, each score 2; no findings, evidence gaps, author questions or disagreement to reconcile. See evaluation-round-01.json for review hashes and scope. Recorded one review round, zero revisions, zero resets. Section 11 stops on the satisfactory pair; no repair or extra evaluation is authorized or needed. Task saved as awaiting author review; task-check-final.json passed. Candidate author status remains unreviewed. Shared manuscript unchanged. All workers left idle and retained.\n')
(B/'return.md').write_text('''[Separate Section 2 candidate](outputs/candidate-01.md) is ready for author review. The revision clarifies wording and connections within the existing three statement paragraphs.

- [General-writing review](outputs/review-1-general-writing.json): satisfactory.
- [Discussion-structure review](outputs/review-1-discussion-structure.json): satisfactory.

Both receipt validations passed. No required repairs or unassessed criteria remain under these profiles. The workflow stopped after the first satisfactory pair: one review round, zero revisions. Assessment covers preservation against the original and supplied context; citations and figures were not independently verified. Author status remains unreviewed. The shared manuscript was not replaced.
''',encoding='utf-8')
print('Final task check:',check_task(B/'task.json',B/'input-candidate.json',S))
