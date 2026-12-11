field1 = 100
field2 = 150
field3 = 200
field4 = 180
field5 = 160
total = field1 + field2 + field3 + field4 + field5
average = total/5
print("Total harvest:", total,"kg")
print("Average harvest:", average,"kg")
price_per_kg = 18
earning= total * price_per_kg
print("Total earnings : Rs.",earning)
bags = total // 30
leftover = total % 30
print("Full bags packed:",bags)
print("Leftover grain:",leftover,"kg")
last_year= 1800
print("Better than last year ?:",total>last_year)
print("Same as last year ?:",total==last_year)
print("At least as good ?:",total>=last_year)
total+= 50
print("After bonus crop:",total,"kg")
total-= 20
print("After seed reserve:",total,"kg")
bags= total // 30
print("Last Bags are packed:",bags)