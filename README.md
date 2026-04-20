# mini-quiz

Command-line quiz application. Stores questions and answers in a plain text file.

## Usage

```bash
python miniquiz.py init
python miniquiz.py add "What is the capital of France?" "Paris"
python miniquiz.py list
python miniquiz.py ask 1
python miniquiz.py delete 1
python miniquiz.py score
python miniquiz.py search "capital"
python miniquiz.py export quiz.txt
```

## Commands

| Command | Description |
|---------|-------------|
| `init` | Creates `.miniquiz/` directory and empty `questions.dat` |
| `add <question> <answer>` | Adds a new question |
| `list` | Lists all questions with IDs, answers, and dates |
| `ask <id>` | Prompts user to answer a question, checks case-insensitively |
| `delete <id>` | Removes a question (IDs of remaining questions unchanged) |
| `score` | Runs through all questions and prints final score (X/Y correct) |
| `search <keyword>` | Finds questions containing the keyword (case-insensitive) |
| `export <filename>` | Saves all questions to a plain .txt file |

## Data Format

Questions are stored in `.miniquiz/questions.dat`:

```
1|What is the capital of France?|Paris|2026-03-31
2|What is 2 + 2?|4|2026-03-31
```

## Running Tests

```bash
bash test-v2.sh
bash test-v2-new.sh
```

---

## V0 -> V1 Changelog

| | V0 | V1 |
|--|----|----|
| `ask` | "not implemented" message | Fully working, case-insensitive comparison |
| `delete` | "not implemented" message | Fully working, IDs preserved |
| `list` | Raw file contents (unformatted) | SPEC format: `[1] question → answer (date)` |
| Date | Hardcoded "2026-03-16" string | Dynamic via `datetime.date.today()` |
| ID logic | `line_count + 1` (breaks after delete) | `max(existing_ids) + 1` (always correct) |

**V1 Task List:**
- [TASK-1] ask command implemented
- [TASK-2] delete command implemented
- [TASK-3] list output updated to SPEC format
- [TASK-4] Date is now dynamic via datetime
- [TASK-5] ID logic changed to max + 1

---

## V1 -> V2 Changelog

| | V1 | V2 |
|--|----|----|
| `score` | not available | Runs all questions, shows X/Y correct at end |
| `search` | not available | Finds questions by keyword, case-insensitive |
| `export` | not available | Saves questions to a .txt file |

**V2 Task List:**
- [TASK-6] score command: runs all questions, prints X/Y correct at end
- [TASK-7] search command: finds questions containing a keyword (case-insensitive)
- [TASK-8] export command: saves all questions to a plain .txt file

## Author

Mucahid Umut Aydin (251478071)
