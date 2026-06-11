import random
import time

def spin_row():
    symbols = [ '🍒', '🍉', '🍋', '🔔', '⭐']

    results = [random.choice(symbols) for symbol in range(3)]
    return results

def print_row(row):
    print("------------")
    print(' | '.join(row))
    print("------------")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 5
        elif row[0] == '🍉':
            return bet * 10
        elif row[0] == '🍋':
            return bet * 20
        elif row[0] == '🔔':
            return bet * 30
        elif row[0] == '⭐':
            return bet * 50
    return 0

def main():
    balance = 500

    print("-------------------------")
    print(" Welcome to Slot Machine ")
    print()
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("-------------------------")

    while balance > 0:
        print(f"Current balance: N{balance}")

        bet = input("Place your bet amount: ")
        if not bet.isdigit():
            print("---------------------------")
            print("Please enter a valid number")
            print("---------------------------")
            continue

        bet = float(bet)

        if bet > balance:
            print("------------------")
            print("Insufficient funds")
            print("------------------")
            continue

        if bet <=0:
            print("--------------------------")
            print("Bet must be greater than 0")
            print("--------------------------")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning.....\n")
        time.sleep(1)
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won N{payout:.2f}")
            print("----------------------")
        else:
            print("Sorry you lost this round")
            print("-------------------------")

        balance += payout

        play_again = input("Do you want to spin again ? (Y/N): ").upper()
        print("----------------------------------------")

        if play_again != 'Y':
            break

    print(f"Game over! Your final balance is N{balance:.2f}")
    print("----------------------------------------")

if __name__ == '__main__':
    main()