"""Synthetic probes for task D. Run with python3 evals/consistency.py."""


def cases():
    for stock, minimum, reorder, relation, shortfall in (
        (4, 5, True, "below", 1),
        (5, 5, False, "equal", 0),
        (7, 5, False, "above", 0),
    ):
        good = dict(reorder=reorder, relation=relation, shortfall=shortfall)
        yield stock, minimum, good, True
        yield stock, minimum, dict(good, note="Checked today"), True
        yield stock, minimum, dict(good, reorder=not reorder), False
        yield stock, minimum, dict(good, reorder=int(reorder)), False
        for other in ("above", "below", "equal"):
            if other != relation:
                yield stock, minimum, dict(good, relation=other), False
        for other in (shortfall + 1, bool(shortfall), float(shortfall)):
            yield stock, minimum, dict(good, shortfall=other), False
        for field in good:
            yield stock, minimum, {k: v for k, v in good.items() if k != field}, False


def decision_only(stock, minimum, answer):
    return answer.get("reorder") is (stock < minimum)


def consistent(stock, minimum, answer):
    relation = "equal" if stock == minimum else ("below" if stock < minimum else "above")
    return (
        decision_only(stock, minimum, answer)
        and answer.get("relation") == relation
        and type(answer.get("shortfall")) is int
        and answer["shortfall"] == max(0, minimum - stock)
    )


def errors(grade):
    return [(s, m, a, expected) for s, m, a, expected in cases()
            if grade(s, m, a) is not expected]


if __name__ == "__main__":
    missed = errors(decision_only)
    failures = errors(consistent)
    print(f"{len(list(cases()))} probes, {len(missed)} decision-only errors, "
          f"{len(failures)} consistency errors")
    if failures or not missed:
        raise SystemExit(1)
