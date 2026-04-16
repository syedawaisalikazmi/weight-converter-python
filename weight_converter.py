#weight converter
weight=float(input("enter your weight: "))
unit=input("select unit Kilograms or Pounds(K or L): ")
if unit=="K"or unit=="kilograms":
    weight=weight*2.205
    cnvrt="Lbs"
    print(f"your weight is {round(weight,2)} {cnvrt}")
elif unit=="L"or unit=="pounds":
    weight=weight/2.205
    cnvrt="Kg"
    print(f"your weight is {round(weight,2)} {cnvrt}")
else:
    print("the Unit is not enter correctly")
    
