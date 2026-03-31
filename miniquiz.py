# Bu dosya miniquiz.py olarak calistirilmalidir.
# Kullanim: python miniquiz.py <komut> [argümanlar]
# Testler:  python -m pytest test_spec.py -v

"""
mini-quiz v1 — Tam implementasyon
Ogrenci: Umut Aydin (251478071)

V1 Gorev Listesi (V0'a gore eklenenler):
  [TASK-1] ask komutu implemente edildi
           - Dogru/yanlis cevap kontrolu
           - Buyuk/kucuk harf duyarsiz karsilastirma (case-insensitive)
           - Olmayan ID icin hata mesaji
  [TASK-2] delete komutu implemente edildi
           - Ilgili satiri dosyadan kaldirir, diger ID'ler degismez
           - Olmayan ID icin hata mesaji
  [TASK-3] list komutu SPEC formatina uygun hale getirildi
           - Eski: ham dosya icerigi
           - Yeni: [1] soru → cevap (tarih)
  [TASK-4] Tarih dinamik hale getirildi
           - Eski: sabit "2026-03-16" string
           - Yeni: datetime.date.today() ile gercek tarih
  [TASK-5] ID hesaplama mantiği duzeltildi
           - Eski: satir_sayisi + 1  (silme sonrasi ID catismasi)
           - Yeni: max(mevcut_idler) + 1  (her zaman dogru)
"""

import sys
import os
import datetime


def _read_lines():
    """
    questions.dat dosyasini okur ve gecerli satirlari liste olarak dondurur.
    Her eleman [id, soru, cevap, tarih] seklinde bir listedir.
    Bos satirlar ve bozuk veri satirlari atlanir.
    split("|", 3) kullanilarak soru metninde | karakteri olsa bile dogru calisir.
    """
    f = open(".miniquiz/questions.dat", "r")
    raw = f.readlines()
    f.close()

    valid = []
    for line in raw:
        line = line.strip()
        if line == "":
            continue
        parts = line.split("|", 3)
        if len(parts) == 4:
            valid.append(parts)
    return valid


def _write_lines(lines_as_parts):
    """
    Verilen parca listesini questions.dat'a yazar.
    Her eleman [id, soru, cevap, tarih] formatindadir.
    """
    f = open(".miniquiz/questions.dat", "w")
    for parts in lines_as_parts:
        f.write(parts[0] + "|" + parts[1] + "|" + parts[2] + "|" + parts[3] + "\n")
    f.close()


def _check_init():
    """
    .miniquiz dizininin var olup olmadigini kontrol eder.
    Yoksa hata mesajini dondurur, varsa None dondurur.
    """
    if not os.path.exists(".miniquiz"):
        return "Not initialized. Run: python miniquiz.py init"
    return None


def initialize():
    """
    .miniquiz/ dizinini ve bos questions.dat dosyasini olusturur.
    Dizin zaten varsa 'Already initialized' mesaji dondurur.
    """
    if os.path.exists(".miniquiz"):
        return "Already initialized"
    os.mkdir(".miniquiz")
    f = open(".miniquiz/questions.dat", "w")
    f.close()
    return "Initialized empty mini-quiz in .miniquiz/"


def add_question(question, answer):
    """
    Yeni bir soru-cevap cifti ekler.
    ID: mevcut en buyuk ID + 1 (silme sonrasi bile dogru calisir).
    Tarih: datetime.date.today() ile gercek sistem tarihi.
    """
    err = _check_init()
    if err:
        return err

    lines = _read_lines()

    max_id = 0
    for parts in lines:
        current_id = int(parts[0])
        if current_id > max_id:
            max_id = current_id

    question_id = max_id + 1
    today = str(datetime.date.today())

    f = open(".miniquiz/questions.dat", "a")
    f.write(str(question_id) + "|" + question + "|" + answer + "|" + today + "\n")
    f.close()

    return "Added question #" + str(question_id) + ": " + question


def list_questions():
    """
    Tum sorulari SPEC formatinda ekrana yazdirir.
    Format: [id] soru metni → cevap (tarih)
    Hic soru yoksa 'No questions found.' dondurur.
    """
    err = _check_init()
    if err:
        return err

    lines = _read_lines()

    if len(lines) == 0:
        return "No questions found."

    result = []
    for parts in lines:
        result.append("[" + parts[0] + "] " + parts[1] + " \u2192 " + parts[2] + " (" + parts[3] + ")")

    output = result[0]
    for i in range(1, len(result)):
        output = output + "\n" + result[i]
    return output


def ask_question(question_id):
    """
    Verilen ID'ye ait soruyu gosterir, kullanicidan cevap ister.
    Karsilastirma buyuk/kucuk harf duyarsizdir (case-insensitive).
    Dogru: 'Correct! The answer is: <cevap>'
    Yanlis: 'Wrong! The correct answer is: <cevap>'
    Bulunamazsa: 'Question #<id> not found.'
    """
    err = _check_init()
    if err:
        return err

    lines = _read_lines()

    found_question = None
    found_answer = None

    for parts in lines:
        if parts[0] == str(question_id):
            found_question = parts[1]
            found_answer = parts[2]

    if found_question is None:
        return "Question #" + str(question_id) + " not found."

    print("Question #" + str(question_id) + ": " + found_question)
    user_answer = input("Your answer: ")

    if user_answer.lower() == found_answer.lower():
        return "Correct! The answer is: " + found_answer
    else:
        return "Wrong! The correct answer is: " + found_answer


def delete_question(question_id):
    """
    Verilen ID'ye sahip soruyu questions.dat'tan siler.
    Diger sorularin ID'leri degismez (bosluklar korunur).
    Bulunamazsa: 'Question #<id> not found.'
    """
    err = _check_init()
    if err:
        return err

    lines = _read_lines()

    found = False
    new_lines = []

    for parts in lines:
        if parts[0] == str(question_id):
            found = True
        else:
            new_lines.append(parts)

    if not found:
        return "Question #" + str(question_id) + " not found."

    _write_lines(new_lines)

    return "Deleted question #" + str(question_id) + "."


# ─── Ana Program ───────────────────────────────────────────────────────────────

if len(sys.argv) < 2:
    print("Usage: python miniquiz.py <command> [args]")

elif sys.argv[1] == "init":
    print(initialize())

elif sys.argv[1] == "add":
    if len(sys.argv) < 4:
        print("Usage: python miniquiz.py add <question> <answer>")
    else:
        print(add_question(sys.argv[2], sys.argv[3]))

elif sys.argv[1] == "list":
    print(list_questions())

elif sys.argv[1] == "ask":
    if len(sys.argv) < 3:
        print("Usage: python miniquiz.py ask <id>")
    else:
        print(ask_question(sys.argv[2]))

elif sys.argv[1] == "delete":
    if len(sys.argv) < 3:
        print("Usage: python miniquiz.py delete <id>")
    else:
        print(delete_question(sys.argv[2]))

else:
    print("Unknown command: " + sys.argv[1])
