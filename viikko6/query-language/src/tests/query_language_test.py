import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from statistics import Statistics
from player import Player
from query_parser import parse


class PlayerReaderStub:
    def get_players(self):
        return [
            Player("Alexis Lafrenière", "NYR", 17, 28),
            Player("Jonny Brodzinski", "NYR", 12, 7),
            Player("Adam Fox", "NYR", 10, 51),
            Player("Barclay Goodrow", "NYR", 4, 8),
            Player("Travis Konecny", "PHI", 8, 22),
            Player("Garnet Hathaway", "PHI", 7, 8),
            Player("Owen Tippett", "PHI", 20, 21),
            Player("Connor McDavid", "EDM", 32, 68),
            Player("Leon Draisaitl", "EDM", 52, 54),
            Player("Zach Hyman", "EDM", 20, 15),
        ]


class TestQueryLanguage(unittest.TestCase):
    def setUp(self):
        self.stats = Statistics(PlayerReaderStub())

    def names(self, matcher):
        return [player.name for player in self.stats.matches(matcher)]

    def test_parse_single_team_condition(self):
        matcher = parse("team = NYR")
        self.assertEqual(
            self.names(matcher),
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox", "Barclay Goodrow"],
        )

    def test_parse_single_numeric_conditions(self):
        self.assertEqual(self.names(parse("goals >= 20")), ["Owen Tippett", "Connor McDavid", "Leon Draisaitl", "Zach Hyman"])
        self.assertEqual(self.names(parse("goals < 10")), ["Barclay Goodrow", "Travis Konecny", "Garnet Hathaway"])

    def test_parse_and_chain_matches_example(self):
        matcher = parse("team = NYR and goals >= 10 and goals < 20")
        self.assertEqual(
            self.names(matcher),
            ["Alexis Lafrenière", "Jonny Brodzinski", "Adam Fox"],
        )

    def test_parse_or_with_and_precedence_matches_example(self):
        matcher = parse("team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50")
        self.assertEqual(
            self.names(matcher),
            ["Travis Konecny", "Connor McDavid", "Leon Draisaitl"],
        )

    def test_parse_invalid_query_raises(self):
        with self.assertRaises(ValueError):
            parse("")
        with self.assertRaises(ValueError):
            parse("team == NYR")
        with self.assertRaises(ValueError):
            parse("goals >= ten")


if __name__ == "__main__":
    unittest.main()
