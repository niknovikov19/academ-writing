from pathlib import Path
import sys
WF=Path('D:/WORK/Salvador/repo/writing');sys.path.insert(0,str(WF/'tools'))
from records import read_json,write_json
p=WF/'tests/runs/E01-002/workspace/work/E01-002/evaluation-execution.json'
d=read_json(p)
d['events'].append({'event':'worker progress message','worker':'/root/e01_002_main/general_writing','message':'All assigned sources are usable. I am completing the general-writing review at statement level; no additional material is needed within the stated evidence scope.'})
write_json(p,d)
