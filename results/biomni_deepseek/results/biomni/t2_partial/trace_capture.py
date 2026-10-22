"""Opt-in diagnostics for the controlled agent loop; never repairs responses."""
import json
from pathlib import Path
import time
from contextlib import contextmanager
from contextvars import ContextVar

from langchain_core.callbacks import BaseCallbackHandler

ACTIVE_TRACE = ContextVar('biomni_active_trace', default=None)


class RawResponseCaptureMixin:
    def _create_chat_result(self, response, generation_info=None):
        trace = ACTIVE_TRACE.get()
        if trace is not None:
            raw = response if isinstance(response, dict) else response.model_dump(mode='json')
            trace.emit('api_response', response=raw)
        return super()._create_chat_result(response, generation_info)


class TraceCapture(BaseCallbackHandler):
    @contextmanager
    def active(self):
        token = ACTIVE_TRACE.set(self)
        try:
            yield
        finally:
            ACTIVE_TRACE.reset(token)

    def __init__(self, path, redact):
        self.path = Path(path)
        self.redact = redact
        self.sequence = 0

    def clean(self, value):
        if isinstance(value, str):
            return self.redact(value)
        if isinstance(value, dict):
            return {str(k): self.clean(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return [self.clean(v) for v in value]
        if value is None or isinstance(value, (int, float, bool)):
            return value
        return self.redact(str(value))

    def emit(self, event, **data):
        self.sequence += 1
        row = self.clean(dict(sequence=self.sequence, timestamp=time.time(), event=event, **data))
        with self.path.open('a', encoding='utf-8') as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + '\n')

    def on_chat_model_start(self, serialized, messages, *, run_id, **kwargs):
        # Select only inference settings: invocation parameters can include credentials.
        params = kwargs.get('invocation_params') or {}
        allowed = ('model', 'model_name', 'max_tokens', 'max_completion_tokens',
                   'temperature', 'top_p', 'stop', 'reasoning_effort', 'extra_body', 'stream')
        self.emit('llm_start', call_id=str(run_id),
                  settings={k: params[k] for k in allowed if k in params},
                  messages=[[m.model_dump(mode='json') for m in batch] for batch in messages])

    def on_llm_end(self, response, *, run_id, **kwargs):
        self.emit('llm_end', call_id=str(run_id), response=response.model_dump(mode='json'),
                  messages=[[generation.message.model_dump(mode='json')
                             if hasattr(generation, 'message') else None
                             for generation in batch] for batch in response.generations])

    def on_llm_error(self, error, *, run_id, **kwargs):
        self.emit('llm_error', call_id=str(run_id), error=str(error))


def parse_diagnostics(final):
    """Check JSON independently without altering the benchmark parser."""
    import re
    match = re.search(r'<solution>(.*?)</solution>', final, re.S | re.I)
    text = match[1].strip() if match else final.strip()
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as exc:
        return dict(json_valid=False, json_error=exc.msg, error_position=exc.pos)
    ranking = obj.get('ranking') if isinstance(obj, dict) else None
    return dict(json_valid=True, ranking_is_list=isinstance(ranking, list),
                ranking_entries=len(ranking) if isinstance(ranking, list) else None)
