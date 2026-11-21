"""Preserve visible local runtime records only; exclude reasoning and privileged inputs."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / 'tools'))
from records import write_json

RECORDS = Path(__file__).resolve().parent
PREFIX = '/root/p01_001_main'
LIMITS = ('Visible assistant messages and tool calls/results only. Hidden reasoning, system/developer messages '
          'and encrypted content excluded. Incoming launch contents may be encrypted; exact retained launch '
          'copies are separate. This is not a complete filesystem-access or consumed-context audit.')


def clean(value):
    if isinstance(value, str) and value.startswith('gAAAA'):
        return '[encrypted content excluded]'
    if isinstance(value, dict):
        result = {}
        for k, v in value.items():
            if k in ('reasoning', 'internal_chat_message_metadata_passthrough'):
                continue
            if 'encrypted' in k.lower():
                result[k] = '[excluded]'
                continue
            if k == 'arguments' and isinstance(v, str):
                try:
                    result[k] = json.dumps(clean(json.loads(v)), ensure_ascii=False)
                    continue
                except ValueError:
                    pass
            result[k] = clean(v)
        return result
    if isinstance(value, list):
        return [clean(v) for v in value]
    return value


summary = {}
for path in sorted(Path('C:/Users/aleks/.codex/sessions/2026/11/05').glob('*.jsonl')):
    raw = path.read_bytes()
    lines = raw.decode('utf-8').splitlines()
    if not lines:
        continue
    meta = json.loads(lines[0]).get('payload', {})
    source = meta.get('source')
    spawn = source.get('subagent', {}).get('thread_spawn', {}) if isinstance(source, dict) else {}
    agent = spawn.get('agent_path', '')
    if not (agent == PREFIX or agent.startswith(PREFIX + '/')):
        continue
    role = 'main' if agent == PREFIX else agent[len(PREFIX) + 1:].replace('/', '-')
    session = {k: meta.get(k) for k in ('id', 'cwd', 'model_provider')}
    session.update(agent_path=agent, source=source)
    items, settings, calls, launches, truncations = [], [], Counter(), [], []
    final = []
    usage = None
    for number, line in enumerate(lines, 1):
        try:
            record = json.loads(line)
        except ValueError:
            continue  # An in-progress final line will be read on the next capture.
        payload = record.get('payload', {})
        if record.get('type') == 'turn_context':
            value = {'source_line': number, 'timestamp': record.get('timestamp'),
                     'model': payload.get('model'), 'effort': payload.get('effort')}
            if not settings or (value['model'], value['effort']) != (settings[-1]['model'], settings[-1]['effort']):
                settings.append(value)
        if record.get('type') == 'event_msg' and payload.get('type') == 'token_count':
            usage = payload.get('info', {}).get('total_token_usage')
        if record.get('type') != 'response_item':
            continue
        kind = payload.get('type')
        visible = kind in ('function_call', 'function_call_output', 'custom_tool_call', 'custom_tool_call_output')
        if kind == 'message':
            phase = payload.get('phase') or payload.get('channel')
            visible = payload.get('role') == 'assistant' and phase in ('commentary', 'final', 'final_answer')
            if visible and phase in ('final', 'final_answer'):
                final += [clean(x.get('text', '')) for x in payload.get('content', []) if x.get('type') == 'output_text']
        if not visible:
            continue
        entry = {'source_line': number, 'timestamp': record.get('timestamp'), 'payload': clean(payload)}
        items.append(entry)
        if kind in ('function_call', 'custom_tool_call'):
            name = payload.get('name', '')
            calls[name] += 1
            if name.split('.')[-1] == 'spawn_agent':
                arguments = payload.get('arguments', payload.get('input', '{}'))
                try:
                    arguments = json.loads(arguments) if isinstance(arguments, str) else arguments
                except ValueError:
                    arguments = {'unparsed': arguments}
                launches.append({'source_line': number, 'timestamp': record.get('timestamp'), 'arguments': clean(arguments)})
        if kind.endswith('_output') and any(s in json.dumps(entry, ensure_ascii=False).lower()
                                           for s in ('warning: truncated output', 'output truncated', 'tokens truncated')):
            truncations.append(number)
    value = {'source_path': str(path), 'source_sha256_raw': hashlib.sha256(raw).hexdigest(),
             'session': session, 'runtime_settings': settings, 'limits': LIMITS, 'items': items}
    write_json(RECORDS / (role + '-runtime.json'), value)
    api_path = RECORDS / (role + '-api-output.json')
    api_truncated = None
    if api_path.is_file():
        api_result = json.loads(api_path.read_text(encoding='utf-8'))
        api_data = json.loads(api_result['content'][0]['text'])
        api_truncated = api_data.get('truncated')
        api_final = [item['text'] for turn in reversed(api_data.get('turns', [])) for item in turn.get('items', [])
                     if item.get('type') == 'agentMessage' and item.get('phase') == 'final_answer']
        if api_final:
            final = api_final
    if final:
        (RECORDS / (role + '-final.md')).write_bytes(('\n\n'.join(final) + '\n').encode('utf-8'))
    summary[role] = {'session': session, 'runtime_settings': settings, 'captured_items': len(items),
                     'tool_calls': dict(calls), 'spawn_calls': launches,
                     'tool_truncation_source_lines': truncations, 'observed_total_token_usage': usage,
                     'api_turns_truncated': api_truncated,
                     'usage_note': 'Runtime-reported totals; not an independently verified bill or context-size measurement.'}
write_json(RECORDS / 'runtime-summary.json', summary)
if 'main' in summary:
    parent_id = summary['main']['session']['source']['subagent']['thread_spawn']['parent_thread_id']
    for parent_path in Path('C:/Users/aleks/.codex/sessions').rglob('*' + parent_id + '.jsonl'):
        with parent_path.open(encoding='utf-8') as stream:
            for number, line in enumerate(stream, 1):
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                payload = event.get('payload', {})
                if event.get('type') != 'response_item' or payload.get('type') not in ('function_call', 'custom_tool_call'):
                    continue
                if payload.get('name', '').split('.')[-1] != 'spawn_agent':
                    continue
                arguments = payload.get('arguments', payload.get('input', '{}'))
                try:
                    arguments = json.loads(arguments) if isinstance(arguments, str) else arguments
                except ValueError:
                    continue
                if arguments.get('task_name') == 'p01_001_main':
                    message = arguments.get('message', '')
                    encrypted = isinstance(message, str) and message.startswith('gAAAA')
                    exact = None if encrypted else message == (RECORDS / 'main-launch.md').read_text(encoding='utf-8')
                    write_json(RECORDS / 'main-parent-spawn.json', {'source_path': str(parent_path),
                        'source_line': number, 'timestamp': event.get('timestamp'), 'arguments': clean(arguments),
                        'matches_retained_launch': exact,
                        'launch_comparison_limit': 'Incoming message is encrypted in the local parent record; no byte comparison is possible.' if encrypted else None})
print(json.dumps({role: {'agent_path': data['session']['agent_path'], 'id': data['session']['id'],
                        'settings': data['runtime_settings'], 'visible_items': data['captured_items']}
                  for role, data in summary.items()}, indent=2))
