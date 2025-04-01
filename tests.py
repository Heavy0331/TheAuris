import unittest
from backend import *

class Tests(unittest.TestCase):
    def test_character_info_functionality(self):
        backend_result = get_character_info('David King')
        expected_obj = CharacterInfo('David King', ['Dead Hard', 'No Mither', 'We\'re Gonna Live Forever'], 'Survivor')
        self.assertEqual(backend_result, expected_obj)
    
    def test_perk_info_functionality(self):
        backend_result = get_perk_info('Deja Vu')
        expected_obj = PerkInfo()



if __name__ == '__main__':
    unittest.main()