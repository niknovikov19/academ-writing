from pathlib import Path
import sys
ROOT=Path('D:/WORK/Salvador/repo/writing')
sys.path.insert(0,str(ROOT/'tools'))
from records import read_json,write_json
p=ROOT/'tests/runs/E01-001/workspace/work/E01-001/execution-receipts.json'
r=read_json(p)
r['questions_and_updates']=[
 dict(evaluator_id='/root/e01_001_main/general_writing',message='Assignment read. Please send the required evaluator_id in the identity-only follow-up.',handling='The logged identity-only follow-up supplies the canonical evaluator ID; no evidence/scope change.'),
 dict(evaluator_id='/root/e01_001_main/general_writing',message='The assigned candidate and permitted context are usable. I have completed the general-writing assessment within the supplied scientific-evidence scope and am preparing the JSON review; no consequential source conflict or missing material arose.',handling='Await actual completion message and review file; this update is not receipt.')]
r['request_exact_decoded_text_check']='request.md UTF-8 bytes decoded exactly equal task.request, including final LF.'
r['runtime_identity_limit']='Collaboration API exposes canonical task names as evaluator IDs; no additional opaque session UUID exposed. Requested model/reasoning/fork settings recorded from actual launches; unavailable runtime settings not inferred.'
write_json(p,r)
