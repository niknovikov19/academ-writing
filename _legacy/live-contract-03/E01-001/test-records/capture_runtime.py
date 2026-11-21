"""Export only visible runtime messages/calls for this trial, not hidden inputs."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

HERE = Path(__file__).resolve().parent
PREFIX = '/root/e01_001_main'

def clean(value):
    if isinstance(value, str):
        return '[encrypted content excluded]' if value.startswith('gAAAA') else value
    if isinstance(value, list):
        return [clean(v) for v in value]
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key in ('reasoning', 'internal_chat_message_metadata_passthrough'):
                continue
            if 'encrypted' in key.lower():
                result[key] = '[excluded]'
            elif key == 'arguments' and isinstance(item, str):
                try:
                    result[key] = json.dumps(clean(json.loads(item)), ensure_ascii=False)
                except ValueError:
                    result[key] = clean(item)
            else:
                result[key] = clean(item)
        return result
    return value

summary = {}
for path in Path('C:/Users/aleks/.codex/sessions').rglob('*.jsonl'):
    with path.open(encoding='utf-8') as stream:
        first = stream.readline()
        try:
            meta = json.loads(first)['payload']
        except (ValueError, KeyError):
            continue
        source = meta.get('source')
        spawn = source.get('subagent', {}).get('thread_spawn', {}) if isinstance(source, dict) else {}
        agent = spawn.get('agent_path', '')
        if not (agent == PREFIX or agent.startswith(PREFIX + '/')):
            continue
        role = 'main' if agent == PREFIX else agent[len(PREFIX) + 1:].replace('/', '-')
        items, settings, launches, completions, truncated = [], [], [], [], []
        for number, line in enumerate(stream, 2):
            try:
                record = json.loads(line)
            except ValueError:
                continue
            payload = record.get('payload', {})
            kind = payload.get('type')
            if record['type'] == 'turn_context':
                setting = dict(model=payload.get('model'), effort=payload.get('effort'))
                if setting not in settings:
                    settings.append(setting)
            if record['type'] != 'response_item':
                continue
            phase = payload.get('phase') or payload.get('channel')
            visible = kind in ('function_call', 'function_call_output', 'custom_tool_call', 'custom_tool_call_output')
            visible |= kind == 'message' and payload.get('role') == 'assistant' and phase in ('commentary', 'final', 'final_answer')
            if not visible:
                continue
            item = dict(source_line=number, timestamp=record.get('timestamp'), payload=clean(payload))
            items.append(item)
            if kind == 'message' and phase in ('final', 'final_answer'):
                text = '\n'.join(v.get('text', '') for v in payload.get('content', []) if v.get('type') == 'output_text')
                completions.append(dict(timestamp=record.get('timestamp'), text=text))
            if kind in ('function_call', 'custom_tool_call') and payload.get('name', '').split('.')[-1] == 'spawn_agent':
                arguments = payload.get('arguments', payload.get('input', '{}'))
                try:
                    arguments = json.loads(arguments) if isinstance(arguments, str) else arguments
                except ValueError:
                    arguments = {'unparsed': clean(arguments)}
                launches.append(dict(timestamp=record.get('timestamp'), arguments=clean(arguments)))
            if kind.endswith('_output') and 'truncated output' in json.dumps(item, ensure_ascii=True).lower():
                truncated.append(number)
        write_json(HERE / (role + '-runtime.json'), dict(session_id=meta['id'], agent_path=agent,
            source_path=str(path), runtime_settings=settings, items=items, completions=completions,
            limits='Visible assistant messages and calls/results only; no hidden reasoning, privileged inputs or encrypted launch text. Not a complete access or consumed-context audit.'))
        if completions:
            (HERE / (role + '-completion.md')).write_bytes(('\n\n'.join(c['text'] for c in completions) + '\n').encode('utf-8'))
        summary[role] = dict(session_id=meta['id'], agent_path=agent, runtime_settings=settings,
            spawn_calls=launches, completion_timestamps=[c['timestamp'] for c in completions],
            truncated_output_source_lines=truncated, captured_items=len(items))
write_json(HERE / 'runtime-summary.json', summary)
print(json.dumps({role: dict(session_id=v['session_id'], settings=v['runtime_settings'], visible_items=v['captured_items'])
                  for role, v in summary.items()}, indent=2))
