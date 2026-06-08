# account.py


balance = 5000  # initial balance

def check_balance():
    print(f"Available Balance: ${balance}")


def deposit(amount):
    global balance
    if amount <= 0:
        print("Deposit amount must be greater than 0")
        return

    balance += amount
    print(f"${amount} deposited successfully")
    print(f"New Balance: ${balance}")


if __name__ == "__main__":
    print("=== Banking System ===")
    check_balance()

    deposit(1000)
    check_balance()