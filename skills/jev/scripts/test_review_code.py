#!/usr/bin/env python3
"""Regression checks for observable review packages; no paid calls."""

import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import tempfile
import threading
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import review_code as review


def judgment_for(request):
    return {
        "id": request["state"]["block"]["code"],
        "model": request["model"],
        "usage": {"cost": 0.001, "input_tokens": 5, "output_tokens": 3},
        "answers": {key: {"type": "noul", "noul": 0.1} for key in request["questions"]},
    }


class RepositoryCase(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="jev-regression-", dir="/var/tmp")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.git("init", "--quiet")
        self.contract = self.root / "contract.txt"
        self.contract.write_text("A operação retorna o produto dos argumentos; o teste deve verificar esse valor.")

    def git(self, *args, data=None):
        env = dict(os.environ, GIT_AUTHOR_NAME="JEV test", GIT_AUTHOR_EMAIL="jev@example.invalid",
                   GIT_COMMITTER_NAME="JEV test", GIT_COMMITTER_EMAIL="jev@example.invalid")
        return subprocess.run(["git", "-C", str(self.repo), *args], input=data, env=env,
                              capture_output=True, check=True).stdout.decode().strip()

    def snapshot(self, files, parent=None):
        entries = []
        for name, code in sorted(files.items()):
            blob = self.git("hash-object", "-w", "--stdin", data=code.encode())
            entries.append(f"100644 blob {blob}\t{name}\n")
        tree = self.git("mktree", data="".join(entries).encode())
        return self.git("commit-tree", tree, *(["-p", parent] if parent else []), data=b"Snapshot\n")

    def args(self, before, after, **overrides):
        base = self.snapshot(before)
        candidate = self.snapshot(after, base)
        args = SimpleNamespace(repo=self.repo, base=base, candidate=candidate, path=[],
            contract=self.contract, context=None, checklist=review.SKILL / "references/code-review-checklist.json",
            typescript_module=None, model=review.DEFAULT_MODEL, max_request_bytes=800000)
        for key, value in overrides.items():
            setattr(args, key, value)
        return args

    def collect(self, before, after, **overrides):
        result = review.collect(self.args(before, after, **overrides))
        self.assertFalse(self.git("for-each-ref"), "Fixtures must not create branches.")
        return result


class PythonReviewTests(RepositoryCase):
    def test_complete_decorated_function_and_minimal_context(self):
        code = "import math\nFACTOR = 2\nUNRELATED = 300\ndef decorator(fn):\n    return fn\n@decorator\ndef total(price, quantity):\n    return price * quantity * FACTOR\n"
        report = self.collect({}, {"prices.py": code})
        unit = next(item for item in report["units"] if item["name"] == "total")
        state = unit["request"]["state"]
        self.assertEqual(set(state), {"block", "contract", "context"})
        self.assertEqual(state["block"]["code"], code[code.index("@decorator"):].rstrip())
        self.assertNotIn("diff", state["block"])
        context = "\n".join(piece["code"] for piece in state["context"])
        self.assertIn("FACTOR = 2", context)
        self.assertIn("def decorator", context)
        self.assertNotIn("UNRELATED", context)
        self.assertNotIn("import math", context)
        questions = unit["request"]["questions"]
        self.assertEqual(len(questions), 14)
        self.assertIn("unnecessary_generality", questions)
        self.assertIn("misleading_failure_result", questions)

    def test_local_shadowing_does_not_pull_unrelated_global(self):
        code = "value = 999\ndef total(value):\n    return value * 2\n"
        report = self.collect({}, {"prices.py": code})
        unit = next(item for item in report["units"] if item["name"] == "total")
        self.assertEqual(unit["request"]["state"]["context"], [])

    def test_default_and_annotation_dependencies_are_retained(self):
        code = "DEFAULT = 2\nclass Price: pass\ndef total(price: Price, *, quantity=DEFAULT) -> Price:\n    return price * quantity\n"
        unit = next(item for item in self.collect({}, {"prices.py": code})["units"] if item["name"] == "total")
        context = str(unit["request"]["state"]["context"])
        self.assertIn("DEFAULT = 2", context)
        self.assertIn("class Price", context)

    def test_test_methods_are_separate_with_setup(self):
        code = "import unittest\nclass Prices(unittest.TestCase):\n    def setUp(self):\n        self.price = 5\n    def test_total(self):\n        self.assertEqual(self.price * 2, 10)\n    def test_zero(self):\n        self.assertEqual(self.price * 0, 0)\n"
        report = self.collect({}, {"test_prices.py": code})
        tests = [item for item in report["units"] if item["family"] == "test"]
        self.assertEqual(len(tests), 2)
        unit = next(item for item in tests if item["name"].endswith("test_total"))
        self.assertNotIn("test_zero", str(unit["request"]["state"]))
        self.assertIn("def setUp", str(unit["request"]["state"]["context"]))
        questions = unit["request"]["questions"]
        self.assertEqual(len(questions), 9)
        self.assertIn("wrong_error_satisfies_assertion", questions)
        self.assertNotIn("misleading_failure_result", questions)

    def test_pytest_fixture_parameters_keep_transitive_preparation(self):
        code = "import pytest\n@pytest.fixture\ndef base_price():\n    return 5\n@pytest.fixture\ndef price(base_price):\n    return base_price\ndef test_total(price):\n    assert price * 2 == 10\n"
        report = self.collect({}, {"test_prices.py": code})
        unit = next(item for item in report["units"] if item["name"] == "test_total")
        context = str(unit["request"]["state"]["context"])
        self.assertIn("def price(base_price)", context)
        self.assertIn("def base_price()", context)
        self.assertIn("import pytest", context)

    def test_modified_block_has_diff_without_whole_before_copy(self):
        report = self.collect({"prices.py": "def total(x):\n    return x\n"},
                              {"prices.py": "def total(x):\n    return x * 2\n"})
        unit = report["units"][0]
        self.assertIn("-    return x", unit["request"]["state"]["block"]["diff"])
        self.assertNotIn("previous_code", unit)
        self.assertNotIn("before", unit["request"]["state"]["block"])

    def test_deleted_code_is_inventory_and_never_sent(self):
        report = self.collect({"prices.py": "def total(x):\n    return x\n"}, {}, contract=None)
        self.assertEqual(report["status"], "not_applicable")
        self.assertEqual(report["units"][0]["status"], "deleted")
        with patch.object(review.jev, "submit") as submit:
            review.submit_report(report, 1)
        submit.assert_not_called()

    def test_syntax_error_blocks_every_call(self):
        report = self.collect({}, {"prices.py": "def bad(:\n", "valid.py": "x = 1\n"})
        self.assertEqual(report["status"], "blocked")
        with patch.object(review.jev, "submit") as submit, self.assertRaises(ValueError):
            review.submit_report(report, 1)
        submit.assert_not_called()

    def test_size_limit_blocks_without_truncating(self):
        report = self.collect({}, {"prices.py": "def total(x):\n    return x * 2\n"}, max_request_bytes=10)
        self.assertEqual(report["status"], "blocked")
        self.assertIn("return x * 2", report["units"][0]["request"]["state"]["block"]["code"])

    def test_untracked_and_staged_worktree_files(self):
        args = self.args({}, {})
        (self.repo / "new.py").write_text("def total(x):\n    return x * 2\n")
        args.candidate = "WORKTREE"
        first = review.collect(args)
        self.git("add", "new.py")
        second = review.collect(args)
        self.assertEqual(first["units"][0]["input_sha256"], second["units"][0]["input_sha256"])

    def test_symlink_blocks_without_reading_external_file(self):
        args = self.args({}, {})
        (self.repo / "link.py").symlink_to(self.contract)
        args.candidate = "WORKTREE"
        report = review.collect(args)
        self.assertEqual(report["status"], "blocked")
        self.assertEqual(report["units"], [])

    def test_required_contract_and_targeted_context(self):
        args = self.args({}, {"prices.py": "def total(x):\n    return other(x)\n"}, contract=None)
        with self.assertRaisesRegex(ValueError, "contract"):
            review.collect(args)
        args.contract = self.contract
        context = self.root / "context.json"
        context.write_text(json.dumps({"prices.py::function:total:1": [{"path": "other.py", "code": "def other(x): return x * 2"}]}))
        args.context = context
        self.assertEqual(len(review.collect(args)["units"][0]["request"]["state"]["context"]), 1)
        context.write_text('{"unknown": []}')
        with self.assertRaisesRegex(ValueError, "inexistente"):
            review.collect(args)

    def test_malformed_context_and_checklist_fail_closed(self):
        context = self.root / "context.json"
        context.write_text('{"id": [{"path": "a", "code": "b", "test_execution": "passed"}]}')
        with self.assertRaises(ValueError):
            review.load_context(context)
        checklist = self.root / "checklist.json"
        checklist.write_text('{"version": 1}')
        with self.assertRaises(ValueError):
            review.load_checklist(checklist)
        valid = json.loads((review.SKILL / "references/code-review-checklist.json").read_text())
        valid["questions"]["extract_step"]["instructions"] = {"text": "Pergunta"}
        checklist.write_text(json.dumps(valid))
        with self.assertRaisesRegex(ValueError, "instructions"):
            review.load_checklist(checklist)

    def test_unknown_extension_blocks_and_docs_are_not_applicable(self):
        self.assertEqual(self.collect({}, {"README.md": "texto\n"}, contract=None)["status"], "not_applicable")
        self.assertEqual(self.collect({}, {"app.rb": "puts 1\n"})["status"], "blocked")

    def test_transport_failure_preserves_received_answers_without_retry(self):
        report = self.collect({}, {"prices.py": "a = 1\nb = 2\nc = 3\n"})
        first = report["units"][0]
        response = {"id": "decision-id", "model": review.DEFAULT_MODEL, "usage": {"cost": 0.001},
                    "answers": {key: {"type": "noul", "noul": 0.1} for key in first["request"]["questions"]}}
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(
                review.jev, "submit", side_effect=[response, ValueError("API indisponível")]) as submit:
            review.submit_report(report, 1)
        self.assertEqual(submit.call_count, 2)
        self.assertEqual([item["status"] for item in report["units"]], ["reviewed", "blocked", "prepared"])
        self.assertEqual(report["cost"], 0.001)
        self.assertFalse(next(iter(first["answers"].values()))["answer"])
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(
                review.jev, "submit", side_effect=lambda request, key, timeout: judgment_for(request)) as submit:
            review.submit_report(report, 1)
        self.assertEqual(submit.call_count, 2)
        self.assertEqual(report["status"], "reviewed")
        self.assertTrue(all(u["status"] == "reviewed" and "error" not in u for u in report["units"]))
        self.assertEqual(report["cost"], 0.002)

    def test_parallel_calls_respect_limit_and_keep_inventory_order(self):
        report = self.collect({}, {"app.py": "a = 1\nb = 2\nc = 3\nd = 4\n"})
        together = threading.Barrier(2, timeout=5)
        access = threading.Lock()
        active = peak = 0

        def submit(request, key, timeout):
            nonlocal active, peak
            with access:
                active += 1
                peak = max(peak, active)
            together.wait()
            with access:
                active -= 1
            return judgment_for(request)

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(review.jev, "submit", submit):
            review.submit_report(report, 1, jobs=2)
        self.assertEqual(peak, 2)
        self.assertEqual([unit["judgment"]["id"] for unit in report["units"]], ["a = 1", "b = 2", "c = 3", "d = 4"])

    def test_parallel_failures_stop_new_dispatches(self):
        report = self.collect({}, {"app.py": "a = 1\nb = 2\nc = 3\n"})
        together = threading.Barrier(2, timeout=5)

        def fail(request, key, timeout):
            together.wait()
            raise ValueError("Serviço indisponível")

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(review.jev, "submit", fail):
            review.submit_report(report, 1, jobs=2)
        self.assertEqual(report["status"], "blocked")
        self.assertEqual([u["status"] for u in report["units"]], ["blocked", "blocked", "prepared"])

    def test_checkpoint_retains_inflight_success_and_reuses_only_matching_inputs(self):
        checkpoint = self.root / "jev.sqlite3"
        args = self.args({}, {"app.py": "a = 1\nb = 2\n"})
        first = review.collect(args)
        together = threading.Barrier(2, timeout=5)

        def fail_first(request, key, timeout):
            together.wait()
            if request["state"]["block"]["code"] == "a = 1":
                raise ValueError("Falha de transporte")
            return judgment_for(request)

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(review.jev, "submit", fail_first):
            review.submit_report(first, 1, jobs=2, checkpoint_path=checkpoint)
        self.assertEqual([u["status"] for u in first["units"]], ["blocked", "reviewed"])
        self.assertEqual(first["cost"], 0.001)

        args.candidate = self.snapshot({"app.py": "a = 3\nb = 2\nb = 2\n"}, args.base)
        second = review.collect(args)
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(
                review.jev, "submit", side_effect=lambda request, key, timeout: judgment_for(request)) as submit:
            review.submit_report(second, 1, jobs=2, checkpoint_path=checkpoint)
        self.assertEqual(submit.call_count, 1)
        self.assertEqual(submit.call_args.args[0]["state"]["block"]["code"], "a = 3")
        self.assertEqual([u["reused"] for u in second["units"]], [False, True, True])
        self.assertEqual(second["cost"], 0.001)

        replay = review.collect(args)
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": ""}), patch.object(review.jev, "submit") as submit:
            review.submit_report(replay, 1, jobs=2, checkpoint_path=checkpoint)
        submit.assert_not_called()
        self.assertEqual(replay["cost"], 0)
        self.assertTrue(all(u["reused"] for u in replay["units"]))

    def test_checkpoint_prevents_concurrent_sender_and_rejects_invalid_record(self):
        checkpoint = self.root / "jev.sqlite3"
        args = self.args({}, {"app.py": "value = 1\nvalue = 1\n"})
        first = review.collect(args)
        other = review.collect(args)

        def submit(request, key, timeout):
            with self.assertRaisesRegex(sqlite3.OperationalError, "locked"):
                review.submit_report(other, 1, checkpoint_path=checkpoint)
            return judgment_for(request)

        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(review.jev, "submit", submit):
            review.submit_report(first, 1, jobs=2, checkpoint_path=checkpoint)
        self.assertEqual([u["reused"] for u in first["units"]], [False, True])
        self.assertEqual(first["cost"], 0.001)
        connection = sqlite3.connect(checkpoint)
        with connection:
            connection.execute("UPDATE judgments SET response = ?", (b'{}',))
        connection.close()
        with patch.object(review.jev, "submit") as submit, self.assertRaises(ValueError):
            review.submit_report(review.collect(args), 1, checkpoint_path=checkpoint)
        submit.assert_not_called()

    def test_choice_questions_keep_selected_option(self):
        args = self.args({}, {"prices.py": "a = 1\n"})
        checklist = self.root / "checklist.json"
        checklist.write_text(json.dumps({"version": 2, "questions": {"organization": {"type": "choice",
            "instructions": "Qual organização torna a regra atual clara?", "criteria": {"keep": "Manter", "split": "Separar"}}},
            "groups": {key: ["organization"] for key in ("code", "test", "contract")}}))
        args.checklist = checklist
        report = review.collect(args)
        response = {"id": "decision-id", "model": review.DEFAULT_MODEL, "usage": {"cost": 0.001},
            "answers": {"organization": {"type": "choice", "choice": "keep", "probabilities": {"keep": 0.9, "split": 0.1}}}}
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(review.jev, "submit", return_value=response):
            review.submit_report(report, 1)
        self.assertEqual(report["units"][0]["answers"]["organization"]["choice"], "keep")
        self.assertNotIn("needs_change", report)

    def test_cli_rejects_non_jev_model_without_network(self):
        result = subprocess.run(["python3", str(review.SKILL / "scripts/review_code.py"), "--model", "google/gemini-decision-1"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1)
        self.assertIn("somente JEV", json.loads(result.stdout)["error"])

    def test_cli_validates_jobs_and_keeps_cached_progress_without_credentials(self):
        args = self.args({}, {"app.py": "a = 1\n"})
        checkpoint = self.root / "jev.sqlite3"
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "test-key"}), patch.object(
                review.jev, "submit", side_effect=lambda request, key, timeout: judgment_for(request)):
            review.submit_report(review.collect(args), 1, checkpoint_path=checkpoint)
        candidate = self.snapshot({"app.py": "a = 1\nb = 2\n"}, args.base)
        command = ["python3", "-B", str(review.SKILL / "scripts/review_code.py"), "--repo", str(self.repo),
                   "--base", args.base, "--candidate", candidate, "--contract", str(args.contract),
                   "--submit", "--checkpoint", str(checkpoint)]
        env = dict(os.environ, OPENROUTER_API_KEY="")
        invalid = subprocess.run([*command, "--jobs", "0"], capture_output=True, env=env)
        self.assertEqual(invalid.returncode, 1)
        self.assertIn("--jobs", json.loads(invalid.stdout)["error"])
        partial = subprocess.run([*command, "--jobs", "2"], capture_output=True, env=env)
        self.assertEqual(partial.returncode, 1)
        report = json.loads(partial.stdout)
        self.assertEqual(report["status"], "blocked")
        self.assertEqual([u["status"] for u in report["units"]], ["reviewed", "prepared"])
        self.assertTrue(report["units"][0]["reused"])
        self.assertEqual(report["cost"], 0)


class TypeScriptReviewTests(RepositoryCase):
    @classmethod
    def setUpClass(cls):
        cls.module = os.environ.get("JEV_TYPESCRIPT_MODULE")
        if not shutil.which("node"):
            raise RuntimeError("Node ausente: necessário para validar o extrator TS.")

    def collect(self, before, after, **overrides):
        overrides.setdefault("typescript_module", self.module)
        return super().collect(before, after, **overrides)

    def test_native_typescript_syntax_and_complete_class(self):
        code = "import type { Order } from './order';\nexport class Store {\n  save(order: Order) { return order; }\n  clear() { return null; }\n}\n"
        report = self.collect({}, {"store.ts": code})
        self.assertEqual(report["status"], "prepared", report)
        unit = report["units"][0]
        self.assertEqual(unit["kind"], "class")
        self.assertIn("clear()", unit["request"]["state"]["block"]["code"])
        self.assertIn("import type", str(unit["request"]["state"]["context"]))

    def test_lexical_dependencies_exclude_shadowed_globals(self):
        code = "const value = 999;\nconst rate = 2;\nfunction helper(x: number) {return x * rate;}\nexport function total(value: number) {return helper(value);}\n"
        report = self.collect({}, {"prices.ts": code})
        unit = next(item for item in report["units"] if item["name"] == "total")
        self.assertEqual(report["status"], "prepared", report)
        context = str(unit["request"]["state"]["context"])
        self.assertIn("function helper", context)
        self.assertIn("const rate = 2", context)
        self.assertNotIn("999", context)

    def test_describe_is_split_by_case_with_scoped_fixtures(self):
        code = """import {test, expect} from 'vitest';
test.describe('first', () => {
  let price = 5;
  test.beforeEach(() => { price = 7; });
  test('total', () => { expect(price * 2).toBe(14); });
  test('other', () => { expect(price).toBe(7); });
});
test.describe('second', () => {
  test.beforeEach(() => { unrelatedSetup(); });
  test('unrelated', () => { expect(true).toBe(true); });
});
"""
        report = self.collect({}, {"prices.test.ts": code})
        self.assertEqual(report["status"], "prepared", report)
        tests = [item for item in report["units"] if item["family"] == "test"]
        self.assertEqual(len(tests), 3)
        unit = next(item for item in tests if item["name"] == "'first' / 'total'")
        state = unit["request"]["state"]
        self.assertEqual(len(unit["request"]["questions"]), 9)
        self.assertIn("price = 7", str(state["context"]))
        self.assertIn("price = 5", str(state["context"]))
        self.assertNotIn("unrelatedSetup", str(state))
        self.assertNotIn("test('other'", str(state))
        for fixture in [item for item in report["units"] if item["kind"] == "fixture"]:
            self.assertNotIn(fixture["request"]["state"]["block"]["code"], [piece["code"] for piece in fixture["request"]["state"]["context"]])

    def test_jsx_and_javascript_are_supported(self):
        report = self.collect({}, {"view.jsx": "export const View = () => <span>ok</span>;", "sum.js": "export const sum = (a, b) => a + b;"})
        self.assertEqual(report["status"], "prepared", report)
        self.assertEqual(len(report["units"]), 2)

    def test_contract_has_its_own_subset_of_questions(self):
        report = self.collect({}, {"order.ts": "export interface Order { id: string; }"})
        questions = report["units"][0]["request"]["questions"]
        self.assertEqual(len(questions), 4)
        self.assertIn("unnecessary_generality", questions)
        self.assertNotIn("misleading_failure_result", questions)

    def test_missing_sdk_and_invalid_syntax_are_blocked(self):
        report = self.collect({}, {"store.ts": "export const x = 1;"}, typescript_module="/missing/typescript")
        self.assertEqual(report["status"], "blocked")
        self.assertEqual(report["units"], [])
        report = self.collect({}, {"store.ts": "export function broken(: {}"})
        self.assertEqual(report["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
