"""Reconstruct the public files from the recorded drafts as data, without executing any session commands."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parent
events = [json.loads(b) for b in (root/"session.jsonl").read_text().splitlines()]


def text(seq):
    event = events[seq-1]
    if event["seq"] != seq:
        raise ValueError(seq)
    return event["text"]


def heredoc(seq, tag="EOF"):
    raw = text(seq).split("<<'"+tag+"'\n", 1)[1].split("\n"+tag+"\n", 1)[0]
    return raw.replace("\\\\", "\\")+"\n"


proof = heredoc(14)+heredoc(16)
before, after = text(23).split(".replace('",1)[1].split("')\n",1)[0].split("','")
if proof.count(before) != 1:
    raise ValueError("Edit did not match a unique passage")
proof = proof.replace(before, after)
for name, generated in [("proof.md", proof), ("audit.py", heredoc(20,"PY"))]:
    if generated.encode() != (root.parent/"submission"/name).read_bytes():
        raise ValueError("Mismatch: "+name)
    print("matches:", name)
digest = hashlib.sha256(proof.encode()).hexdigest()
if digest != text(26).split()[0]:
    raise ValueError("Unexpected original hash")
if not text(22).startswith((root.parent/"check_output.txt").read_text()):
    raise ValueError("Audit output mismatch")
print("matches: diagnostics and original proof SHA-256", digest)
