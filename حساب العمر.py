from datetime import date
age = int(input("how old are you? \n"))
print("You were born in the year " + str(int(date.today().year - age)))