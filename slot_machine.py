# Python slot machine
import random


def spin_row():
    symbols = ["🍒", "🍉", "🥭", "🔔", "⭐"]

    result = [random.choice(symbols) for symbol in range(3)]
    return result


def print_row(row):
    print("**************")
    print(" | ".join(row))
    print("**************")


def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 3
        elif row[0] == "🍉":
            return bet * 4
        elif row[0] == "🥭":
            return bet * 5
        elif row[0] == "🔔":
            return bet * 7
        elif row[0] == "⭐":
            return bet * 10
    else:
        return 0


def main():
    balance = 100

    print("********************************")
    print("Welcome to Python slot machine")
    print("Symbols: 🍒 🍉 🥭 🔔 ⭐")
    print("********************************")

    while balance > 0:
        print(f"current balance: ₹{balance}")

        bet = input("place your bet amount: ₹")

        if not bet.isdigit():
            print("Please enter a valid number")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient funds")
            continue

        if bet < 0:
            print("bet cannot be zero")

        balance -= bet

        row = spin_row()
        print("Spinning.......\n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You win {payout}")
        else:
            print("Sorry you lost this round")

        balance += payout

        play_again = input("Do you want to spin again(Y/N): ")

        if not play_again.upper() == "Y":
            break

    print("********************************")

    print(f"Game over! your final balance is : ₹{balance}")
    print("********************************")


if __name__ == "__main__":
    main()
