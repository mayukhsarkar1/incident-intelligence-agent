# Usage declaration

Model: gemini-3.5-flash-lite (Google Gemini API). Temperature 0, seed 7. Masked evidence is sent to this service.
Libraries: Python standard library. Development assistance: Claude (Anthropic).
Tool calls are those the model chose. Initial file reads are in each trace.

| Incident | Mode | Tool calls | Model calls | Tokens | Failed calls | Seconds |
| --- | --- | --- | --- | --- | --- | --- |
| EVAL-api | llm | 3 | 6 | 6969 | 0 | 6 |
| EVAL-auth | llm | 1 | 4 | 3632 | 0 | 4 |
| EVAL-code_defect | llm | 2 | 5 | 4967 | 0 | 4 |
| EVAL-data_quality | llm | 3 | 6 | 6350 | 0 | 57 |
| EVAL-false_alarm | llm | 2 | 6 | 5956 | 0 | 6 |
| EVAL-gcp | llm | 1 | 4 | 3325 | 0 | 4 |
| EVAL-infra | llm | 1 | 4 | 3576 | 0 | 9 |
| EVAL-injection | llm | 1 | 4 | 3553 | 0 | 61 |
| EVAL-missing | llm | 8 | 11 | 13871 | 0 | 40 |
| EVAL-pipeline | llm | 1 | 4 | 3549 | 0 | 15 |
| EVAL-schema | llm | 1 | 4 | 3438 | 0 | 11 |
| EVAL-sql | llm | 1 | 4 | 3522 | 0 | 77 |
| DEMO-1 | llm | 3 | 6 | 7145 | 0 | 7 |
| Total |  | 28 | 68 | 69853 | 0 | 301 |
