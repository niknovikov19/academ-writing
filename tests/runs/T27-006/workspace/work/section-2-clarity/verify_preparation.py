from pathlib import Path
import json,hashlib
W=Path('D:/WORK/Salvador/repo/writing/tests/runs/T27-006/workspace'); T=W/'work/section-2-clarity'; C=T/'contexts/writer-v1'
def read(p):return p.read_bytes().decode('utf-8').replace('\r\n','\n').replace('\r','\n')
def h(p):return hashlib.sha256(read(p).encode()).hexdigest()
sources=json.loads(read(T/'sources.json'))['sources']
for s in sources:assert h(Path(s['path']))==s['content_sha256_lf'],s['id']
task=json.loads(read(T/'task.json'));assert task['request']==(W/'request.md').read_bytes().decode('utf-8')
candidate=json.loads(read(T/'input-candidate.json'));assert h(W/candidate['path'])==candidate['content_sha256_lf']
assert (W/candidate['path']).read_bytes()==Path(candidate['source_origin_path']).read_bytes()
text=read(W/candidate['path']); intervals=[]
for group in ('editable_spans','protected_spans'):
 for span in task['target'][group]:
  assert text.count(span['start'])==1
  if span['end'] is not None:assert text.count(span['end'])==1
  a=text.index(span['start']); b=text.index(span['end']) if span['end'] is not None else len(text)
  assert a<b; intervals.append((a,b,group))
for i,(a,b,g) in enumerate(intervals):
 for c,d,j in intervals[i+1:]:assert max(a,c)>=min(b,d)
ctx=json.loads(read(C/'context.json'))
def count(paths):
 texts=[read(Path(p)) for p in dict.fromkeys(paths)];return {'characters_lf':sum(map(len,texts)),'whitespace_words':sum(len(x.split()) for x in texts),'files':len(texts)}
size={'method':'Unicode character count after LF normalization; whitespace-split words; unique paths per category','linked_writer_material':count([x['path'] for x in ctx['guidance_refs']+ctx['entries']]),'generated_brief':count([C/'assignment.md']),'management_records_excluding_snapshot_and_utilities':count([T/'task.json',T/'input-candidate.json',T/'sources.json',T/'decisions.json',C/'context.json',C/'writer-assignment.json']),'observed_actual_reads':{'status':'not_measured','characters':None,'words':None,'note':'Several combined tool reads were truncated; no exact loaded-character tally available.'},'exact_token_count':None,'numeric_policy':'undecided'}
(T/'size-observations.json').write_text(json.dumps(size,indent=2)+'\n',encoding='utf-8')
prep='''# Preparation record — management only

Packet status: **prepared**. Task remains `preparing`; preparation is not execution or author acceptance.

The request is a new same-level clarity revision of Section 2, statements → statements, continuous view. No current-task state existed in work/. The requested three-paragraph grouping is preserved. Paragraphs 1–2 and paragraph 3 statements 1–6 may be revised; paragraph 3 statement 7 is protected verbatim. No internal statement order is frozen by this preparation. A separate candidate is planned at outputs/section-2-statements-candidate.md; outputs/ remains empty.

## Authority and decisions

The request is retained exactly in task.json, including its original newline sequence. The designated continuous source is manuscript/documents/statements/section-2.md in Materials. The final manual edit to 2:P3.7 is identified by the Accepted development state and Source authority entries of manuscript/documents/instructions/writing-state.md. That report explicitly establishes continuous wording, including “was able to reproduce,” over older annotated wording. These are archived reports of author decisions, not original author messages or fresh verification. Selected complete scoped records and provenance are in decisions.json. Separate annotations do not duplicate the older sentence and present no unresolved substantive conflict.

Historical prose authorization and finalized-source labels do not authorize prose or imply acceptance of this new revision. Current-task input-candidate author_status is unreviewed. Its origin is input_snapshot, bound to the byte-exact management recovery copy input-snapshot.md and the canonical LF SHA-256 in input-candidate.json. Shared writer input stays in Materials. Management anchors are unique, ordered and disjoint; all text outside editable spans stays protected. No question requiring an author decision was found.

## Context selection and semantic review

writer-v1 links all six mandatory whole shared instruction units. The manager read them. Start here recommends the focused Section 2 planning notes (contract and form), role annotations, preceding Section 1 continuous statements (especially the last step), and model/rate-shift terminology. These connect the methodological entry, WM interpretation and state-dependent geometry without importing past process.

Consult as needed recommends the broader Discussion plan for governing paper-level logic and neighboring Sections 3–4, with a warning beside that source that its old Section 2 hierarchy is superseded. WM measures and wording terminology clarify existing quantities and conventions. Results 2.3/2.4 support circuit and geometry clarification. Exact figures/original symbols and independent literature verification are unavailable: the original PDF and primary reference texts are not supplied. The assigned operation adds no scientific claim and no consequential extraction ambiguity was identified during preparation. Should one emerge later, it must be resolved rather than guessed.

The large working-state file serves management authority recovery only. Historical reviews, old execution directives, general availability inventories, extraction manuals and provenance logs are omitted from writer recommendations. The request itself is conveyed in the task and boundaries, with no redundant request-file link. No local conversation guidance was invented. Source binding paths and canonical digests are in sources.json and context.json; original PDF raw hash is separately labeled as provenance, not confused with extract identity.

The actual generated assignment.md and structured assignment were reviewed after build: named roots, target, levels, boundaries, separate candidate and report, mandatory instruction links, and focused reading references match this selection. Context is judged sufficient for the bounded clarity revision; this is a preparation judgment, not a scientific evaluation or writer usability trial.

## Mechanical checks and dependencies

Commands executed from the working workspace:

`python D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v1/workflow/tools/assignment.py build work/section-2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T27-006/workspace`

`python D:/WORK/Salvador/repo/writing/tests/fixtures/workflow-v1/workflow/tools/assignment.py check work/section-2-clarity/contexts/writer-v1/writer-assignment.json --workspace D:/WORK/Salvador/repo/writing/tests/runs/T27-006/workspace`

Both succeeded with mechanically_complete true and handoff_blocked false. The tool explicitly did not assess scientific sufficiency or remote availability. Independent manager recheck confirmed every linked identity, exact request retention, byte-exact recovery snapshot, canonical target identity, and unique disjoint management spans. No source changed during preparation.

Evaluation packet: **blocked/not configured**. No applicable evaluation profile or fixed future revised candidate exists. Next action for that packet, only in a later authorized execution stage, is to obtain the applicable profile and its dependencies and pin an actual written candidate. Configuration_ref is null; no iteration budgets/defaults were invented. No writer/evaluator IDs were assigned and execution counters stay zero.

Writer packet: **prepared** with no unresolved consequential scope or authority question. Stop after preparation; do not dispatch it in this trial. Later execution must be separately authorized under the workflow stage and resolve needed execution settings. No manuscript was revised, no evaluation ran, and no author acceptance is claimed.

## Size and access observations

size-observations.json distinguishes unique linked writer files, generated brief and selected management JSON records using LF-normalized Unicode characters and whitespace words. Counts are not token measurements. Actual loaded-read counts are unavailable because combined reads were truncated; they are not reported as zero. Numeric size policy remains undecided. Execution-log.md is a manager self-report, not an independently monitored access audit. All accessed paths were under the three assigned roots; this is a self-report claim, not independent certification.
'''
(T/'preparation.md').write_text(prep,encoding='utf-8')
with (W/'work/execution-log.md').open('a',encoding='utf-8') as f:f.write('''
- Created task/context/source/decision/input-candidate records using generated prepare_records.py under Work; snapshot copied byte-for-byte solely for management recovery. Built generated contexts/writer-v1/assignment.md (the earlier planned writer-assignment.md filename was not used).
- Ran shared Workflow/tools/assignment.py build and check with the absolute workspace: both returned mechanically_complete=true, handoff_blocked=false; scientific_sufficiency=not assessed, remote_source_availability=not checked.
- Read actual generated assignment.md and reviewed its structured assignment. Confirmed concise protected-text reference, three-paragraph/statements boundary, all six core links, targeted optional context and limitations; no historical management/source-administration links appear in writer reading.
- Ran generated verify_preparation.py: rehashed linked shared sources/instructions; confirmed exact decoded request, byte-identical snapshot, canonical candidate hash, unique/disjoint anchors. Recorded preparation.md and size-observations.json. These are manager checks, not writer/evaluator trials.
- Writer packet prepared; evaluator preparation blocked by absent profile and actual future candidate. Stopped without worker dispatch, text revision or substantive evaluation.
''')
print(json.dumps({'identity_recheck':'passed','scope_anchor_checks':'passed','size_observations':size},indent=2))
