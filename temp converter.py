#Name: Aidan
#Assigment: Temp Converter
#Reflection: I like the idea of putting the use of if/elif/else to the test, and I like how they're utilized
# While I do like the idea of using if/elif/else, I found it a little confusing and it's something I will need more practice with
# If/else only allows for two outcomes (if, or else) whereas if/elif/else allows for multiple different outcomes. This assignment required the use of all of these besides elif.

print("Welcome, Aidan!")
print("Aidan's Temp Converter:")

GetTempAT = input("Enter a temperature: ")
TempAT = float(GetTempAT)
ForC_AT = input("Is the temp F for Farenheit or C for Celsius? ")

if ForC_AT == "C":
    if TempAT > 100:
        print("Temp can not be > 100")
    else:
        farenheit = (tempAT * 9/5) + 32
        print(f"The Farenheit equivalent is: {farenheit:.1f}")

if ForC_AT == "F":
    if TempAT > 212:
        print("Temp can not be > 212")
    else:
        celsius = (TempAT - 32) * 5/9
        print (f"The Celsius equivalent is: {celsius:.1f}")

else:
         print("You must enter a F or C")
  
    
