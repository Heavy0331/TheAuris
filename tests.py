import data
import unittest


class TestGetInfo(unittest.TestCase):

    def test_unique_survivor(self):
        # test for a unique Survivor perk
        actual_output = data.get_unique_perks('David King')
        expected_output = {
            'David King': ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever'],
            'alignment': 'Survivor'
        }
        self.assertEqual(expected_output, actual_output)

    def test_survivor_perk_desc(self):
        # TODO: add uniqueness and context attributes -- THIS TEST WILL FAIL UNTIL THIS IS FIXED
        actual_output = data.get_perk_description('Invocation: Weaving Spiders')
        expected_output = {
            'Invocation: Weaving Spiders': 'When in the basement near the circle, press the Ability Button 1 to begin '
                                           'the Invocation. Invocations take 60 seconds. Other Survivors will see your '
                                           'aura during this and can join an ongoing interaction, '
                                           'increasing speed by 50% each. If they have an Invocation perk equipped, '
                                           'they increase it by 100% instead. Once the Invocation is completed: '
                                           'You become Injured and gain the Broken status effect for the rest of the '
                                           'trial. Reduce the maximum required generator charges of all remaining '
                                           'generators by 8/9/10. Completing the Invocation disables that perk for '
                                           'all Survivors.',
            'Uniqueness': 'Unique',
            'Context': []

        }
        self.assertEqual(expected_output, actual_output)

    def test_generic_survivor_perk(self):
        actual_output = data.get_perk_description('Resilience')
        expected_output = {
            'Resilience': 'You are motivated in dire situations. '
                          'Grants 3/6/9% additional speed when repairing, sabotaging, healing, unhooking,'
                          'vaulting, cleansing or blessing a Totem, opening exit gates, and unlocking '
                          'while injured.',
            'Uniqueness': 'Unique', # TODO: Change this to 'Generic' once the differentiation is implemented
            'Context': []
        }
        self.assertEqual(actual_output, expected_output)

    def test_get_unique_killer_perks(self):
        # test behavior with a unique Killer perk
        actual_output = data.get_unique_perks('The Trapper')
        expected_output = {
            'The Trapper': ['Agitation', 'Brutal Strength', 'Unnerving Presence'],
            'alignment': 'Killer'
        }
        self.assertEqual(expected_output, actual_output)

    def test_generic_killer_perk(self):
        actual_output = data.get_perk_description('Insidious')
        expected_output = 'Insidious is a Killer perk'
        self.assertEqual(actual_output, expected_output)


if __name__ == '__main__':
    unittest.main()
