import sys
from pathlib import Path
sys.path.insert(0, 'D:/WORK/Salvador/repo/writing/tools')
from records import read_json, write_json, check_task
from assignment import text_digest
work = Path(__file__).resolve().parent
workspace = work.parent.parent
dispatch = read_json(work / 'evaluation-dispatch.json')
def digest(path):
    path = Path(path)
    if not path.is_absolute():
        path = workspace / path
    return text_digest(path.read_text(encoding='utf-8'))
result = {'saved_task': check_task(work/'task.json', work/'input-candidate.json', workspace), 'packets': []}
for packet in dispatch['packets']:
    for field in ['assignment', 'context', 'profile', 'candidate_binding']:
        assert digest(packet[field]) == packet[field + '_sha256_lf'], field
    candidate = read_json(packet['candidate_binding'])
    assert digest(candidate['path']) == packet['candidate_sha256_lf'] == candidate['content_sha256_lf']
    context = read_json(packet['context'])
    assert context['reading']['allowed_sources'] == packet['allowed_sources']
    for binding in packet['source_bindings']:
        assert digest(binding['path']) == binding['content_sha256_lf'], binding['path']
    result['packets'].append({'profile_id': packet['profile_id'], 'all_pinned_identities_unchanged': True, 'allowed_set_unchanged': True})
write_json(work/(sys.argv[1] if len(sys.argv) > 1 else 'evaluation-identity-check.json'), result)
print(result)
