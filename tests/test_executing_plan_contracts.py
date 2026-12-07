"""Static routing and lifecycle contracts for executing-plan."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXECUTOR = (ROOT / "executing-plan" / "SKILL.md").read_text()
ROUTER = (ROOT / "using-lazyspec" / "SKILL.md").read_text()
SHARED = (ROOT / "using-lazyspec" / "references" / "delivery-loop.md").read_text()


class ExecutingPlanContractTests(unittest.TestCase):
    def test_registered_and_routed_as_sole_executor(self):
        manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
        self.assertIn("./executing-plan", manifest["skills"])
        self.assertNotIn("./fast", manifest["skills"])
        self.assertNotIn("./writing-plan", manifest["skills"])
        self.assertIn("../executing-plan/SKILL.md", ROUTER)
        self.assertIn("route to `executing-plan`", ROUTER)
        self.assertIn("execution and delivery finalization by `executing-plan/SKILL.md`", SHARED)

    def test_execution_strategy_and_verification_boundary(self):
        for rule in (
            "authorized unchecked TODOs",
            "without per-TODO confirmation",
            "`结构图`",
            "approval policy's Materiality rules",
            "feature branch",
            "lightweight basic check",
            "Do not run the full test suite or force a Red-Green TDD cycle on each individual TODO",
            "Only after the TODO passes its basic check",
            "checkbox token from `[ ]` to `[x]`",
            "preserve `//TODO` and every character after it",
            "**Feature Verification**",
            "#feature-verification-artifact",
            "Enter this step only when allowed by the selected request mode",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, EXECUTOR)

    def test_router_owns_request_modes_and_side_effects(self):
        modes = ROUTER.split("## Execution Request Modes", 1)[1]
        expected = {
            "Status only": ("Read existing", "Do not run verification checks or write artifacts"),
            "Verification only": (
                "existing target state", "report the results by default",
                "No implementation edits, worktree or branch changes",
                "evidence or progress writes, commits, or merges",
            ),
            "Selected tasks": ("only the requested tasks", "without expanding implementation"),
            "Full execution or resume": ("Spec approval and execution authorization", "separate user review and merge gate"),
            "Explicit multi-Spec execution": ("`orchestrating-specs`",),
        }
        for mode, clauses in expected.items():
            row = next(line for line in modes.splitlines() if line.startswith(f"| **{mode}** |"))
            for clause in clauses:
                with self.subTest(mode=mode, clause=clause):
                    self.assertIn(clause, row)
        self.assertIn("../using-lazyspec/SKILL.md#execution-request-modes", EXECUTOR)
        self.assertIn("../SKILL.md#execution-request-modes", SHARED)

    def test_automatic_delivery_finalization(self):
        for rule in (
            "Automatic Delivery Finalization",
            "status: delivered",
            "delivered_at:",
            "Collapse the Execution Scaffolding",
            "Delete the entire `## 任务` section",
            "Bidirectional Supersession Sync",
            "status: superseded",
            "superseded_by:",
            "[!WARNING]",
            "no `//TODO`",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, EXECUTOR)


    def test_worktree_and_commit_discipline_contract(self):
        for rule in (
            "Worktree & Branch Setup",
            "spec_state.py worktree add",
            "--base dev",
            "First Commit (Spec Baseline)",
            "docs(spec): add approved specification for",
            "Task Implementation, Basic Check & Commit",
            "User Review Gate",
            "Merge to dev",
            "git merge --no-ff",
            "Worktree Cleanup",
            "spec_state.py worktree remove",
        ):
            with self.subTest(rule=rule):
                self.assertIn(rule, EXECUTOR)


if __name__ == "__main__":
    unittest.main()
