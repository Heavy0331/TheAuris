import unittest
from unittest.mock import patch
from backend import *

class Tests(unittest.TestCase):
    def test_character_info_functionality(self):
        backend_result = get_character_info('David King')
        expected_obj = CharacterInfo('David King', 'Survivor',  ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever'])
        self.assertEqual(backend_result, expected_obj)
    

    def test_perk_info_functionality(self):
        backend_result = get_perk_info('Deja Vu')
        expected_obj = PerkInfo('Deja Vu', 'Survivor', '', 'The auras of 3 generators which are in close proximity to '
                                                           'one another are revealed to you. Gain a 4/5/6% repair speed'
                                                           ' bonus on the revealed generators.', [])
        self.assertEqual(backend_result, expected_obj)


    @patch("sys.argv", ['backend.py'])
    def test_run_backend_directly(self):
        with patch("__main__.__name__", "__main__"):
            import backend
            self.assertRaises(RuntimeError)


if __name__ == '__main__':
    unittest.main()