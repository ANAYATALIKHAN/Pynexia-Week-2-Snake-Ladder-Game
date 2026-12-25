import random
import unittest

from game_logic import LADDERS, SNAKES, Game


class GameTests(unittest.TestCase):
    def play(self, start, roll):
        game = Game()
        game.players[0].position = start
        return game, game.play_turn(roll)

    def test_snakes_and_ladders(self):
        for head, tail in SNAKES.items():
            self.assertLess(tail, head)
            self.assertEqual(self.play(head - 1, 1)[1]["final"], tail)
        for bottom, top in LADDERS.items():
            self.assertGreater(top, bottom)
            self.assertEqual(self.play(bottom - 1, 1)[1]["final"], top)

    def test_exact_roll_needed(self):
        game, result = self.play(97, 5)
        self.assertEqual((result["final"], result["event"]), (97, "blocked"))
        self.assertEqual(game.current, 1)

    def test_win_and_stop(self):
        game, _ = self.play(97, 3)
        self.assertIs(game.winner, game.players[0])
        with self.assertRaises(RuntimeError):
            game.play_turn(1)

    def test_invalid_dice(self):
        with self.assertRaises(ValueError):
            Game().play_turn(7)

    def test_random_games_finish(self):
        for seed in range(500):
            game = Game(rng=random.Random(seed))
            for _ in range(5000):
                value = game.roll_dice()
                self.assertIn(value, range(1, 7))
                game.play_turn(value)
                self.assertTrue(all(0 <= p.position <= 100 for p in game.players))
                if game.winner:
                    break
            self.assertIsNotNone(game.winner)


if __name__ == "__main__":
    unittest.main()
