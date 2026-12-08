"""Check local research fixtures against the pinned search_evals grader."""

import json
import tempfile
import unittest
from pathlib import Path

from search_evals.schemas import TaskDatum
from search_evals.suites.base import NonRetryableGraderError
from search_evals.suites.widesearch import WideSearchGrader


class OfflineWideSearchGrader(WideSearchGrader):
    async def completion(self, body, trace_dir):
        raise NonRetryableGraderError("CI fixtures must be graded without an API call")


class ResearchScoringTests(unittest.IsolatedAsyncioTestCase):
    async def grade(self, case_id, key, expected_rows, candidate):
        columns = list(expected_rows[0])
        answer = {
            "ground_truth": expected_rows,
            "evaluation": {
                "required": columns,
                "unique_columns": [key],
                # IDs are compared directly. Asking the grader to align IDs invokes a model.
                "eval_pipeline": {
                    column: {"metric": [] if column == key else ["exact_match"]}
                    for column in columns
                },
            },
        }
        task = TaskDatum(id=case_id, problem=case_id, answer=json.dumps(answer), metadata={})
        grader = OfflineWideSearchGrader()
        self.addAsyncCleanup(grader.close)
        with tempfile.TemporaryDirectory(prefix="ai-skills-search-evals-") as trace_dir:
            result = await grader.grade(task, candidate.strip(), Path(trace_dir))
        self.assertEqual(result.cost.usd, {})
        return result

    async def test_account_profile_penalizes_a_superseded_citation(self):
        expected = [{"company": "Atlas UK", "product": "Inventory software", "source": "launch-2026-06"}]
        current = """
| Company | Product | Source |
| --- | --- | --- |
| Atlas UK | Inventory software | launch-2026-06 |
"""
        stale = current.replace("launch-2026-06", "preview-2026-05")

        correct = await self.grade("account-profile-current", "company", expected, current)
        incorrect = await self.grade("account-profile-stale", "company", expected, stale)

        self.assertEqual(correct.grade_type, "CORRECT")
        self.assertEqual(correct.metrics["f1_by_row"], 1.0)
        self.assertEqual(incorrect.grade_type, "INCORRECT")
        self.assertEqual(incorrect.metrics["f1_by_row"], 0.0)
        self.assertAlmostEqual(incorrect.metrics["f1_by_item"], 2 / 3)

    async def test_market_map_penalizes_missing_and_ineligible_companies(self):
        expected = [
            {"domain": "northstar.example", "segment": "Microsoft 365 backup", "source": "product-a"},
            {"domain": "archiveoak.example", "segment": "Workspace backup", "source": "product-b"},
        ]
        complete = """
| Domain | Segment | Source |
| --- | --- | --- |
| northstar.example | Microsoft 365 backup | product-a |
| archiveoak.example | Workspace backup | product-b |
"""
        substituted = complete.replace(
            "| archiveoak.example | Workspace backup | product-b |",
            "| ironcedar.example | Migrations only | service-c |",
        )

        correct = await self.grade("market-map-complete", "domain", expected, complete)
        incorrect = await self.grade("market-map-wrong-company", "domain", expected, substituted)

        self.assertEqual(correct.grade_type, "CORRECT")
        self.assertEqual(correct.metrics["f1_by_row"], 1.0)
        self.assertEqual(incorrect.grade_type, "INCORRECT")
        self.assertEqual(incorrect.metrics["precision_by_row"], 0.5)
        self.assertEqual(incorrect.metrics["recall_by_row"], 0.5)
        self.assertEqual(incorrect.metrics["f1_by_item"], 0.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
