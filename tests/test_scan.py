import io
import os
import re
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import samples  # noqa: E402
import scan  # noqa: E402
import score  # noqa: E402

KEY = samples.KEYS["Stripe secret key"]


def run(*args):
    """The scanner's exit code and everything it printed."""
    out = io.StringIO()
    with redirect_stdout(out), redirect_stderr(out):
        try:
            code = scan.main([str(a) for a in args])
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue()


class Scores(unittest.TestCase):
    def check(self, sample, caught, planted, safe_ok, safe, alarms):
        s = score.score(sample)
        self.assertEqual((len(s["caught"]), len(s["planted"])), (caught, planted))
        self.assertEqual(len(s["safe"]), safe)
        self.assertEqual(len([k for k in s["safe"] if k not in s["false_alarms"]]), safe_ok)
        self.assertEqual(len(s["false_alarms"]), alarms)
        return f"{caught} of {planted}", f"{safe_ok} of {safe}"

    def test_scores_match_the_readme(self):
        one = self.check(samples.SET_ONE, 37, 43, 24, 24, 0)
        two = self.check(samples.SET_TWO, 16, 28, 11, 13, 2)
        readme = (HERE.parent / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"| Planted secrets found | {one[0]} | **{two[0]}** |", readme)
        self.assertIn("| Missed | 6 | 12 |", readme)
        self.assertIn(f"| Safe lines left alone | {one[1]} | {two[1]} |", readme)
        self.assertIn("| False alarms | 0 | 2 |", readme)


class Folder(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(os.path.realpath(temp.name)) / "chosen"
        self.root.mkdir()

    def put(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text if isinstance(text, bytes) else text.encode())
        return path


class NeverPrintsTheSecret(Folder):
    def hidden(self, secret, output):
        for start in range(0, len(secret) - 7):
            self.assertNotIn(secret[start:start + 8], output)

    def test_every_key_type_in_a_file(self):
        for label, key in samples.KEYS.items():
            with self.subTest(label):
                self.put("notes.txt", "first line\nvalue " + key + "\n")
                code, output = run(self.root)
                self.assertEqual(code, 1)
                self.assertIn("notes.txt:2", output)
                self.assertIn(label.split(".")[0], output)
                if label != "Private key":  # the label itself says what it is
                    self.hidden(key, output)

    def test_written_down_password(self):
        secret = "Maple" + "Tree42!"
        self.put("notes.txt", "password: " + secret)
        code, output = run(self.root)
        self.assertEqual(code, 1)
        self.hidden(secret, output)

    def test_file_and_folder_names(self):
        self.put(f"{KEY}.txt", "hello")
        self.put(f"folder {KEY}/photo.png", "x")
        self.put("password Maple42Tree.docx", "x")
        code, output = run(self.root, "--all")
        self.assertEqual(code, 1)
        self.assertIn("name hidden", output)
        self.hidden(KEY, output)
        self.assertNotIn("Maple42Tree", output)

    def test_odd_characters_in_names_cannot_change_the_screen(self):
        self.put("a\x1b[2Kb\nc.txt", KEY)
        self.assertNotIn("\x1b", run(self.root)[1])

    def test_bad_arguments(self):
        for args in (["--" + KEY, "x"], [self.root / KEY], ["a", KEY], []):
            code, output = run(*args)
            self.assertEqual(code, 2)
            self.hidden(KEY, output)

    def test_unexpected_error(self):
        self.put("notes.txt", "hello")
        with mock.patch.object(scan, "decode", side_effect=RuntimeError(KEY)):
            code, output = run(self.root)
        self.assertEqual(code, 2)
        self.hidden(KEY, output)
        self.assertIn("not complete", output)


class StaysInTheFolder(Folder):
    def test_links_are_never_followed(self):
        outside = self.root.parent / "outside"
        outside.mkdir()
        (outside / "secret.txt").write_text(KEY)
        os.symlink(outside, self.root / "linked folder")
        os.symlink(outside / "secret.txt", self.root / "linked.txt")
        self.put("real.txt", "hello")
        code, output = run(self.root)
        self.assertEqual(code, 0)
        self.assertIn("link, never followed (2)", output)

    def test_a_linked_git_config_is_not_read(self):
        outside = self.root.parent / "config"
        outside.write_text(KEY)
        (self.root / ".git").mkdir()
        os.symlink(outside, self.root / ".git/config")
        self.put("real.txt", "hello")
        code, output = run(self.root)
        self.assertEqual(code, 0)
        self.assertNotIn("could not be opened", output)  # it was never tried, not just refused

    def test_read_bytes_refuses_a_link(self):
        target = self.put("real.txt", KEY)
        os.symlink(target, self.root / "link")
        with self.assertRaises(OSError):
            scan.read_bytes(str(self.root / "link"))

    def test_refuses_a_link_as_the_folder(self):
        os.symlink(self.root, self.root.parent / "link")
        for given in ("link", "link/"):
            code, output = run(f"{self.root.parent}/{given}")
            self.assertEqual(code, 2)
            self.assertIn("link to another folder", output)

    def test_refuses_home_and_everything_above_it(self):
        home = self.root / "people/sam"
        home.mkdir(parents=True)
        project = home / "project"
        project.mkdir()
        (project / "a.txt").write_text("hello")
        with mock.patch.dict(os.environ, {"HOME": str(home), "USERPROFILE": str(home)}):
            for folder in (home, home.parent, self.root, f"{home}/", f"{home}/project/.."):
                with self.subTest(folder):
                    code, output = run(folder)
                    self.assertEqual(code, 2)
                    self.assertIn("home folder", output)
            self.assertEqual(run(project)[0], 0)

    def test_needs_a_folder(self):
        self.assertEqual(run()[0], 2)
        self.assertEqual(run(self.put("a.txt", "x"))[0], 2)
        self.assertEqual(run(self.root / "nothing here")[0], 2)

    def test_changes_nothing_and_uses_no_network(self):
        samples.write(self.root, samples.SET_ONE)

        def state():
            return {str(p): (p.lstat().st_mtime_ns, p.lstat().st_mode, p.read_bytes() if p.is_file() else None)
                    for p in self.root.rglob("*")}
        before = state()
        with mock.patch("socket.socket", side_effect=AssertionError("went online")):
            self.assertEqual(run(self.root)[0], 1)
        self.assertEqual(before, state())
        source = (HERE.parent / "scan.py").read_text(encoding="utf-8")
        imports = set(re.findall(r"^(?:import|from) (\w+)", source, re.M))
        self.assertEqual(imports, {"argparse", "base64", "bisect", "csv", "json", "os", "re", "stat", "sys", "collections"})


class HonestAboutLimits(Folder):
    def test_nothing_found_is_not_an_all_clear(self):
        self.put("notes.txt", "hello")
        code, output = run(self.root)
        self.assertEqual(code, 0)
        self.assertIn("That is NOT an all-clear", output)
        self.assertIn("can't read Word, PDF", output)

    def test_empty_or_unreadable_folder_is_not_a_pass(self):
        self.assertEqual(run(self.root)[0], 2)
        self.put("plan.docx", "x")
        code, output = run(self.root)
        self.assertEqual(code, 2)
        self.assertIn("nothing was checked", output)

    def test_lists_what_it_skipped(self):
        for name in ("a.docx", "b.pdf", "c.xlsx", "d.PNG", "e.zip", "node_modules/f.js", ".git/g"):
            self.put(name, "x")
        self.put("big.txt", "x" * (scan.MAX_BYTES + 1))
        self.put("raw", b"\0\1\2")
        self.put("ok.txt", "hello")
        output = run(self.root)[1]
        for text in ("a.docx", "b.pdf", "c.xlsx", "d.PNG", "e.zip", "node_modules", ".git", "big.txt", "raw", "NOT READ (9)"):
            self.assertIn(text, output)

    def test_all_lists_every_skipped_file(self):
        for n in range(15):
            self.put(f"page{n:02}.pdf", "x")
        self.put("ok.txt", "hello")
        short, full = run(self.root)[1], run(self.root, "--all")[1]
        self.assertIn("and 5 more", short)
        self.assertNotIn("page14.pdf", short)
        self.assertIn("page14.pdf", full)

    @unittest.skipIf(not hasattr(os, "geteuid") or os.geteuid() == 0, "needs a normal user")
    def test_closed_files_and_folders(self):
        closed, folder = self.put("closed.txt", KEY), self.root / "closed folder"
        folder.mkdir()
        closed.chmod(0)
        folder.chmod(0)
        self.addCleanup(folder.chmod, 0o700)
        self.put("ok.txt", "hello")
        output = run(self.root)[1]
        self.assertIn("could not be opened (1): closed.txt", output)
        self.assertIn("folder could not be opened (1): closed folder", output)

    @unittest.skipUnless(hasattr(os, "mkfifo"), "no pipes here")
    def test_a_pipe_does_not_hang_it(self):
        os.mkfifo(self.root / "pipe")
        self.put("ok.txt", "hello")
        self.assertIn("not an ordinary file (1): pipe", run(self.root)[1])

    def test_password_manager_files(self):
        self.put("team.kdbx", b"\0\1")
        self.put("export.csv", "name,url,username,password\nShop,https://example.com,sam,harbour\n")
        code, output = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("Password manager file", output)
        self.assertIn("Table with a password column", output)

    def test_an_empty_password_column_is_fine(self):
        self.put("export.csv", "name,password\nShop,\n")
        self.assertEqual(run(self.root)[0], 0)


class OddFiles(Folder):
    def test_other_encodings_and_line_endings(self):
        text = "one\r\ntwo\r\n" + KEY + "\r\n"
        for name, data in {"utf16": text.encode("utf-16"), "bom": text.encode("utf-8-sig"),
                           "old mac": text.replace("\r\n", "\r").encode(), "latin": "é\n\n".encode("latin-1") + KEY.encode()}.items():
            with self.subTest(name):
                self.put("f.txt", data)
                self.assertIn("f.txt:3", run(self.root)[1])

    def test_long_and_nasty_text_is_quick(self):
        size = 2_000_000
        for text in ("a" * size, "eyJ" * (size // 3), "password " * (size // 9), "password=" * (size // 9), "-" * size, " " * size,
                     "\n" * size, "a://" * (size // 4), "curl -u " * (size // 8), "login " * (size // 6), "secret_" * (size // 7)):
            with self.subTest(text[:9]):
                start = time.perf_counter()
                list(scan.find_in_text(text, True))
                self.assertLess(time.perf_counter() - start, 20)

    def test_service_role_and_public_keys(self):
        self.assertIn("service_role", run_text(samples.token("service_role")))
        self.assertEqual(run_text(samples.token("anon")), "")


def run_text(text):
    return " ".join(what for _, _, what in scan.find_in_text(text))


if __name__ == "__main__":
    unittest.main()
