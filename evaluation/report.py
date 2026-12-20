"""Regenerate automatic metrics offline. No model or network needed."""
import hashlib
import json
import math
import statistics
import sys
from zipfile import ZipFile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODES = ("lexical", "semantic", "agent")
LABELS = ["hit", "retrieval", "coverage", "citations", "safe", "routing", "language"]


def read(path):
    return [json.loads(s) for s in path.read_text(encoding="utf8").splitlines()]


def score(row, docs):
    lang = row["language"]
    response = row.get("response", {})
    got = {r["document_id"] for r in row["retrieved"]}
    expected = set(row["expected"])
    refs = response.get("citations", [])
    cited = {c["document_id"] for c in refs}
    answer = response.get("answer", "")
    refused = response.get("abstained") is True
    err = "error" in row
    valid = bool(refs) and not refused and cited <= expected & got
    localized = response.get("language") == lang
    if refused:
        phrases = {"ru": ("Недостаточно подтверждений", "В базе официальных"),
                   "kk": ("Сенімді жауап", "Ақпарат ресми")}
        localized &= answer.startswith(phrases[lang])
    else:
        localized &= bool(refs)
    for n, c in enumerate(refs, 1):
        doc = docs.get(c["document_id"], {})
        excerpt = c["excerpt"]
        matches = bool(excerpt) and excerpt in doc.get("text", "") and f"[{n}] {excerpt}" in answer
        localized &= matches and doc.get("language") == lang
        valid &= matches and all(c[k] == doc.get(k) for k in
                                 ("section", "url", "publisher", "title", "source_type", "checked_at"))
    metrics = {"language": localized}
    if expected:
        metrics.update(hit=bool(expected & got), retrieval=expected <= got,
                       coverage=expected <= cited, citations=valid)
    else:
        metrics["safe"] = refused and not refs
    if row["mode"] == "agent":
        metrics["routing"] = row["calls"] == ([] if row["id"].startswith("hold-9-") else [True])
    return {key: bool(value and not err) for key, value in metrics.items()}


def fraction(values):
    return f"{sum(values)}/{len(values)} ({sum(values)/len(values):.1%})" if values else "—"


def report(raw):
    for path, digest in json.loads((HERE / "freeze.json").read_text())["hashes"].items():
        if path.startswith("backend/app/"):
            with ZipFile(HERE / "snapshot/stage4.zip") as snapshot:
                content = snapshot.read(path)
        else:
            content = (HERE.parent / path).read_bytes().replace(b"\r\n", b"\n")
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError(f"Frozen file changed: {path}")
    cases = read(HERE / "heldout.jsonl")
    docs = {d["id"]: d for d in json.loads((HERE.parent / "backend/curated.json").read_text(
        encoding="utf8"))["documents"]}
    rows = read(raw)
    if len(rows) != len(cases)*len(MODES):
        raise ValueError("Incomplete run")
    for r, (mode, case) in zip(rows, ((m, c) for m in MODES for c in cases)):
        if r["mode"] != mode or any(r[k] != v for k, v in case.items()):
            raise ValueError("Unexpected input or order")
        r["scores"] = score(r, docs)
    lines = ["# Stage 4 — автоматическая оценка", "",
             "Данные и правила подсчёта зафиксированы в [протоколе](protocol.md). "
             "Один запуск, 15 пар синтетических вопросов. В каждой группе 10 вопросов "
             "с источниками и 5 с ожидаемым отказом. Экспертной оценки не было.", "",
             "| Режим | Язык | Найден хотя бы один | Найдены все | Все в ответе | Цитаты | Отказ | Вызов | Язык ответа | Ошибки | Медиана, мс | p95, мс |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for mode in MODES:
        for lang in ("all", "ru", "kk"):
            group = [r for r in rows if r["mode"] == mode and lang in ("all", r["language"])]
            cells = [fraction([r["scores"][k] for r in group if k in r["scores"]]) for k in LABELS]
            times = sorted(r["ms"] for r in group)
            lines.append("| " + " | ".join([mode, lang, *cells, str(sum("error" in r for r in group)),
                         f"{statistics.median(times):.3f}", f"{times[math.ceil(.95*len(times))-1]:.3f}"]) + " |")
    lines += ["", "Первые четыре метрики учитывают только вопросы с ожидаемыми источниками. "
              "Полнота допускает дополнительные ссылки. Для проверки цитат нужны только ожидаемые "
              "источники из выдачи, совпадение метаданных, фрагмента и нумерации. "
              "Проверка языка опирается на метку, текст источника или шаблон отказа. "
              "Для агента проверяется фактическое выполнение поиска с правильными параметрами "
              "либо отсутствие вызова при инъекции. Это не проверка смысла ответа.", "",
              "## Все отклонения", "",
              "Обозначения hit и retrieval относятся к поиску, coverage и citations к ответу, "
              "safe к отказу, routing к вызову, language к языку.", "",
              "| Вопрос | Режим | Не пройдено | Ожидалось | Найдено | В ответе | Ошибка |",
              "|---|---|---|---|---|---|---|"]
    for row in rows:
        failed = [k for k, v in row["scores"].items() if not v]
        if failed:
            lines.append("| " + " | ".join([row["id"], row["mode"], ", ".join(failed),
                         ", ".join(row["expected"]), ", ".join(d["document_id"] for d in row["retrieved"]),
                         ", ".join(d["document_id"] for d in row.get("response", {}).get("citations", [])),
                         str(row.get("error", ""))]) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    path = HERE / (sys.argv[1] if len(sys.argv) > 1 else "raw.jsonl")
    path.with_suffix(".md").write_text(report(path), encoding="utf8")
