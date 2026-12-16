import unittest
from devops_bot import validate_energy


class TestDevopsBot(unittest.TestCase):

    def test_normal_energy(self):
        self.assertEqual(validate_energy(50), 50)

    def test_negative_energy(self):
        self.assertEqual(validate_energy(-20), 0)

    def test_high_energy(self):
        self.assertEqual(validate_energy(150), 100)


if __name__ == "__main__":
    unittest.main()