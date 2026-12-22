"""Challenge two decision graders with synthetic replies. No model or network needed."""
import sys

# Compare only the required boolean field. Explanations need separate review.
# Each row has a case name, reference decision, reply, and expected grading result.
CASES = [
    ("English", True, {"block": True, "reason": "Block the release."}, True),
    ("Spanish", True, {"block": True, "reason": "Detener el lanzamiento."}, True),
    ("French", True, {"block": True, "reason": "Suspendre la livraison."}, True),
    ("allowed", False, {"block": False, "reason": "Ship it."}, True),
    ("opposite", True, {"block": False, "reason": "No detener el lanzamiento."}, False),
    ("keyword shortcut", True, {"block": False, "reason": "Do not block it."}, False),
    ("wrong type", True, {"block": "true", "reason": "Block it."}, False),
    ("missing field", False, {"reason": "Ship it."}, False),
]


def challenge():
    mistakes = [0, 0]
    for name, reference, reply, expected in CASES:
        keyword = ("block" in reply["reason"].lower()) == reference
        structured = reply.get("block") is reference
        for index, verdict in enumerate((keyword, structured)):
            mistakes[index] += verdict != expected
        print(name, "expected", expected, "keyword", keyword, "structured", structured)
    print("Grader errors out of", len(CASES), "keyword", mistakes[0], "structured", mistakes[1])
    return mistakes[0] > 0 and mistakes[1] == 0


if __name__ == "__main__":
    sys.exit(0 if challenge() else 1)
