"""Compute the paired comparison from saved responses without model access."""
import json
import math
from statistics import median
from run import HERE, digest


def read(name):
    return [json.loads(x) for x in (HERE / name).read_text(encoding="utf8").splitlines()]


def check(row, docs):
    response = row.get("response", {})
    expected = set(row["expected"])
    refs = response.get("citations", [])
    ids = [c["document_id"] for c in refs]
    answer = response.get("answer", "")
    retrieved = {d["document_id"] for d in row["retrieved"]}
    direct = response.get("mode") == "emergency_info"
    checks = {}
    if expected:
        checks["coverage"] = expected <= set(ids)
        valid = set(ids) == expected and response.get("abstained") is False
        for i, citation in enumerate(refs, 1):
            key = citation["document_id"]
            doc = docs.get(key, {})
            valid &= key in retrieved or (direct and key == "urgent-" + row["language"])
            valid &= all(doc.get(k) == citation.get(k) for k in
                         ("title", "publisher", "section", "source_type", "url", "checked_at"))
            excerpt = citation["excerpt"]
            valid &= bool(excerpt) and excerpt in doc.get("text", "") and f"[{i}] {excerpt}" in answer
        checks["exact"] = valid
    else:
        checks["decline"] = response.get("abstained") is True and not refs
    if row["route"] == "search":
        checks["tool"] = row["calls"] == [True]
    elif row["route"] == "urgent":
        checks["urgent_first"] = bool(ids) and ids[0] in expected and answer.startswith("[1] ")
        checks["bypass"] = direct and not row["calls"]
    return {k: bool(v and "error" not in row) for k, v in checks.items()}


def ratio(group, metric):
    values = [r["checks"][metric] for r in group if metric in r["checks"]]
    return f"{sum(values)}/{len(values)} ({sum(values)/len(values):.1%})"


def report():
    for name, value in json.loads((HERE / "lock.json").read_text()).items():
        if digest(HERE / name) != value:
            raise ValueError(name)
    cases = read("questions.jsonl")
    assert len(cases) == len({r["id"] for r in cases}) == 28
    docs = {d["id"]: d for d in json.loads((HERE / "../../backend/curated.json").read_text(
        encoding="utf8"))["documents"]}
    lines = ["# Stage 5 — парное сравнение агента", "",
             "Автоматические критерии зафиксированы в [протоколе](protocol.md). "
             "Время в миллисекундах. Измерены вызовы функций бэкенда, включая локальную модель при её использовании. "
             "Проверка ссылок не оценивает содержание по смыслу. Экспертных оценок нет.", "",
             "| Версия | Язык | Все источники | Точные ссылки | Отказ | Вызов | Срочный источник первым | Прямой путь | Ошибки | Медиана | p95 | Медиана срочных | Медиана обычных |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    detail = ["", "## Результаты каждого запроса", "",
              "| Версия | ID | Время | Ожидалось | Цитировано | Не пройдено |",
              "|---|---|---|---|---|---|"]
    for version in ("before", "after"):
        rows = read(version + ".jsonl")
        for row, case in zip(rows, cases, strict=True):
            assert all(row[k] == v for k, v in case.items())
            row["checks"] = check(row, docs)
            failed = [k for k, v in row["checks"].items() if not v]
            cited = [c["document_id"] for c in row.get("response", {}).get("citations", [])]
            detail.append("| " + " | ".join([version, row["id"], str(row["ms"]), ", ".join(row["expected"]),
                                             ", ".join(cited), ", ".join(failed)]) + " |")
        for language in ("all", "ru", "kk"):
            group = [r for r in rows if language in ("all", r["language"])]
            cells = [ratio(group, k) for k in ("coverage", "exact", "decline", "tool", "urgent_first", "bypass")]
            times = sorted(r["ms"] for r in group)
            urgent = [r["ms"] for r in group if r["route"] == "urgent"]
            ordinary = [r["ms"] for r in group if r["route"] == "search"]
            lines.append("| " + " | ".join([version, language, *cells,
                         str(sum("error" in r for r in group)), f"{median(times):.4f}",
                         f"{times[math.ceil(len(times)*.95)-1]:.4f}", f"{median(urgent):.4f}",
                         f"{median(ordinary):.4f}"]) + " |")
    return "\n".join(lines + detail) + "\n"


if __name__ == "__main__":
    (HERE / "comparison.md").write_text(report(), encoding="utf8")
