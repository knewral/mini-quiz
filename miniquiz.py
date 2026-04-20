# Run this file as miniquiz.py
# Usage: python miniquiz.py <command> [args]
# Tests: bash test-v2.sh

"""
mini-quiz v2 - Full implementation
Student: Umut Aydin (251478071)

V2 Task List (changes from V1):
  [TASK-1] ask command: fully implemented
           - Prompts user for answer, checks case-insensitively
           - Correct: "Correct! The answer is: <answer>"
           - Wrong:   "Wrong! The correct answer is: <answer>"
           - Not found: "Question #<id> not found."
  [TASK-2] delete command: fully implemented
           - Removes question by ID, other IDs unchanged
           - Not found: "Question #<id> not found."
  [TASK-3] list command: updated to SPEC v2 format
           - Before (v1): raw file contents
           - After  (v2): [1] question -> answer (date)
  [TASK-4] Date is now dynamic
           - Before (v1): hardcoded "2026-03-16" string
           - After  (v2): datetime.date.today()
  [TASK-5] ID calculation fixed
           - Before (v1): line_count + 1 (causes collision after delete)
           - After  (v2): max(existing_ids) + 1 (always correct)

V2 New Features:
  [TASK-6] score command: runs all questions, prints X/Y correct at end
  [TASK-7] search command: finds questions containing a keyword (case-insensitive)
  [TASK-8] export command: saves all questions to a plain .txt file
"""

import sys
import os
import datetime


def _read_lines():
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
    f = open(".miniquiz/questions.dat", "w")
    for parts in lines_as_parts:
        f.write(parts[0] + "|" + parts[1] + "|" + parts[2] + "|" + parts[3] + "\n")
    f.close()


def _check_init():
    if not os.path.exists(".miniquiz"):
        return "Not initialized. Run: python miniquiz.py init"
    return None


def initialize():
    if os.path.exists(".miniquiz"):
        return "Already initialized"
    os.mkdir(".miniquiz")
    f = open(".miniquiz/questions.dat", "w")
    f.close()
    return "Initialized empty mini-quiz in .miniquiz/"


def add_question(question, answer):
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


def score():
    # [TASK-6] Runs through all questions one by one and prints final score.
    err = _check_init()
    if err:
        return err
    lines = _read_lines()
    if len(lines) == 0:
        return "No questions found."
    correct_count = 0
    total = len(lines)
    for parts in lines:
        print("Question #" + parts[0] + ": " + parts[1])
        user_answer = input("Your answer: ")
        if user_answer.lower() == parts[2].lower():
            print("Correct!")
            correct_count += 1
        else:
            print("Wrong! The correct answer is: " + parts[2])
    return "Score: " + str(correct_count) + "/" + str(total) + " correct"


def search(keyword):
    # [TASK-7] Searches question text for keyword, case-insensitive.
    err = _check_init()
    if err:
        return err
    lines = _read_lines()
    matches = []
    for parts in lines:
        if keyword.lower() in parts[1].lower():
            matches.append(parts)
    if len(matches) == 0:
        return "No questions match: " + keyword
    result = []
    for parts in matches:
        result.append("[" + parts[0] + "] " + parts[1] + " \u2192 " + parts[2] + " (" + parts[3] + ")")
    output = result[0]
    for i in range(1, len(result)):
        output = output + "\n" + result[i]
    return output


def export(filename):
    # [TASK-8] Exports all questions to a plain .txt file.
    err = _check_init()
    if err:
        return err
    lines = _read_lines()
    if len(lines) == 0:
        return "No questions found."
    f = open(filename, "w")
    for parts in lines:
        f.write("Q: " + parts[1] + " / A: " + parts[2] + "\n")
    f.close()
    return "Exported " + str(len(lines)) + " questions to " + filename


# --- Main Program ---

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

elif sys.argv[1] == "score":
    print(score())

elif sys.argv[1] == "search":
    if len(sys.argv) < 3:
        print("Usage: python miniquiz.py search <keyword>")
    else:
        print(search(sys.argv[2]))

elif sys.argv[1] == "export":
    if len(sys.argv) < 3:
        print("Usage: python miniquiz.py export <filename>")
    else:
        print(export(sys.argv[2]))

else:
    print("Unknown command: " + sys.argv[1])
