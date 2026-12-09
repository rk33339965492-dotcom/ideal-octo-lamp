expensesList=[]
print("Welcome to Expense Tracker :")
while True:
    print("1.Add Expense ")
    print("2. View all  Expense ")
    print("Viwe total amoount ")
    choice=int(input("Please enter your choice "))
    #ADD Expense
    if (choice == 1):
        date =input("kis date par kharcha kiya tha:")
        category=input("kis type ka kharcha kiya (food clothes)" )
        description =input("aur details de do :")
        amount =float(input("enter the amount :"))
        expense ={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }
        expensesList.append(expense)
        print("\n DONE bro Expense add Successfully ")
#view All Expense
    elif (choice == 2):
        if(len(expensesList)==0):
            print("NO Expense Added ")
        else:
            print("===yes apka sara expense===")
            count=1
        for eachkharcha in expensesList:
            print(
                    f"{count}. Date: {eachkharcha['date']}, "
                    f"Category: {eachkharcha['category']}, "
                    f"Description: {eachkharcha['description']}, "
                    f"Amount: ₹{eachkharcha['amount']}"
                )
            count=count+1
#View all total Spending 
    elif (choice == 3):
        total=0
        for eachkharcha in expensesList:
            total += eachkharcha["amount"]
            print(f"\n💰 Total Expense = ₹{total}")
#EXIT 
    elif (choice == 4):
        print("Dhanybad apne humere system ka use kiya :")
        break
    else:
        print("Invalid choice Try again ") 

    
