# for rent we want input rent food snaks electicity charge 

rent=float(input("enter your rent of flat or room:"))
food=float(input("enter your food expences: "))
electricity_charge=float(input("enter your electricity charge: "))
charge_per_unit=int(input("enter your charge per unit: "))
person=int(input("enter the number of person:"))

#calculation

totalBIll=electricity_charge*charge_per_unit
sum=food+rent+totalBIll
per_person=sum/person
print("each person wil pay:",per_person)
print("total bill is:",sum)
print("total electricity bill is:",totalBIll)


