from datetime import datetime
PIN = 1234
balance = 10000
transactions=[]
while True:
    print("Welcome to ATM")
    print("Insert the Card here")
    inserted = int(input("1=Yes,2=No \n"))
    if inserted == 1:
        user_pin = int(input("Enter the pin\n"))
        if user_pin == PIN:
            print('''
               Available Language
               1.English
               2.hindi
               ''')
            language = int(input("select any one of the language above"))
            print('''
               1.deposit
               2.withdrawal
               3.balance check
               4.password change
               ''')
            option = int(input("select any one of the above option: "))
            if option == 1:
                amount = int(input("feed the cash "))
                if amount % 100 == 0:
                    print("Cash has been accepted")
                    balance += amount
                    print('Balance is:', balance)
                    transactions.append(amount)
                else:
                    print("invalid cash/feed only multiples of hundred")
            elif option == 2:
                amount = int(input("enter the amount"))
                if amount < balance and amount % 100 == 0:
                    print("collect the cash")
                    balance -= amount
                    print('Balance is:', balance)
                    transactions.append(-amount)
                else:
                    print("No balance/cash is unavailable")
            elif option == 3:
                datetime=datetime.now()
                date=datetime.strftime('%d/%m/%Y')
                time=datetime.strftime('%I:%M %p')
                print(
                    f''' 
                                 STATE BANK OF INDIA
                date:{date}                                              time={time}
     
                 Transactions:
                     '''
                )
                for transaction in transactions:
                    print(transaction)
                print('Balance:',balance)
            elif option == 4:
                old_pin = int(input("enter your old pin"))
                if old_pin == PIN:
                    new_pin = int(input("enter your new pin"))
                    PIN = new_pin
                else:
                    print("invalid pin/try again")
            else:
                print("you have selected invalid option")