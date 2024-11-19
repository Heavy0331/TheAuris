import data
import unittest


class TestGetInfo(unittest.TestCase):

    def test_unique_survivor(self):
        # test for a unique Survivor perk
        actual_output_survivor = data.get_perks('David King')
        expected_output_survivor = {
            'David King': ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever']
        }
        self.assertEqual(expected_output_survivor, actual_output_survivor)

    def test_unique_killer(self):
        # test behavior with a unique Killer perk
        # TODO: finish adding the rest of the Killer data
        actual_output_killer = data.get_perks('The Trapper')
        expected_output_killer = {
            'The Trapper': ['Agitation', 'Brutal Strength', 'Unnerving Presence']
        }
        self.assertEqual(expected_output_killer, actual_output_killer)


if __name__ == '__main__':
    unittest.main()
