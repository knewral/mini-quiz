# mini-quiz

Command-line quiz application. Stores questions and answers in a plain text file.

## Usage

```bash
python miniquiz.py init
python miniquiz.py add "What is the capital of France?" "Paris"
python miniquiz.py list
python miniquiz.py ask 1
python miniquiz.py delete 1
```

## Commands

| Command | Description |
|---------|-------------|
| `init` | Creates `.miniquiz/` directory and empty `questions.dat` |
| `add <question> <answer>` | Adds a new question |
| `list` | Lists all questions with IDs, answers, and dates |
| `ask <id>` | Prompts user to answer a question, checks case-insensitively |
| `delete <id>` | Removes a question (IDs of remaining questions unchanged) |

## Data Format

Questions are stored in `.miniquiz/questions.dat`:

```
1|What is the capital of France?|Paris|2026-03-31
2|What is 2 + 2?|4|2026-03-31
```

## Running Tests

```bash
python -m pytest test_spec.py -v
```

---

## V0 → V1 Changelog

| | V0 | V1 |
|--|----|----|
| `ask` | "not implemented" mesajı | Tam çalışıyor, case-insensitive karşılaştırma |
| `delete` | "not implemented" mesajı | Tam çalışıyor, ID'ler korunuyor |
| `list` | Ham dosya içeriği (formatsız) | SPEC formatı: `[1] soru → cevap (tarih)` |
| Tarih | Sabit `"2026-03-16"` string | `datetime.date.today()` ile gerçek tarih |
| ID hesabı | `satır_sayısı + 1` (silme sonrası hatalı) | `max(mevcut_idler) + 1` (her zaman doğru) |

**V1 Görev Listesi (kodun başında da mevcut):**
- [TASK-1] `ask` komutu implement edildi
- [TASK-2] `delete` komutu implement edildi  
- [TASK-3] `list` çıktısı SPEC formatına getirildi
- [TASK-4] Tarih `datetime` ile dinamik hale getirildi
- [TASK-5] ID hesabı `max+1` mantığına çevrildi

## Author

Mücahid Umut Aydın (251478071)
