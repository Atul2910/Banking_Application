# Creating a banking application to chek the balance along with deposit and withdraw amount:

#first define the functions for these three purpose
balance = 0.0
kyc_documents={}


def check_balance():
    print(f'your balance is {balance}')


def deposit_amount(amt):
    global balance
    if amt >0:
       balance+=amt
    else:
        print("Invalid Amount!! Amount to be deposited cannot be 0 or Negative")

def withdraw_amount(amt):
    global balance
    if amt > 0:
        balance-=amt
    elif amt <= 0:
        print("Invalid Amount!! Amount to be withdrawn cannot be 0 or Negative")
    else:
        print("Cannot Withdraw Amount!! Insufficient balance")

def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)

def check_kyc():
    if len(kyc_documents)==0:
        print("KYC not done")
    else:
        for doc in kyc_documents:
            print(f'{doc}: {kyc_documents[doc]}')

#Running an infinite loop and giving the break condition by using while loop
while True:
    print("1. Check Balance")
    print("2. Deposit Amount")
    print("3. Withdraw Amount")
    print("4. Check KYC")
    print("5. Update KYC")
    print("6. Quit")
    choice=int(input("Enter the Choice (1-6) :"))

    if choice==1:
        check_balance()

    elif choice==2:
        amt=float(input("Enter the amount to be deposited"))
        deposit_amount(amt)

    elif choice==3:
        amt=float(input("Enter the amount to be withdrawn"))
        withdraw_amount(amt)

    elif choice==4:
        check_kyc()

    elif choice==5:
        kyc_docs={}
        n_documents=int(input("Enter the number of documents to be deposited:"))
        for i in range(n_documents):
            key=input("Enter the name of the document:")
            value=int(input("Enter the number of the document:"))
            kyc_docs[key]=value
        update_kyc(kyc_docs)
        print(f'KYC updated!')

    elif choice==6:
        print("Quiting,Have a nice day!")
        break

    else:
        print("Invalid Choice!!! Please Try Again")

print("Thank You for banking with use!!!")

