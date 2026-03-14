import unittest
from src.bank import Bank, SavingsAccount, CurrentAccount

class TestBank(unittest.TestCase):

    def setUp(self):
        self.bank = Bank()
        self.s = SavingsAccount("S1","Ali")
        self.c = CurrentAccount("C1","Ahmed", overdraft=500)
        self.bank.open_account(self.s)
        self.bank.open_account(self.c)

    def test_deposit(self):
        self.s.deposit(1000)
        self.assertEqual(self.s.balance, 1000)

    def test_withdraw_savings(self):
        self.s.deposit(500)
        self.s.withdraw(300)
        self.assertEqual(self.s.balance, 200)

    def test_withdraw_current_within_overdraft(self):
        self.c.withdraw(400)
        self.assertEqual(self.c.balance, -400)

    def test_overdraft_exceeded(self):
        with self.assertRaises(ValueError):
            self.c.withdraw(600)  # overdraft limit 500

    def test_transfer(self):
        self.s.deposit(1000)
        self.bank.transfer("S1","C1",500)
        self.assertEqual(self.s.balance, 500)
        self.assertEqual(self.c.balance, 500)

if __name__ == "__main__":
    unittest.main()