##Inputs
#Splitting a bill between roommates
#This takes 3 input from user
#1.Total rent
#2.Total food
#3.Electricity bill amount need to get based on units
#total number rommates

flat_rent=int(input("Enter the rent of the flat: "))
food_amt=int(input("Enter the total amount spent on food: "))
elect_bill_amt=int(input("Enter the total of Electricity spent: "))
charge_per_unit=int(input("Enter the amount charge for single unit: "))
num_rommates=int(input("Enter the total number of rommates: "))

split_amt=(flat_rent+food_amt+(elect_bill_amt*charge_per_unit))//num_rommates

## Output
#Total amount each has to pay
print("The amount need to paid by each person is:",split_amt)