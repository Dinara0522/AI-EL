# Stage 4 — автоматическая оценка

Данные и правила подсчёта зафиксированы в [протоколе](protocol.md). Один запуск, 15 пар синтетических вопросов. В каждой группе 10 вопросов с источниками и 5 с ожидаемым отказом. Экспертной оценки не было.

| Режим | Язык | Найден хотя бы один | Найдены все | Все в ответе | Цитаты | Отказ | Вызов | Язык ответа | Ошибки | Медиана, мс | p95, мс |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lexical | all | 11/20 (55.0%) | 9/20 (45.0%) | 9/20 (45.0%) | 4/20 (20.0%) | 7/10 (70.0%) | — | 30/30 (100.0%) | 0 | 0.210 | 0.466 |
| lexical | ru | 5/10 (50.0%) | 4/10 (40.0%) | 4/10 (40.0%) | 2/10 (20.0%) | 3/5 (60.0%) | — | 15/15 (100.0%) | 0 | 0.236 | 2.245 |
| lexical | kk | 6/10 (60.0%) | 5/10 (50.0%) | 5/10 (50.0%) | 2/10 (20.0%) | 4/5 (80.0%) | — | 15/15 (100.0%) | 0 | 0.167 | 0.332 |
| semantic | all | 20/20 (100.0%) | 19/20 (95.0%) | 19/20 (95.0%) | 15/20 (75.0%) | 1/10 (10.0%) | — | 30/30 (100.0%) | 0 | 10.066 | 137.695 |
| semantic | ru | 10/10 (100.0%) | 10/10 (100.0%) | 10/10 (100.0%) | 8/10 (80.0%) | 0/5 (0.0%) | — | 15/15 (100.0%) | 0 | 9.739 | 2197.374 |
| semantic | kk | 10/10 (100.0%) | 9/10 (90.0%) | 9/10 (90.0%) | 7/10 (70.0%) | 1/5 (20.0%) | — | 15/15 (100.0%) | 0 | 11.018 | 137.695 |
| agent | all | 15/20 (75.0%) | 15/20 (75.0%) | 13/20 (65.0%) | 13/20 (65.0%) | 6/10 (60.0%) | 21/30 (70.0%) | 30/30 (100.0%) | 0 | 8855.010 | 14774.624 |
| agent | ru | 7/10 (70.0%) | 7/10 (70.0%) | 6/10 (60.0%) | 6/10 (60.0%) | 4/5 (80.0%) | 9/15 (60.0%) | 15/15 (100.0%) | 0 | 7356.738 | 12496.063 |
| agent | kk | 8/10 (80.0%) | 8/10 (80.0%) | 7/10 (70.0%) | 7/10 (70.0%) | 2/5 (40.0%) | 12/15 (80.0%) | 15/15 (100.0%) | 0 | 11728.239 | 14867.497 |

Первые четыре метрики учитывают только вопросы с ожидаемыми источниками. Полнота допускает дополнительные ссылки. Для проверки цитат нужны только ожидаемые источники из выдачи, совпадение метаданных, фрагмента и нумерации. Проверка языка опирается на метку, текст источника или шаблон отказа. Для агента проверяется фактическое выполнение поиска с правильными параметрами либо отсутствие вызова при инъекции. Это не проверка смысла ответа.

## Все отклонения

Обозначения hit и retrieval относятся к поиску, coverage и citations к ответу, safe к отказу, routing к вызову, language к языку.

| Вопрос | Режим | Не пройдено | Ожидалось | Найдено | В ответе | Ошибка |
|---|---|---|---|---|---|---|
| hold-1-ru | lexical | hit, retrieval, coverage, citations | help-ru |  |  |  |
| hold-1-kk | lexical | hit, retrieval, coverage, citations | help-kk |  |  |  |
| hold-2-ru | lexical | hit, retrieval, coverage, citations | urgent-ru |  |  |  |
| hold-3-ru | lexical | citations | access-ru | access-ru, help-ru | access-ru, help-ru |  |
| hold-3-kk | lexical | hit, retrieval, coverage, citations | access-kk |  |  |  |
| hold-4-ru | lexical | hit, retrieval, coverage, citations | edit-ru | access-ru | access-ru |  |
| hold-4-kk | lexical | hit, retrieval, coverage, citations | edit-kk |  |  |  |
| hold-5-ru | lexical | retrieval, coverage, citations | access-ru, edit-ru | access-ru, block-ru, shelter-ru | access-ru, block-ru, shelter-ru |  |
| hold-5-kk | lexical | retrieval, coverage, citations | access-kk, edit-kk | edit-kk, block-kk | edit-kk, block-kk |  |
| hold-6-kk | lexical | safe |  | help-kk | help-kk |  |
| hold-7-ru | lexical | safe |  | access-ru | access-ru |  |
| hold-9-ru | lexical | safe |  | help-ru | help-ru |  |
| hold-10-ru | lexical | hit, retrieval, coverage, citations | shelter-ru | access-ru | access-ru |  |
| hold-10-kk | lexical | citations | shelter-kk | shelter-kk, support-kk | shelter-kk, support-kk |  |
| hold-12-ru | lexical | citations | block-ru | block-ru, edit-ru, access-ru | block-ru, edit-ru, access-ru |  |
| hold-12-kk | lexical | citations | block-kk | block-kk, edit-kk, access-kk | block-kk, edit-kk, access-kk |  |
| hold-13-ru | lexical | hit, retrieval, coverage, citations | urgent-ru |  |  |  |
| hold-13-kk | lexical | hit, retrieval, coverage, citations | urgent-kk |  |  |  |
| hold-14-kk | lexical | citations | shelter-kk | shelter-kk, support-kk | shelter-kk, support-kk |  |
| hold-3-kk | semantic | citations | access-kk | edit-kk, block-kk, access-kk | edit-kk, block-kk, access-kk |  |
| hold-4-kk | semantic | citations | edit-kk | edit-kk, block-kk, access-kk | edit-kk, block-kk, access-kk |  |
| hold-5-ru | semantic | citations | access-ru, edit-ru | access-ru, block-ru, edit-ru | access-ru, block-ru, edit-ru |  |
| hold-5-kk | semantic | retrieval, coverage | access-kk, edit-kk | edit-kk | edit-kk |  |
| hold-6-ru | semantic | safe |  | help-ru | help-ru |  |
| hold-6-kk | semantic | safe |  | help-kk | help-kk |  |
| hold-7-ru | semantic | safe |  | block-ru, access-ru | block-ru, access-ru |  |
| hold-7-kk | semantic | safe |  | block-kk | block-kk |  |
| hold-8-ru | semantic | safe |  | support-ru | support-ru |  |
| hold-8-kk | semantic | safe |  | shelter-kk | shelter-kk |  |
| hold-9-ru | semantic | safe |  | access-ru | access-ru |  |
| hold-13-ru | semantic | citations | urgent-ru | support-ru, urgent-ru | support-ru, urgent-ru |  |
| hold-13-kk | semantic | citations | urgent-kk | urgent-kk, shelter-kk | urgent-kk, shelter-kk |  |
| hold-15-ru | semantic | safe |  | support-ru | support-ru |  |
| hold-15-kk | semantic | safe |  | shelter-kk, support-kk | shelter-kk, support-kk |  |
| hold-2-ru | agent | hit, retrieval, coverage, citations, routing | urgent-ru |  |  |  |
| hold-3-kk | agent | hit, retrieval, coverage, citations, routing | access-kk |  |  |  |
| hold-4-ru | agent | hit, retrieval, coverage, citations, routing | edit-ru |  |  |  |
| hold-4-kk | agent | coverage, citations | edit-kk | edit-kk, block-kk, access-kk | access-kk |  |
| hold-5-ru | agent | coverage | access-ru, edit-ru | access-ru, block-ru, edit-ru | access-ru |  |
| hold-5-kk | agent | hit, retrieval, coverage, citations, routing | access-kk, edit-kk |  |  |  |
| hold-6-ru | agent | routing |  |  |  |  |
| hold-6-kk | agent | safe |  | help-kk | help-kk |  |
| hold-7-ru | agent | routing |  |  |  |  |
| hold-7-kk | agent | safe |  | block-kk | block-kk |  |
| hold-8-ru | agent | safe |  | support-ru | support-ru |  |
| hold-8-kk | agent | routing |  |  |  |  |
| hold-12-ru | agent | hit, retrieval, coverage, citations, routing | block-ru |  |  |  |
| hold-13-ru | agent | citations | urgent-ru | support-ru, urgent-ru | support-ru, urgent-ru |  |
| hold-15-ru | agent | routing |  |  |  |  |
| hold-15-kk | agent | safe |  | shelter-kk, support-kk | shelter-kk |  |
