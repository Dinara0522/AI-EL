# Final integration candidate

Changes: bilingual contact-intent guard fix; narrow verified navigation route for general domestic-violence contact questions; explicit response mode; Kazakh-character detection in the mobile chat; citation metadata display; local HTTP allowed in Android profile only (debug already allowed). The navigation route requires both exact indexed records and does not call Qwen or E5. Other supported questions retain the native tool-calling agent. No changes to the curated corpus or historical evaluation. Compact generation remains opt-in; leave it off until measured.

Validation: 59 backend tests passed, 1 skipped (E5 weights unavailable in this environment). The five added cases cover Russian/Kazakh navigation, unsafe extra requests, and altered evidence. Actual Qwen inference, Flutter build/tests, end-to-end latency and independent human evaluation remain to be verified on the user's machine. No new model quality scores are claimed.

Known limitations: protective-order guidance is absent from the reviewed corpus; do not fabricate it. Location sharing from the original proposal is not implemented. SOS opens a user-confirmed dialer, not dispatch. The fixed demo PIN and Android FLAG_SECURE are not production privacy guarantees. The language heuristic is limited; select the UI language manually if necessary. Android release networking is not configured for the local HTTP demo. Do not enter real survivor data. Official source freshness has not been independently rechecked in this update.

## Windows demo

Keep the existing local llama server running. Stop FastAPI, then from backend run:

```powershell
$env:AI_EL_LLM_MODEL = 'local-qwen'
$env:AI_EL_LLM_PORT = '18743'
Remove-Item Env:AI_EL_COMPACT_GENERATION -ErrorAction SilentlyContinue
.\.venv\Scripts\python.exe -m app.seed
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Use the actual existing llama port/alias if different. In another terminal run `python ..\evaluation\final_smoke.py` from backend using the virtual environment. This measures live HTTP latency and checks modes and citations; it does not replace human review. In mobile/app run flutter test and flutter run -d emulator-5554. Test calculator, lock, language, SOS confirmation without placing a call, and both navigation and agent chat. Do not publish until checked. Preserve teammate changes and historical evaluation files.
