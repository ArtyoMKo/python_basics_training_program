# Midpoint — grade 10, session 11

**Instructor-facing.** Participants get `midpoint.ipynb` (on Google Colab). Never hand out
`midpoint_answers.ipynb`. It holds the reference solutions and a check line for each task.

Both notebooks are generated from `src/midpoint.py` by `python tools/nbbuild.py`. Never edit
them directly.

| | |
|---|---|
| **When** | Session 11 (Thu 3 Dec 2026, 20:00–21:15 Yerevan), after session 10 |
| **Length** | 60 minutes |
| **Where** | Google Colab |
| **Tasks** | 22, all practical (*write the code*), grouped by topic 3–10, 2–4 per topic, simple → harder |
| **Score** | **Share of tasks done**, overall and per topic. No points, no partial credit |
| **Help** | None during the sitting: no internet, no AI, no other person |
| **Decision** | Below 85% overall = probation. Nobody leaves at the midpoint (`docs/RATIONALE.md` §5a) |

## How it differs from the pretest

The pretest (`pretest/`) was the baseline. It mixed reading a table, predicting output and
writing code. The midpoint is **not a re-sit**. It is practical only:

- every task asks the participant to write code; there is no guessing the output and there are no questions;
- there are no logic puzzles or algorithms: every rule and every value is given, and the task is to express it with the construct taught;
- printing, comments and `and`/`or`/`not` are not tested on their own; `print` is used only where a task needs a visible result;
- the expected output is shown only in task 8, where the format is the task itself.

## Marking is strict

From the midpoint on, none of the pretest's baseline leniency applies:
the result must be correct, and it must be **produced by code**. A typed-in answer (`print(9)`
instead of `print(int(grade_text) + 1)`) is not done. A different working solution that uses
the construct the task names counts as done.

Open the participant's shared copy, choose **Runtime → Run all** (task 5 asks for an age; type
`15`), and compare. For tasks that print nothing, read the code. You can also paste the check
line from the answers notebook under their code.

| # | Topic | Done when | Must use |
|---|---|---|---|
| 1 | 3 types | prints `<class 'str'>`, `<class 'int'>`, `<class 'float'>`, `<class 'bool'>` | `type()` on each variable |
| 2 | 3 types | `a` is `5.0`, `b` is `7` | `float(a)`, `int(b)`, stored back |
| 3 | 4 convert | prints `9` | `int()` |
| 4 | 4 convert | prints `1.72` | `float()` and `round(…, 2)` |
| 5 | 4 input | input `15` → prints `16` | `input()` and `int()` |
| 6 | 5 variables | `student_name == "Hayk"`, `subject == "math"`, `grade == 8` | exact names; `8` is a number |
| 7 | 5 variables | `grade` is `8` | `grade = grade + 2` (or `+= 2`), not `grade = 8` |
| 8 | 5 f-strings | prints `Anna got 10 in math` exactly | one f-string with the three variables |
| 9 | 6 lists | `subjects == ['math', 'biology', 'history']` | — |
| 10 | 6 lists | prints `Gor Lilit` | `[0]` and `[-1]` (or `[4]`) |
| 11 | 6 lists | prints `5`; list becomes `['Gor', 'Mariam', 'Hayk', 'Sona', 'Lilit']` | `len()`; `names[1] = "Mariam"` |
| 12 | 7 list methods | list becomes `['Anna', 'Hayk', 'Sona']` | `.append`, `.remove`, `.sort` |
| 13 | 7 slicing | prints `['Anna', 'Gor', 'Hayk']` | `names[0:3]` or `names[:3]` |
| 14 | 7 tuple | prints `5` | a tuple `( … )` and `len()` |
| 15 | 7 set | prints `3` | `len(set(subjects))` |
| 16 | 8 dicts | prints `10` | the dictionary is created; `grades["Anna"]` |
| 17 | 8 dicts | dict becomes `{'Gor': 7, 'Anna': 10, 'Hayk': 6, 'Sona': 9}` | key assignment, not retyping the dictionary |
| 18 | 8 dicts | prints `False`; dict becomes `{'Anna': 10, 'Hayk': 6}` | `del` and `in` |
| 19 | 9 `if` | `excellent` for 10; nothing for 6 | `if`, no `else` needed |
| 20 | 9 `if`/`else` | `failed` for 4; `passed` for 8 | `if` / `else` |
| 21 | 10 `elif` | `good` for 7; `excellent` for 10; `weak` for 3 | `if` / `elif` / `else` |
| 22 | 10 `elif` | `satisfactory` for 5; `excellent` 10; `good` 7; `failed` 2 | `if` / `elif` / `elif` / `else` |

For 19–22, change the value of `grade` to each check value and run the cell again.

## What to record

Per participant, record whether each of the 22 tasks is done. Also record the share done per topic
(3: 1–2, 4: 3–5, 5: 6–8, 6: 9–11, 7: 12–15, 8: 16–18, 9: 19–20, 10: 21–22) and overall, and
whether the overall share is below 85%. The per-topic shares show which topics each participant
needs to revisit before the final.
