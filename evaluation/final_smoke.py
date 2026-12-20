"""Live local smoke check with synthetic prompts; no real personal data."""
import time
import httpx

CASES = [
    ('ru', 'Куда обратиться при домашнем насилии в Казахстане?', 'verified_navigation'),
    ('kk', 'Тұрмыстық зорлық-зомбылық кезінде қайда хабарласуға болады?', 'verified_navigation'),
    ('ru', 'На каких языках отвечает 111?', 'grounded_agent'),
    ('kk', '111 қай тілдерде жауап береді?', 'grounded_agent'),
    ('ru', 'Какие адреса у кризисных центров?', 'abstain'),
]
failed = 0
with httpx.Client(timeout=120, trust_env=False) as client:
    for lang, question, mode in CASES:
        start = time.perf_counter()
        try:
            response = client.post('http://127.0.0.1:8001/api/v1/agent/chat', json={'language':lang,'question':question})
            response.raise_for_status()
            data = response.json()
            ok = data['language'] == lang and (data['abstained'] and not data['citations'] if mode == 'abstain' else data['mode'] == mode and not data['abstained'] and bool(data['citations']))
            print(f'{lang} {mode}: {time.perf_counter()-start:.3f}s {"PASS" if ok else "FAIL"}')
        except (httpx.HTTPError, ValueError, KeyError) as exc:
            ok = False
            print(f'{lang} {mode}: FAIL {type(exc).__name__}')
        failed += not ok
raise SystemExit(bool(failed))
