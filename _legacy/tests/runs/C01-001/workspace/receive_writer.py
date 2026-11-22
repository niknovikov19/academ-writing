from pathlib import Path
import sys,json,subprocess
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json,check_task
from assignment import text_digest
def h(p): return text_digest(Path(p).read_text(encoding='utf-8'))
D=B/'contexts/writer-01'; dispatch=read_json(B/'writer-dispatch-01.json'); result=json.loads(subprocess.check_output([sys.executable,str(W/'tools/assignment.py'),'check-return',str(D/'writer-assignment.json'),'--workspace',str(S)],encoding='utf-8'))
assert result['assignment_sha256_lf']==dispatch['assignment_sha256_lf'] and result['brief_sha256_lf']==dispatch['brief_sha256_lf']
for e in dispatch['source_identities']: assert h(e['path'])==e['content_sha256_lf']
assert h(D/'context.json')==dispatch['context_sha256_lf']; assert h(B/'input-candidate.json')==dispatch['input_candidate_sha256_lf']
msg='''Saved revised manuscript only to `work/C01-001/outputs/candidate-01.md`. Preserved all claims, citations, qualifications, three-paragraph grouping, and statement level.

Consulted Materials files:

- `manuscript/documents/statements/section-2.md`
- `manuscript/documents/statements/section-1.md`
- `manuscript/documents/planning-notes/section-2.md`
- `manuscript/documents/annotations/section-2.md`
- `manuscript/documents/plans/discussion.md`
- `manuscript/documents/terminology/model-and-rate-shifts.md`
- `manuscript/documents/terminology/wm-measures.md`
- `manuscript/documents/terminology/wording.md`

Consulted workflow instructions: development levels, assignment boundaries, writer receipt, scientific meaning, argument flow, expression. Also consulted the academic-writing skill and its core style, life-sciences profile, section conventions, revision checklist, and voice-failures references.

No papers independently consulted or verified. No consequential additions or unresolved gaps.'''
write_json(B/'writer-receipt-01.json',{'completion_message':msg,'check_return':result,'assignment_and_brief_match_dispatch':True,'source_identities_match_dispatch':True,'input_binding_unchanged':True,'scope_receipt':'Returned complete Section 2 only with the three labeled numbered paragraph groups; no out-of-unit edits delivered. No verbatim protected spans within the assigned unit. Scientific preservation deferred to evaluators.','manuscript_report_separation':'Inspected returned file: manuscript headings and statements only; source report is completion message.','saved_task_before_acceptance':check_task(B/'task.json',B/'input-candidate.json',S)})
c=read_json(W/'templates/candidate.json'); c.update(candidate_id='C01-001-candidate-01',task_id='C01-001',origin='writer_output',parent_candidate_id='C01-001-input',source_id='section-2-original',path=result['return_file'],content_sha256_lf=result['content_sha256_lf'],level='statements',view='continuous',substantive_changes=['Wording and connections revised within the existing three statement paragraphs.']); write_json(B/'candidate-01.json',c)
t=read_json(B/'task.json'); t['status']='awaiting evaluation'; t['progress'].update(candidate_id=c['candidate_id'],next_action='Prepare both evaluator packets for candidate-01'); write_json(B/'task.json',t); write_json(B/'task-check-candidate-01.json',check_task(B/'task.json',B/'input-candidate.json',S))
with (B/'execution.md').open('a',encoding='utf-8') as f: f.write('\n## Initial writer completion (verbatim)\n\n'+msg+'\n\nReceipt: writer-receipt-01.json. Assignment/brief and source identities match dispatch; input snapshot intact. Manuscript-only deliverable inspected. No verbatim-protected subspan exists; preservation of meaning awaits the configured pair. Current candidate candidate-01.json is unreviewed; revisions and review_round remain zero. Saved task marker check passed.\n')
