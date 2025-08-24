#Emeralde Hyde
#8/20/2025
#Module2.2
#Calculate the cost of installing fiber optic cable

print("Fiber Cost Calculator")
print ('Hello!')
#Input name of company
name = input('What is the name of your company? ')
#Input amount of fiber needed
Feet = float(int(input('How many feet of fiber do you need?' )))
#Calculate cost
if Feet >500:
    Cost = int(Feet*.50)
elif Feet >250:
    Cost = int(Feet*.70)
else: Cost = int(Feet*.80)
#Print results
print(f"{name} the total cost for {Feet} feet of fiber would be ${Cost:.2f}.")