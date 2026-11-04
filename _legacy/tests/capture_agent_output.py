"""Export observable assistant messages and tool events from one local session.

Exclude reasoning, system/developer prompts, unrelated sessions and duplicate UI events.
The selected runtime log is read-only. This does not launch or steer an agent.
"""
import argparse
import hashlib
import json
from pathlib import Path


def export(source, records, agent):
    raw = source.read_bytes()
    rows = [json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
    meta = next(r['payload'] for r in rows if r['type'] == 'session_meta')
    identity = meta.get('source', {}).get('subagent', {}).get('thread_spawn', {}).get('agent_path')
    if identity != agent:
        raise ValueError('Session agent identity does not match requested agent')
    destination = records / 'direct-output.jsonl'
    if destination.exists():
        raise ValueError('Refusing to overwrite direct output')
    selected = []
    for line, row in enumerate(rows, 1):
        payload = row.get('payload', {})
        kind = payload.get('type')
        if row['type'] != 'response_item':
            continue
        if kind == 'message':
            if payload.get('role') != 'assistant' or payload.get('phase') not in ('commentary', 'final_answer'):
                continue
            keys = ('type', 'role', 'phase', 'content')
        elif kind in ('custom_tool_call', 'custom_tool_call_output', 'function_call', 'function_call_output'):
            keys = ('type', 'name', 'call_id', 'input', 'arguments', 'output')
        else:
            continue
        selected.append({'source_line': line, 'timestamp': row.get('timestamp'),
                         'payload': {k: payload[k] for k in keys if k in payload}})
    records.mkdir(parents=True, exist_ok=True)
    destination.write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in selected), encoding='utf-8')
    evidence = {'agent': agent, 'session_id': meta['id'], 'source_path': str(source),
                'source_sha256_raw': hashlib.sha256(raw).hexdigest(), 'exported_events': len(selected),
                'source_records': len(rows), 'scope': 'Assistant commentary/final messages and tool calls/results only; no reasoning or system/developer context.',
                'limitations': 'Post-run export of locally recorded events, not a filesystem audit. Tool results can be truncated. Commands show requested reads, not exact consumed model context.'}
    (records / 'direct-output-provenance.json').write_text(json.dumps(evidence, indent=2) + '\n', encoding='utf-8')
    lines = ['# Observable main-agent output', '', evidence['scope'], '', evidence['limitations'], '']
    for event in selected:
        p = event['payload']
        lines += ['## Source line {}: {}'.format(event['source_line'], p.get('phase', p['type'])), '']
        if p['type'] == 'message':
            for block in p.get('content', []):
                if block.get('type') in ('output_text', 'text'):
                    lines += [block.get('text', ''), '']
        else:
            lines += ['~~~~text', json.dumps(p, ensure_ascii=False, indent=2), '~~~~', '']
    (records / 'direct-output.md').write_text('\n'.join(lines), encoding='utf-8')
    return evidence


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--session-file', type=Path, required=True)
    parser.add_argument('--records', type=Path, required=True)
    parser.add_argument('--agent', required=True)
    a = parser.parse_args()
    print(json.dumps(export(a.session_file, a.records, a.agent), indent=2))
