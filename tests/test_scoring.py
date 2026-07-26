import builtins
import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import main


class ScoringTests(unittest.TestCase):
    def test_rank_from_points(self):
        self.assertEqual(main.rank_from_points(0), "Bronze")
        self.assertEqual(main.rank_from_points(3), "Silver")
        self.assertEqual(main.rank_from_points(6), "Gold")
        self.assertEqual(main.rank_from_points(9), "Platinum")
        self.assertEqual(main.rank_from_points(12), "Elite")
        self.assertEqual(main.rank_from_points(15), "Champion")

    def test_single_event_multiplier(self):
        self.assertEqual(main.calculate_points("W", single_event=True), 15)
        self.assertEqual(main.calculate_points("D", single_event=True), 5)
        self.assertEqual(main.calculate_points("L", single_event=True), 0)

    def test_single_event_loss_is_recorded_once(self):
        participant = main.Participant("Taylor", "S")

        self._run_with_input(
            ["1", "L"],
            lambda: main.record_result_for_participant(participant),
        )
        self._run_with_input(
            [],
            lambda: main.record_result_for_participant(participant),
        )

        self.assertEqual(participant.points["Football"], 0)
        self.assertEqual(participant.recorded_events, {"Football"})

    def test_multiple_event_results_cannot_be_overwritten(self):
        participant = main.Participant("Morgan", "M")

        self._run_with_input(
            ["W", "D", "L", "W", "D"],
            lambda: main.record_result_for_participant(participant),
        )
        first_total = participant.total_points

        self._run_with_input(
            [],
            lambda: main.record_result_for_participant(participant),
        )

        self.assertEqual(participant.total_points, first_total)
        self.assertTrue(main.has_complete_results(participant.recorded_events))

    def _run_with_input(self, answers, callback):
        answers_iter = iter(answers)

        def fake_input(prompt=""):
            try:
                return next(answers_iter)
            except StopIteration as exc:
                raise AssertionError(f"Unexpected prompt: {prompt}") from exc

        with patch.object(builtins, "input", fake_input), redirect_stdout(StringIO()):
            callback()


if __name__ == "__main__":
    unittest.main()
