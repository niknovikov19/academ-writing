from pathlib import Path
import sys
W=Path('D:/WORK/Salvador/repo/writing'); S=W/'tests/runs/C01-001/workspace'; B=S/'work/C01-001'; sys.path.insert(0,str(W/'tools'))
from records import read_json,write_json
from assignment import text_digest
def h(p): return text_digest(p.read_text(encoding='utf-8'))
for profile in ['general-writing','discussion-structure']:
 D=B/'contexts'/('eval-1-'+profile); p=D/'assignment.md'; text=p.read_text(encoding='utf-8'); text=text.replace('- `C01-001-candidate-01` — Section 2 candidate: `Work: outputs/candidate-01.md`.','- `C01-001-candidate-01` — Section 2 candidate named above.'); p.write_text(text,encoding='utf-8'); pre=read_json(D/'precheck.json'); pre['assignment_sha256_lf']=h(p); write_json(D/'precheck.json',pre)
