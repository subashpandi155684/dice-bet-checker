import random

trials = int(input("Enter the number of trials: "))
sevens = 0
money = 0
a = int(input("Enter the payout for rolling a 7: "))

for i in range(trials):
    die1 = random.randint(1, 6)   
    die2 = random.randint(1, 6)   

    if die1 + die2 == 7:          
        sevens += 1        
        money += a
    else:
        money -= 1

b = money / trials
ev = (6 * a - 30 * 1) / 36
if ev > 0:
    print("Take the bet")
elif ev < 0:
    print("Skip the bet")
else:
    print("Break even")

print("Maths says:", ev)
print("Simulation says:", b)

print(sevens / trials * 100, "percent")
print("Total money:", money)
print ("no of sevens:", sevens)


