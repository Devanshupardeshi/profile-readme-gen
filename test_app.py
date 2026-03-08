import unittest
import os
from app import generate_profile_readme, save_readme

class TestProfileGenerator(unittest.TestCase):
    def test_generation_valid(self):
        readme = generate_profile_readme("Dev", ["Python"], "AI Agents")
        self.assertIn("Hi there, I'm Dev", readme)
        self.assertIn("`Python`", readme)
        self.assertIn("**AI Agents**", readme)
        
    def test_generation_empty(self):
        readme = generate_profile_readme("", ["Python"], "Nothing")
        self.assertEqual(readme, "")

    def test_save_file(self):
        test_file = "test_readme.md"
        save_readme("# Test", test_file)
        self.assertTrue(os.path.exists(test_file))
        os.remove(test_file)

if __name__ == '__main__':
    unittest.main()
