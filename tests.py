import ai
import data
import unittest


class TestGetInfo(unittest.TestCase):

    def test_unique_survivor(self):
        # test for a unique Survivor perk
        actual_output = data.get_character_perks('David King')
        expected_output = {
            'David King': ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever'],
            'alignment': 'Survivor'
        }
        self.assertEqual(expected_output, actual_output)

    def test_survivor_perk_desc(self):
        # TODO: implement uniqueness and context attributes
        # uniqueness *has* been implemented
        # status effect context *has not* been implemented
        actual_output = data.get_perk_description('Invocation: Weaving Spiders')
        expected_output = {
            'Description': 'When in the basement near the circle, press the Ability Button 1 to begin '
                                           'the Invocation. Invocations take 60 seconds. Other Survivors will see your '
                                           'aura during this and can join an ongoing interaction, '
                                           'increasing speed by 50% each. If they have an Invocation perk equipped, '
                                           'they increase it by 100% instead. Once the Invocation is completed: '
                                           'You become Injured and gain the Broken status effect for the rest of the '
                                           'trial. Reduce the maximum required generator charges of all remaining '
                                           'generators by 8/9/10. Completing the Invocation disables that perk for '
                                           'all Survivors.',
            'Uniqueness': 'unique',
            'Context': []

        }
        self.assertEqual(expected_output, actual_output)

    def test_generic_survivor_perk(self):
        actual_output = data.get_perk_description('Resilience')
        expected_output = {
            'Description': 'You are motivated in dire situations. Grants 3/6/9% additional '
                          'speed when repairing, sabotaging, healing, unhooking, '
                          'vaulting, cleansing or blessing a Totem, opening exit gates, '
                          'and unlocking while injured.',
            'Uniqueness': 'generic',
            'Context': []
        }
        self.assertEqual(expected_output, actual_output)

    def test_get_unique_killer_perks(self):
        # test behavior with a unique Killer perk
        actual_output = data.get_character_perks('The Trapper')
        expected_output = {
            'The Trapper': ['Agitation', 'Brutal Strength', 'Unnerving Presence'],
            'alignment': 'Killer'
        }
        self.assertEqual(expected_output, actual_output)

    def test_generic_killer_perk(self):
        actual_output = data.get_perk_description('Insidious')
        expected_output = {
                          'Description': 'Unlocks the stealth ability. Standing still for 4/3/2 seconds '
                                         'grants you the Undetectable status effect until you move or '
                                         "act again. Undetectable hides the Killer's aura, Terror "
                                         'Radius, and Red Stain.',
                          'Uniqueness': 'generic',
                          'Context': [],
        }
        self.assertEqual(expected_output, actual_output)

    def test_ai_requests(self):
        # this will fail until I figure out what it will output
        actual_output = ai.send_ai_request('What does the Dead by Daylight perk Dead Hard do?')
        expected_output = ''
        self.assertEqual(expected_output, actual_output)
        print(actual_output)


if __name__ == '__main__':
    unittest.main()
