# creating the functions


def balancee():
    print(f"Your balance is Rs {balance:.2f}")

def deposit():

    pass

def withdraw() :
    pass

balance =0
running = True
while running:

    print("Welcome to our banking program")
    print("1. Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your number here : "))

    if choice == 1:
        balancee()

    elif choice ==2:
        deposit()

    elif choice ==3:
        withdraw()

    elif choice==4:
        running = False

    else:
        print("Invalid input")

print("Thankyou for using our service")
