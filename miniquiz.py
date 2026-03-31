# Run this file as miniquiz.py
# Usage: python miniquiz.py <command> [args]
# Tests: python -m pytest test_spec.py -v

"""
mini-quiz v1 - Full implementation
Student: Umut Aydin (251478071)

V1 Task List (changes from V0):
  [TASK-1] ask command implemented
           - Correct/wrong answer feedback
           - Case-insensitive comparison
           - Error message for nonexistent ID
  [TASK-2] delete command implemented
           - Removes line from file, other IDs unchanged
           - Error message for nonexistent ID
  [TASK-3] list command updated to match SPEC format
           - Before: raw file contents
           - After: [1] question -> answer (date)
  [TASK-4] Date is now dynamic
           - Before: hardcoded "2026-03-16" string
           - After: datetime.date.today()
  [TASK-5] ID calculation fixed
           - Before: line_count + 1 (causes collision after delete)
           - After: max(existing_ids) + 1 (always correct)
"""

import sys
import os
import datetime


def _read_lines():
    """
    Reads questions.dat and returns a list of valid entries.
    Each entry is a list: [id, question, answer, date].
    Empty lines and malformed lines are skipped.
    Uses split("|", 3) so questions containing | are handled correctly.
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
    Writes the given list of entries back to questions.dat.
    Each entry must be a list: [id, question, answer, date].
    """
    f = open(".miniquiz/questions.dat", "w")
    for parts in lines_as_parts:
        f.write(parts[0] + "|" + parts[1] + "|" + parts[2] + "|" + parts[3] + "\n")
    f.close()


def _check_init():
    """
    Checks whether .miniquiz directory exists.
    Returns error message string if not initialized, None otherwise.
    """
    if not os.path.exists(".miniquiz"):
        return "Not initialized. Run: python miniquiz.py init"
    return None


def initialize():
    """
    Creates .miniquiz/ directory and an empty questions.dat file.
    Returns 'Already initialized' if directory already exists.
    """
    if os.path.exists(".miniquiz"):
        return "Already initialized"
    os.mkdir(".miniquiz")
    f = open(".miniquiz/questions.dat", "w")
    f.close()
    return "Initialized empty mini-quiz in .miniquiz/"


def add_question(question, answer):
    """
    Adds a new question-answer pair to questions.dat.
    ID is calculated as max(existing_ids) + 1 (correct even after deletions).
    Date is set using datetime.date.today().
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
    Prints all questions in SPEC format: [id] question -> answer (date)
    Returns 'No questions found.' if the file is empty.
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
    Displays the question for the given ID and prompts the user for an answer.
    Comparison is case-insensitive.
    Correct: 'Correct! The answer is: <answer>'
    Wrong:   'Wrong! The correct answer is: <answer>'
    Not found: 'Question #<id> not found.'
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
    Removes the question with the given ID from questions.dat.
    Other questions keep their original IDs (gaps are preserved).
    Not found: 'Question #<id> not found.'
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

else:
    print("Unknown command: " + sys.argv[1])
