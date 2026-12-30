"""Each test builds a small git repository and runs the real command in it. python3 tests/test_cairn.py"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CAIRN = Path(__file__).resolve().parent.parent / "cairn.py"
LESSON = "A retry charges the card twice unless idempotency_key is passed."


class Repo:
    def __init__(self, folder, email="dev@example.test"):
        self.dir = Path(folder).resolve()
        self.dir.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q", "-b", "main")
        self.identity(email)

    def identity(self, email):
        self.git("config", "user.name", email.split("@")[0])
        self.git("config", "user.email", email)

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.dir, check=True, capture_output=True, text=True).stdout

    def write(self, path, text):
        file = self.dir / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def commit(self, message):
        self.git("add", "-A")
        self.git("commit", "-qm", message)

    def cairn(self, *args, stdin=None):
        return subprocess.run([sys.executable, "-B", CAIRN, *args], cwd=self.dir, input=stdin, capture_output=True, text=True)


class CairnTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        self.repo = Repo(self.tmp / "app")
        self.repo.write("src/jobs/retry.py", "def retry(idempotency_key): ...\n")
        self.repo.write("src/other.py", "x = 1\n")
        self.repo.commit("start")

    def add(self, text=LESSON, paths="src/jobs/**", check="src/jobs/retry.py contains idempotency_key", **more):
        extra = [x for k, v in more.items() for x in (f"--{k}", v)]
        return self.repo.cairn("add", text, "--paths", paths, "--check", check, *extra)

    # --- rule 2: speaks up when a change breaks it, held back when it was already broken

    def test_a_branch_that_broke_it_is_told_in_review(self):
        self.add()
        self.repo.commit("lesson")
        self.repo.git("checkout", "-q", "-b", "work")
        self.repo.write("src/jobs/retry.py", "def retry(): ...\n")
        self.repo.commit("simplify")
        self.assertIn("break the check", self.repo.cairn("for", "--changed", "main").stdout)

    def test_held_back_when_it_was_already_broken(self):
        self.add()
        self.repo.write("src/jobs/retry.py", "def retry(): ...\n")
        self.repo.commit("nobody updated the lesson")
        self.assertNotIn("(", self.repo.cairn("for", "src/jobs/retry.py").stdout)
        out = self.repo.cairn("check")
        self.assertEqual(out.returncode, 1)
        self.assertIn("no longer true", out.stdout)

    def test_every_kind_of_check(self):
        for check, ok in (("src/other.py contains x = 1", True), ("src/other.py lacks x = 2", True), ("src/other.py exists", True),
                          ("src/gone.py missing", True), ("src/other.py contains x = 2", False), ("src/gone.py exists", False),
                          ("src/gone.py contains x", False), ("looks fine to me", False)):
            with self.subTest(check):
                out = self.add(text=f"{abs(hash(check))} is the number of this test lesson", check=check)
                self.assertEqual(out.returncode == 0, ok, out.stderr)

    def test_a_check_never_runs_anything_or_leaves_the_repository(self):
        (self.tmp / "outside.txt").write_text("secret")
        for check in ("../outside.txt contains secret", str(self.tmp / "outside.txt") + " exists", "$(touch pwned) exists"):
            self.assertEqual(self.add(check=check).returncode, 2, check)
        self.assertFalse((self.repo.dir / "pwned").exists())

    def test_held_back_when_its_files_are_gone(self):
        self.add(check="")
        self.repo.git("rm", "-q", "src/jobs/retry.py")
        self.repo.commit("remove the job")
        self.assertIn("no file matches", self.repo.cairn("check").stdout)

    # --- saving, history and sharing

    def test_add_refuses_what_would_not_help(self):
        self.assertIn("CLAUDE.md", self.add(paths="**").stderr)
        self.assertIn("characters", self.add(text="Too short").stderr)
        self.assertIn("characters", self.add(text="x" * 201).stderr)
        self.assertIn("no file matches", self.add(paths="lib/**").stderr)
        self.assertIn("no commit", self.add(source="abcdef1").stderr)
        self.assertEqual(self.add().returncode, 0)
        self.assertIn("exists already", self.add().stderr)

    def test_a_damaged_lesson_is_named_and_does_not_hide_the_others(self):
        self.add()
        self.repo.write(".cairn/broken.md", "no header here")
        self.assertIn(LESSON, self.repo.cairn("for", "src/jobs/retry.py").stdout)
        self.assertIn("HELD  broken", self.repo.cairn("check").stdout)

    def test_changed_lists_lessons_about_the_branch(self):
        self.add()
        self.repo.commit("lesson")
        self.repo.git("checkout", "-q", "-b", "work")
        self.repo.write("src/jobs/retry.py", "def retry(idempotency_key): return 1\n")
        self.repo.commit("change")
        self.assertIn(LESSON, self.repo.cairn("for", "--changed", "main").stdout)


if __name__ == "__main__":
    unittest.main()
