while True:
    print("\n....Data Bridge Business Calculator.....")
    try:
       Total_Sales=float(input("Please enter your total sales: "))
       print(Total_Sales)
       Total_Expenses=float(input("please enter the total expenses: "))
       if Total_Sales>Total_Expenses:
        profit=Total_Sales-Total_Expenses
        print(f"Your profit today is: {profit} ")
       elif Total_Expenses>Total_Sales:
        loss=Total_Expenses-Total_Sales
        print(f"Your loss today is: {loss}")
       else: 
        print("No profit and no loss made,The sales and expenses are equal")
    except ValueError:
      print("You entered invalid values")
    again=input("Would you like to try a new calculation?yes/no:").lower()
    if again!="yes":
      print("Goodbye,see you next time.")
      break
    
