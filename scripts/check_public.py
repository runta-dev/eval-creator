"""Check staged blobs, including force-added ignored files. Never print matched content."""
import os
import re
import subprocess
import sys

def git(*args):
    return subprocess.check_output(["git", *args])

sensitive = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|gh[pousr]_[\w]{30,}|github_pat_[\w]{30,}"
    rb"|sk-[\w-]{24,}|AKIA[A-Z0-9]{16}|Bearer\s+[\w.~-]{20,}|/eval-share#[\w-]+"
    rb"|\b(?:eval|att)_[0-9a-f]{12,}\b|/(?:Users|home)/[^/\s]+/", re.I)
blocked = re.compile(r"(^|/)(?:\.env[^/]*|credentials[^/]*|private|\.local|runs|results|traces|artifacts)(/|$)|\.(pem|key|log|jsonl|sqlite\w*|db|zip|har)$", re.I)
failed = False
for raw in git("diff", "--cached", "--no-renames", "--name-only", "-z", "--diff-filter=ACMT").split(b"\0"):
    if not raw:
        continue
    name = os.fsdecode(raw)
    obj = ":" + name
    if blocked.search(name) or sensitive.search(raw):
        reason = "restricted path"
    elif int(git("cat-file", "-s", obj)) > 1024 * 1024:
        reason = "large file requires review"
    else:
        data = git("cat-file", "blob", obj)
        if b"\0" not in data and not sensitive.search(data):
            continue
        reason = "binary or potentially sensitive content"
    print("Blocked staged item:", reason, file=sys.stderr)
    failed = True
sys.exit(int(failed))
