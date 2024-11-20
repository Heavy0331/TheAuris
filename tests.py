import data
import unittest


class TestGetInfo(unittest.TestCase):

    def test_unique_survivor(self):
        # test for a unique Survivor perk
        actual_output_survivor = data.get_unique_perks('David King')
        expected_output_survivor = {
            'David King': ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever'],
            'alignment': 'Survivor'
        }
        self.assertEqual(expected_output_survivor, actual_output_survivor)

    def test_unique_killer(self):
        # test behavior with a unique Killer perk
        # TODO: finish adding the rest of the Killer data
        actual_output_killer = data.get_unique_perks('The Trapper')
        expected_output_killer = {
            'The Trapper': ['Agitation', 'Brutal Strength', 'Unnerving Presence'],
            'alignment': 'Killer'
        }
        self.assertEqual(expected_output_killer, actual_output_killer)

    def test_unique_perk_desc(self):
        actual_output_get_desc = data.get_perk_description('Invocation: Weaving Spiders')
        exptected_output_get_desc = {
            'Invocation: Weaving Spiders': 'When in the basement near the circle, press the Ability Button 1 to begin '
                                           'the Invocation. Invocations take 60 seconds. Other Survivors will see your '
                                           'aura during this and can join an ongoing interaction, '
                                           'increasing speed by 50% each. If they have an Invocation perk equipped, '
                                           'they increase it by 100% instead. Once the Invocation is completed: '
                                           'You become Injured and gain the Broken status effect for the rest of the '
                                           'trial. Reduce the maximum required generator charges of all remaining '
                                           'generators by 8/9/10. Completing the Invocation disables that perk for '
                                           'all Survivors.'

        }
        self.assertEqual(exptected_output_get_desc, actual_output_get_desc)


if __name__ == '__main__':
    unittest.main()
