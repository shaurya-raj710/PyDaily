# creating the functions


def balancee():
    print(f"Your balance is Rs {balance:.2f}")

def deposit():

    depo = int(input("Enter the amount you want to add: "))

    if depo<0:
        print("invalid input")
        return 0
    else:
        print("Successful!")
        return depo

    

def withdraw() :

    withd = int(input("Enter the amount you want to withdraw:"))

    if withd>balance:
        print("insufficient money")

    elif withd<=balance:
        return withd

        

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
        balance = balance + deposit()

    elif choice ==3:
        balance -= withdraw()

    elif choice==4:
        running = False

    else:
        print("Invalid input")

print("Thankyou for using our service")
