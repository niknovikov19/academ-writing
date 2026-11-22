"""Retain visible messages and tool activity; never export reasoning or encrypted inputs."""
import json
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

RECORDS = Path(__file__).resolve().parent
PREFIX = '/root/c02_002'

def clean(value):
    if isinstance(value, str):
        return re.sub(r'gAAAA[A-Za-z0-9_=-]+', '[encrypted payload omitted]', value)
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()
                if k not in ('encrypted_content', 'internal_chat_message_metadata_passthrough')}
    if isinstance(value, list):
        return [clean(v) for v in value
                if not (isinstance(v, dict) and v.get('type') in ('reasoning', 'encrypted_content'))]
    return value

summary = []
for path in Path('C:/Users/aleks/.codex/sessions').rglob('*.jsonl'):
    with path.open(encoding='utf-8') as f:
        try:
            header = json.loads(next(f))['payload']
        except (StopIteration, KeyError, ValueError):
            continue
        spawn = header.get('source', {}).get('subagent', {}).get('thread_spawn', {}) if isinstance(header.get('source'), dict) else {}
        agent_path = spawn.get('agent_path', '')
        if agent_path not in (PREFIX + '_main', PREFIX + '_writer') and not agent_path.startswith(PREFIX + '_main/'):
            continue
        events, settings, completions = [], [], []
        for line in f:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            p = row.get('payload', {})
            if row.get('type') == 'turn_context':
                settings.append({'model': p.get('model'), 'reasoning_effort': p.get('effort')})
            elif row.get('type') == 'response_item':
                kind = p.get('type')
                if kind == 'message' and p.get('role') == 'assistant' and p.get('phase', p.get('channel')) in ('commentary', 'final', 'final_answer'):
                    item = {k: p[k] for k in ('type', 'role', 'channel', 'phase', 'content') if k in p}
                    if p.get('phase', p.get('channel')) in ('final', 'final_answer'):
                        completions.append(item)
                elif kind == 'agent_message':
                    item = {k: p[k] for k in ('type', 'author', 'recipient', 'content') if k in p}
                elif kind in ('function_call', 'function_call_output', 'custom_tool_call', 'custom_tool_call_output'):
                    item = {k: p[k] for k in ('type', 'name', 'call_id', 'arguments', 'input', 'output') if k in p}
                else:
                    continue
                events.append({'timestamp': row.get('timestamp'), 'item': clean(item)})
        name = 'main' if agent_path == PREFIX + '_main' else ('writer' if agent_path == PREFIX + '_writer' else agent_path[len(PREFIX + '_main/'):].replace('/', '__'))
        write_json(RECORDS / (name + '-runtime.json'), {
            'agent_path': agent_path, 'thread_id': header['id'], 'settings': settings,
            'events': events,
            'scope': 'Visible assistant messages, plaintext delegation and tool activity only. No reasoning, system/developer prompts or encrypted content. Not a consumed-context audit.'
        })
        write_json(RECORDS / (name + '-completion.json'), clean(completions))
        summary.append({'agent_path': agent_path, 'thread_id': header['id'], 'settings': settings,
                        'event_count': len(events), 'completion_count': len(completions)})
write_json(RECORDS / 'runtime-summary.json', summary)
print(json.dumps(summary, indent=2))
