from src.bank import Bank, SavingsAccount, CurrentAccount

bank = Bank()

print("Welcome to Mini Banking System")

# Sample accounts
s = SavingsAccount("S1","Ali")
c = CurrentAccount("C1","Ahmed", overdraft=500)
bank.open_account(s)
bank.open_account(c)

# Deposit example
s.deposit(1000)
c.deposit(200)

print(f"Savings balance: {s.balance}")
print(f"Current balance: {c.balance}")

# Transfer example
bank.transfer("S1","C1",500)
print("After transfer:")
print(f"Savings balance: {s.balance}")
print(f"Current balance: {c.balance}")