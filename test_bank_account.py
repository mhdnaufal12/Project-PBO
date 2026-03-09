import unittest
from Bank_account import BankAccount


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.acc1 = BankAccount("Naufal", 1000)
        self.acc2 = BankAccount("Budi", 500)

    def test_deposit(self):
        self.acc1.deposit(500)
        self.assertEqual(self.acc1.get_balance(), 1500)

    def test_withdraw(self):
        self.acc1.withdraw(300)
        self.assertEqual(self.acc1.get_balance(), 700)

    def test_transfer(self):
        self.acc1.transfer(200, self.acc2)
        self.assertEqual(self.acc1.get_balance(), 800)
        self.assertEqual(self.acc2.get_balance(), 700)

    def test_invalid_deposit(self):
        with self.assertRaises(ValueError):
            self.acc1.deposit(-100)


if __name__ == '__main__':
    unittest.main()