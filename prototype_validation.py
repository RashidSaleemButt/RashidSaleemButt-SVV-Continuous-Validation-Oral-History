"""Prototype of the Digital Oral History Archive with its validation checks.

Run:  python prototype_validation.py faulty   (defects from the scenario seeded)
      python prototype_validation.py fixed    (defects corrected)
Uses only the Python standard library.
"""
import ast
import inspect
import sys
import time

REQUIRED = ("title", "interviewee", "date", "recording")


class Archive:
    def __init__(self, faulty=False):
        self.faulty = faulty
        self.items = []

    def add(self, record):
        missing = [f for f in REQUIRED if not record.get(f)]
        if missing and not self.faulty:
            raise ValueError("Missing required fields: " + ", ".join(missing))
        item = {"consent": False, "public": False, **record}
        self.items.append(item)
        return item

    def publish(self, item):
        if not item["consent"] and not self.faulty:
            raise PermissionError("Interviewee permission is required")
        item["public"] = True

    def search(self, term):
        term = term.lower()
        return [i for i in self.items
                if term in i.get("title", "").lower()
                and (i["public"] or self.faulty)]


def record(**changes):
    base = {"title": "Teaching in 1970", "interviewee": "A. Person",
            "date": "2026-01-15", "recording": "a.mp3"}
    return {**base, **changes}


def raises(error, action):
    try:
        action()
    except error as exc:
        return str(exc)
    return None


def check_consent(faulty):
    archive = Archive(faulty)
    item = archive.add(record())
    blocked = raises(PermissionError, lambda: archive.publish(item))
    ok = blocked is not None and not item["public"]
    return ok, "Publication blocked" if ok else "Published without permission"


def check_privacy(faulty):
    archive = Archive(faulty)
    archive.add(record())
    found = len(archive.search("teaching"))
    return found == 0, f"{found} private interview(s) in public results"


def check_incomplete(faulty):
    accepted = []
    for field in REQUIRED:
        archive = Archive(faulty)
        bad = record(**{field: ""})
        if raises(ValueError, lambda: archive.add(bad)) is None:
            accepted.append(field)
    ok = not accepted
    return ok, f"{len(REQUIRED) - len(accepted)} of {len(REQUIRED)} incomplete records rejected"


def check_performance(faulty):
    archive = Archive(faulty)
    for n in range(10_000):
        item = archive.add(record(title=f"Interview {n}", consent=True))
        archive.publish(item)
    times = []
    for _ in range(20):
        start = time.perf_counter()
        archive.search("interview 99")
        times.append(time.perf_counter() - start)
    worst = max(times)
    return worst <= 2.0, f"Slowest of 20 searches: {worst * 1000:.1f} ms"


def check_regression(faulty):
    archive = Archive(faulty)
    item = archive.add(record(consent=True))
    archive.publish(item)
    ok = archive.search("TEACHING") == [item] and archive.search("zzz") == []
    return ok, "Add, publish and search workflow " + ("succeeded" if ok else "failed")


def check_complexity(faulty):
    branches = (ast.If, ast.For, ast.While, ast.ExceptHandler, ast.IfExp,
                ast.BoolOp, ast.comprehension)
    tree = ast.parse(inspect.getsource(Archive))
    scores = [1 + sum(isinstance(n, branches) for n in ast.walk(f))
              for f in ast.walk(tree) if isinstance(f, ast.FunctionDef)]
    return max(scores) <= 10, f"Highest estimated complexity: {max(scores)}"


def check_message(faulty):
    archive = Archive(faulty)
    message = raises(ValueError, lambda: archive.add(record(title="")))
    ok = message is not None and "title" in message
    return ok, f'Message: "{message}"' if message else "No error message shown"


CHECKS = [
    ("VC-01", check_consent), ("VC-02", check_incomplete),
    ("VC-03", check_privacy), ("VC-04", check_regression),
    ("VC-05", check_performance), ("VC-06", check_complexity),
    ("VC-07", check_message),
]

if __name__ == "__main__":
    is_faulty = sys.argv[1:] != ["fixed"]
    failed = 0
    for check_id, check in CHECKS:
        passed, actual = check(is_faulty)
        failed += not passed
        print(f"{check_id} | {'PASS' if passed else 'FAIL'} | {actual}")
    print(f"Passed: {len(CHECKS) - failed}  Failed: {failed}")
    sys.exit(1 if failed else 0)
