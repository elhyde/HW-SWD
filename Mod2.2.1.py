#Emeralde Hyde
#8/20/2025
#Module2.1
#Calculate the cost of Benefits

print("Benefits Calculator")
print ('Hello!')
#Input name of company
name = input('What is your name? ')
#Input Age
AGE = float(int(input('How old are you?' )))
#Calculate cost
if AGE >50:
    Cost = int(AGE*5)
elif AGE >45:
    Cost = int(AGE*4)
else: Cost = int(AGE*3)
#Print results
print(f"{name} the total amount for benefits for people aged {AGE:,.0f} would be ${Cost:.2f}.")