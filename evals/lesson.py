"""Grade synthetic responses, then grade the graders. Python standard library only."""
import csv
import io
import sys

EXPECTED = [["item", "count"], ["tea", "3"]]
TEXT = "item,count\ntea,3\n"
CASES = [
    ("standard", "text/csv", TEXT, True),
    ("charset", "text/csv; charset=utf-8", TEXT, True),
    ("quoted", "text/csv", 'item,count\n"tea",3\n', True),
    ("wrong count", "text/csv", TEXT.replace("3", "4"), False),
    ("wrong type", "text/plain", TEXT, False),
    ("extra row", "text/csv", TEXT + "tea,3\n", False),
]

def exact(media, body):
    return media == "text/csv" and body == TEXT

def loose(media, body):
    return "tea,3" in body

def contract(media, body):
    try:
        rows = list(csv.reader(io.StringIO(body, newline=""), strict=True))
    except csv.Error:
        return False
    return media.partition(";")[0].strip().lower() == "text/csv" and rows == EXPECTED

def report(grader):
    errors = [0, 0]
    for name, media, body, valid in CASES:
        if grader(media, body) != valid:
            errors[int(valid)] += 1
            print(grader.__name__, name, "false reject" if valid else "false accept")
    print(grader.__name__, "false accepts / false rejects", *errors)
    return sum(errors)

if __name__ == "__main__":
    report(exact)
    report(loose)
    sys.exit(int(report(contract) > 0))
