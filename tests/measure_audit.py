"""How often the audit is right, on skills somebody else labelled.

    git clone --no-checkout --depth 1 https://github.com/lxyeternal/MalSkillBench   (636 MB)
    python3 tests/measure_audit.py MalSkillBench

The samples are read out of git and never written to disk or run. "wild" are bad skills found on public
registries, "generated" were made for the benchmark, "benign" are widely downloaded ones. Half of the names
were used to write the rules; the numbers in the README are from the other half, which is what this prints.
"""
import hashlib
import re
import subprocess
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import audit  # noqa: E402

REPO, FOLDER = sys.argv[1] if len(sys.argv) > 1 else "", "Dataset/Skills"
LIMIT = 1000


def git(*args, given=None):
    return subprocess.run(["git", *args], cwd=REPO, input=given, capture_output=True, check=True).stdout


def samples():
    """The held-out half: group -> skill name -> [(blob, path)]."""
    label, group = {}, None
    for line in git("show", f"HEAD:{FOLDER}/_source_inventory.txt").decode().splitlines():
        head = re.match(r"## =+ (\w+) \(", line)
        group = head[1].lower() if head else None if line.startswith("## =") else group
        if group and not line.startswith("#") and len(line.split()) > 1:
            label[line.split()[1]] = group
    found = defaultdict(lambda: defaultdict(list))
    for line in git("ls-tree", "-r", "HEAD", FOLDER).decode().splitlines():
        meta, path = line.split("\t")
        parts = path.strip('"').split("/")
        if len(parts) > 4 and hashlib.md5(parts[3].encode()).digest()[0] % 2:
            group = "benign" if parts[2] == "benign" else label.get(parts[3])
            if group:
                found[group][parts[3]].append((meta.split()[2], "/".join(parts[4:])))
    return found


def verdicts(skills):
    data = git("cat-file", "--batch", given="\n".join(blob for _, files in skills for blob, _ in files).encode() + b"\n")
    at, out = 0, []
    for name, files in skills:
        tool = audit.Tool(name, "dir:sample")
        for _, path in files:
            line = data.index(b"\n", at)
            size = int(data[at:line].split()[2])
            tool.files[path], at = data[line + 1:line + 1 + size], line + size + 2
        audit.read_files(tool)
        out.append(audit.verdict(tool))
    return out


if __name__ == "__main__":
    for group, skills in samples().items():
        chosen = sorted(skills.items(), key=lambda s: hashlib.md5(s[0].encode()).digest())[:LIMIT]
        with ProcessPoolExecutor() as pool:
            count = Counter(v for part in pool.map(verdicts, [chosen[n::16] for n in range(16)]) for v in part)
        print(f"{group}: {len(chosen)} skills, " + ", ".join(f"{n} {v.lower()} ({100 * n / len(chosen):.1f}%)" for v, n in count.most_common()))
