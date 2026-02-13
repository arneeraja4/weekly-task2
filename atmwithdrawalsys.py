balance = 10000
while True:
    try:
        amt = input("Enter amount (or 'exit'): ")
        if amt.lower() == "exit":
            break
        amt = float(amt)
        if amt <= 0:
            raise ValueError("Amount must be greater than 0")
        if amt > balance:
            raise Exception("Insufficient balance")
        balance -= amt
        print("Withdrawal successful")
        print("Remaining balance:", balance)
    except ValueError as v:
        print("Invalid input:", v)
    except Exception as e:
        print("Error:", e)