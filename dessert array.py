dessert = []
total = 0
for i in range(5):
    ask = (input("Enter a dessert"))
    dessert.append(ask)
    if ask == "Ice cream" or ask == "icecrem" or ask == "ice cream" or ask == "icecream" or ask == "Icecream":
        total  = total + 1
print(total,"people chose Ice cream")