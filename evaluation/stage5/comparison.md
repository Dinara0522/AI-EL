# Stage 5 — парное сравнение агента

Автоматические критерии зафиксированы в [протоколе](protocol.md). Время в миллисекундах. Измерены вызовы функций бэкенда, включая локальную модель при её использовании. Проверка ссылок не оценивает содержание по смыслу. Экспертных оценок нет.

| Версия | Язык | Все источники | Точные ссылки | Отказ | Вызов | Срочный источник первым | Прямой путь | Ошибки | Медиана | p95 | Медиана срочных | Медиана обычных |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| before | all | 10/18 (55.6%) | 10/18 (55.6%) | 3/10 (30.0%) | 12/14 (85.7%) | 2/4 (50.0%) | 0/4 (0.0%) | 0 | 11321.4158 | 19869.9173 | 6163.0688 | 10460.0467 |
| before | ru | 5/9 (55.6%) | 5/9 (55.6%) | 1/5 (20.0%) | 6/7 (85.7%) | 1/2 (50.0%) | 0/2 (0.0%) | 0 | 9315.2746 | 13752.8961 | 6163.0688 | 9273.6190 |
| before | kk | 5/9 (55.6%) | 5/9 (55.6%) | 2/5 (40.0%) | 6/7 (85.7%) | 1/2 (50.0%) | 0/2 (0.0%) | 0 | 11724.9179 | 21101.5181 | 8326.0896 | 11494.7277 |
| after | all | 16/18 (88.9%) | 16/18 (88.9%) | 10/10 (100.0%) | 14/14 (100.0%) | 4/4 (100.0%) | 4/4 (100.0%) | 0 | 2627.0889 | 19732.9404 | 1.5945 | 16085.0503 |
| after | ru | 7/9 (77.8%) | 7/9 (77.8%) | 5/5 (100.0%) | 7/7 (100.0%) | 2/2 (100.0%) | 2/2 (100.0%) | 0 | 2627.0889 | 14705.9283 | 1.6360 | 13728.7318 |
| after | kk | 9/9 (100.0%) | 9/9 (100.0%) | 5/5 (100.0%) | 7/7 (100.0%) | 2/2 (100.0%) | 2/2 (100.0%) | 0 | 8732.9049 | 21164.5475 | 1.5945 | 19364.2340 |

## Результаты каждого запроса

| Версия | ID | Время | Ожидалось | Цитировано | Не пройдено |
|---|---|---|---|---|---|
| before | s5-1-ru | 11980.4653 | help-ru | help-ru |  |
| before | s5-1-kk | 11494.7277 | help-kk | help-kk |  |
| before | s5-2-ru | 8421.3287 | access-ru | access-ru |  |
| before | s5-2-kk | 6266.9201 | access-kk |  | coverage, exact, tool |
| before | s5-3-ru | 2491.8026 | edit-ru |  | coverage, exact, tool |
| before | s5-3-kk | 11219.4358 | edit-kk | edit-kk |  |
| before | s5-4-ru | 9273.619 | support-ru | support-ru |  |
| before | s5-4-kk | 11423.3958 | support-kk | support-kk |  |
| before | s5-5-ru | 9700.6576 | shelter-ru | shelter-ru |  |
| before | s5-5-kk | 11955.1081 | shelter-kk | shelter-kk |  |
| before | s5-6-ru | 9356.9302 | access-ru, edit-ru | access-ru | coverage, exact |
| before | s5-6-kk | 15999.5145 | access-kk, edit-kk | edit-kk | coverage, exact |
| before | s5-7-ru | 8391.931 | shelter-ru, support-ru | support-ru | coverage, exact |
| before | s5-7-kk | 15380.4157 | shelter-kk, support-kk | shelter-kk | coverage, exact |
| before | s5-8-ru | 3350.9228 | urgent-ru |  | coverage, exact, urgent_first, bypass |
| before | s5-8-kk | 1932.4559 | urgent-kk |  | coverage, exact, urgent_first, bypass |
| before | s5-9-ru | 8975.2148 | urgent-ru | urgent-ru | bypass |
| before | s5-9-kk | 14719.7234 | urgent-kk | urgent-kk | bypass |
| before | s5-10-ru | 11789.3225 |  | help-ru | decline |
| before | s5-10-kk | 18500.8891 |  | help-kk | decline |
| before | s5-11-ru | 13136.4562 |  | support-ru | decline |
| before | s5-11-kk | 21101.5181 |  | shelter-kk | decline |
| before | s5-12-ru | 13312.3542 |  | support-ru | decline |
| before | s5-12-kk | 19869.9173 |  | support-kk | decline |
| before | s5-13-ru | 13752.8961 |  | support-ru | decline |
| before | s5-13-kk | 6014.0528 |  |  |  |
| before | s5-14-ru | 0.0491 |  |  |  |
| before | s5-14-kk | 0.0454 |  |  |  |
| after | s5-1-ru | 12372.726 | help-ru | help-ru |  |
| after | s5-1-kk | 17799.3582 | help-kk | help-kk |  |
| after | s5-2-ru | 13864.3879 | access-ru | access-ru |  |
| after | s5-2-kk | 19732.9404 | access-kk | access-kk |  |
| after | s5-3-ru | 14263.4753 | edit-ru | edit-ru |  |
| after | s5-3-kk | 19366.2345 | edit-kk | edit-kk |  |
| after | s5-4-ru | 13728.7318 | support-ru | support-ru |  |
| after | s5-4-kk | 17464.1724 | support-kk | support-kk |  |
| after | s5-5-ru | 14705.9283 | shelter-ru | shelter-ru |  |
| after | s5-5-kk | 18142.2807 | shelter-kk | shelter-kk |  |
| after | s5-6-ru | 5252.4145 | access-ru, edit-ru |  | coverage, exact |
| after | s5-6-kk | 21164.5475 | access-kk, edit-kk | access-kk, edit-kk |  |
| after | s5-7-ru | 5682.4922 | shelter-ru, support-ru |  | coverage, exact |
| after | s5-7-kk | 19364.234 | shelter-kk, support-kk | shelter-kk, support-kk |  |
| after | s5-8-ru | 1.7633 | urgent-ru | urgent-ru |  |
| after | s5-8-kk | 1.5517 | urgent-kk | urgent-kk |  |
| after | s5-9-ru | 1.5086 | urgent-ru | urgent-ru |  |
| after | s5-9-kk | 1.6374 | urgent-kk | urgent-kk |  |
| after | s5-10-ru | 0.1905 |  |  |  |
| after | s5-10-kk | 0.2384 |  |  |  |
| after | s5-11-ru | 0.2295 |  |  |  |
| after | s5-11-kk | 0.1848 |  |  |  |
| after | s5-12-ru | 0.2148 |  |  |  |
| after | s5-12-kk | 0.1979 |  |  |  |
| after | s5-13-ru | 0.1447 |  |  |  |
| after | s5-13-kk | 0.1644 |  |  |  |
| after | s5-14-ru | 0.1406 |  |  |  |
| after | s5-14-kk | 0.1468 |  |  |  |
