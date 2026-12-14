#!/usr/bin/env python3
"""Exercise the worktree CLI against real isolated repositories and SQLite files."""

import os
import shutil
import socket
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("wt.sh").resolve()


class WorktreeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="wt-cli-test ")
        self.root = Path(self.temporary.name)
        self.run_command("git", "init", "-b", "main")
        (self.root / ".gitignore").write_text(".tmp/\n.env.worktree\n")

    def tearDown(self):
        self.temporary.cleanup()

    def run_command(self, *args, code=0, cwd=None, env=None):
        result = subprocess.run(args, cwd=cwd or self.root, env=env, text=True,
                                capture_output=True, timeout=20)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result

    def cli(self, *args, **kwargs):
        return self.run_command("bash", str(SCRIPT), *args, **kwargs)

    def test_init_rejects_invalid_slots_and_preserves_existing_environment(self):
        for slot in ("abc", "0", "01", "626", "999999999999999999999"):
            self.cli("init", slot, code=1)
            self.assertFalse((self.root / ".env.worktree").exists())
        self.cli("init")
        baseline = (self.root / ".env.worktree").read_bytes()
        self.cli("init", code=1)
        self.assertEqual((self.root / ".env.worktree").read_bytes(), baseline)

    def test_requires_ignored_local_environment(self):
        (self.root / ".gitignore").unlink()
        self.cli("init", code=1)
        self.assertFalse((self.root / ".env.worktree").exists())

    def test_rejects_symlink_directory_and_environment(self):
        outside = self.root / "outside"
        outside.mkdir()
        (self.root / ".tmp").symlink_to(outside, target_is_directory=True)
        self.cli("init", code=1)
        self.assertEqual(list(outside.iterdir()), [])
        (self.root / ".tmp").unlink()
        sentinel = self.root / "sentinel"
        sentinel.write_text("preserve")
        (self.root / ".env.worktree").symlink_to(sentinel)
        self.cli("init", code=1)
        self.assertEqual(sentinel.read_text(), "preserve")

    def test_concurrent_initialization_has_one_owner(self):
        processes = [subprocess.Popen(["bash", str(SCRIPT), "init"], cwd=self.root,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                     for _ in range(2)]
        for process in processes:
            process.communicate(timeout=20)
        self.assertEqual(sorted(process.returncode for process in processes), [0, 1])
        self.assertTrue((self.root / ".env.worktree").is_file())

    def test_rejects_occupied_port(self):
        with socket.socket() as listener:
            for slot in range(500, 625):
                try:
                    listener.bind(("0.0.0.0", 3000 + slot * 100))
                    break
                except OSError:
                    continue
            else:
                self.fail("Nenhuma porta disponível para a fixture.")
            listener.listen()
            self.cli("init", str(slot), code=1)
            self.assertFalse((self.root / ".env.worktree").exists())

    def test_migration_persists_sqlite_and_preserves_failure_exit(self):
        self.cli("init")
        code = "import os,sqlite3; c=sqlite3.connect(os.environ['DB_FILE']); c.execute('create table proof(value text)'); c.execute(\"insert into proof values ('ok')\"); c.commit()"
        self.cli("db", "migrate", "--", sys.executable, "-c", code)
        with sqlite3.connect(self.root / ".tmp/dev.sqlite") as database:
            self.assertEqual(database.execute("select value from proof").fetchall(), [("ok",)])
        self.cli("db", "migrate", "--", sys.executable, "-c", "raise SystemExit(42)", code=42)
        self.cli("db", "migrate", code=1)

    def test_environment_is_data_not_executable_shell(self):
        self.cli("init")
        with (self.root / ".env.worktree").open("a") as file:
            file.write("INJECTION=$(touch sentinel)\n")
        self.cli("db", "migrate", "--", sys.executable, "-c", "raise SystemExit(0)", code=1)
        self.assertFalse((self.root / "sentinel").exists())

    def test_reset_requires_yes_and_preserves_backups_and_other_databases(self):
        self.cli("init")
        database = self.root / ".tmp/dev.sqlite"
        database.write_text("test data")
        backup = self.root / ".tmp/dev.sqlite.backup"
        backup.write_text("backup")
        other = self.root / ".tmp/other.sqlite"
        other.write_text("other")
        self.cli("db", "reset", code=1)
        self.assertEqual(database.read_text(), "test data")
        self.cli("db", "reset", "--yes")
        self.assertFalse(database.exists())
        self.assertEqual(backup.read_text(), "backup")
        self.assertEqual(other.read_text(), "other")

    def test_reset_rejects_symlink_database(self):
        self.cli("init")
        sentinel = self.root / "sentinel"
        sentinel.write_text("preserve")
        (self.root / ".tmp/dev.sqlite").symlink_to(sentinel)
        self.cli("db", "reset", "--yes", code=1)
        self.assertEqual(sentinel.read_text(), "preserve")

    def test_status_with_spaces_and_outside_repository(self):
        self.cli("init")
        result = self.cli("status")
        self.assertIn(self.root.name, result.stdout)
        self.cli("status", cwd=self.root.parent, code=1)

    def test_create_remove_use_helpers_and_preserve_arguments(self):
        helpers = self.root / "helpers"
        helpers.mkdir()
        for name in ("mkworktree", "rmworktree"):
            helper = helpers / name
            helper.write_text("#!/bin/bash\nprintf '%s\\n' \"$@\"\nexit 42\n")
            helper.chmod(0o700)
        env = {**os.environ, "PATH": str(helpers) + os.pathsep + os.environ["PATH"]}
        result = self.cli("create", "feature/test", "main", "repo with spaces", env=env, code=42)
        self.assertEqual(result.stdout.splitlines(), ["feature/test", "main", "repo with spaces"])
        result = self.cli("remove", "--yes", "path with spaces", env=env, code=42)
        self.assertEqual(result.stdout.splitlines(), ["--yes", "path with spaces"])
        self.assertTrue(self.root.exists())

    def test_worktree_listing_failure_blocks_status_and_initialization(self):
        helpers = self.root / "helpers"
        helpers.mkdir()
        git = helpers / "git"
        real_git = shutil.which("git")
        git.write_text('#!/bin/bash\nif [[ "$1" == worktree && "$2" == list ]]; then exit 42; fi\nexec "' + real_git + '" "$@"\n')
        git.chmod(0o700)
        env = {**os.environ, "PATH": str(helpers) + os.pathsep + os.environ["PATH"]}
        self.cli("status", env=env, code=42)
        self.cli("init", env=env, code=42)
        self.assertFalse((self.root / ".env.worktree").exists())

    def test_readonly_commands_reject_extra_arguments(self):
        self.cli("status", "unexpected", code=1)
        self.cli("help", "unexpected", code=1)

    def test_missing_helper_has_no_fallback(self):
        result = self.run_command("bash", "-c",
                                  'source "$1" help >/dev/null; resolve_helper __missing_wt_helper__',
                                  "test", str(SCRIPT), code=1)
        self.assertIn("indisponível", result.stderr)


if __name__ == "__main__":
    unittest.main()
