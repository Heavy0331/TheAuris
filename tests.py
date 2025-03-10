import backend
import unittest


class TestGetInfo(unittest.TestCase):

    def test_unique_survivor(self):
        # test for a unique Survivor perk
        actual_output = backend.get_character_info('David King')
        self.assertIsNotNone(actual_output)

    def test_survivor_perk_desc(self):
        # TODO: implement uniqueness and context attributes
        # uniqueness *has* been implemented
        # status effect context *has not* been implemented
        actual_output = backend.get_character_info('Invocation: Weaving Spiders')
        self.assertIsNotNone(actual_output)

    def test_generic_survivor_perk(self):
        output = backend.get_perk_description('Resilience')
        self.assertIsNotNone(output)

    def test_get_unique_killer_perks(self):
        # test behavior with a unique Killer perk
        actual_output = backend.get_character_info('The Trapper')
        self.assertIsNotNone(actual_output)

    def test_generic_killer_perk(self):
        actual_output = backend.get_perk_description('Insidious')
        self.assertIsNotNone(actual_output)

    def test_ai_requests(self):
        actual_output = backend.send_ai_request('What does the Dead by Daylight perk Dead Hard do?')
        self.assertIsNotNone(actual_output)
        print(actual_output)


if __name__ == '__main__':
    unittest.main()
