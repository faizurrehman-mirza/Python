# Python Banking program


def show_balance(balance):
    print("*" * 20)

    print(f"Your balance is : ₹{balance:.2f}")
    print("*" * 20)


def deposit():
    print("*" * 20)

    amount = float(input("Enter the amount to deposit: ₹"))
    print("*" * 20)

    if amount < 0:
        print("*" * 20)

        print("The amount cannot be negative")
        print("*" * 20)

        return 0

    else:
        return amount


def withdraw(balance):
    print("*" * 20)

    amount = float(input("Enter the amount to withdraw: ₹"))
    print("*" * 20)

    if amount > balance:
        print("*" * 20)

        print("insufficient balance")
        print("*" * 20)

        return 0
    elif amount < 0:
        print("*" * 20)

        print("The amount cannot be negative")
        print("*" * 20)

        return 0
    else:
        print("*" * 20)

        print("Amount withdrawn")
        print("*" * 20)
        return amount


def main():
    balance = 0

    is_running = True

    while is_running:
        print("-" * 10 + "Banking program" + "-" * 10)
        print("1.Show Banlance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")
        print("*" * 20)

        choice = input("Enter your choice 1-4: ")
        # if choice < 1 and choice > 4:
        #     print("invalid choice")
        #     choice = int(input("Enter your choice 1-4: "))
        # else:
        match choice:
            case "1":
                show_balance(balance)
            case "2":
                balance += deposit()
            case "3":
                balance -= withdraw(balance)
            case "4":
                is_running = False
            case _:
                print("INVALID CHOICE!")
    print("*" * 20)
    print("Have a good day!")
    print("*" * 20)


if __name__ == "__main__":
    main()
