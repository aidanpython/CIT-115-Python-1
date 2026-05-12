#Name: Aidan
#Assignment: Grade Analyzer
#Reflection: I liked that this was a more difficult assignment that really tests your knowledge. I also liked how some parts were trickier while others gave you a break
# I struggled a lot with the drop commands/formula. It could definitely be better optimized and I will probably end up reworking it when I get the chance
# You subtract the smallest value from the total sum. only a few nested if statments were used.
# 1. how to create a code analyzer 2. how to effectively use elif 3. how to effectively use sys.exit



iNameAT = input("Name of person that we are calculating the grades for: ")
iTest1AT = int(input("Enter test 1: "))
iTest2AT = int(input("Enter test 2: "))
iTest3AT = int(input("Enter test 3: "))
iTest4AT = int(input("Enter test 4: "))

if iTest1AT < 0 or iTest2AT < 0 or iTest3AT < 0 or iTest4AT < 0:
    print("Test scores must be greater than 0")
    import sys
    sys.exit(0)

sDropLowestAT = input("Drop Lowest Y or N?: ")

if sDropLowestAT != 'Y' or sDropLowestAT != 'Y' and sDropLowestAT != 'N' or sDropLowestAT != 'n':
    print("Enter Y or N to drop the lowest grade.")

if iTest1AT < 0 or iTest2AT < 0 or iTest3AT < 0 or iTest4AT < 0:
    print("Score must be greater than 0")
    import sys
    sys.exit(0)

if sDropLowestAT == 'Y' or sDropLowestAT == "y":
    if iTest1AT <= iTest2AT and iTest1AT <= iTest3AT and iTest1AT <= iTest4AT:
        fAvgAT = (iTest2AT + iTestAT3 + iTestAT4) / 3
    elif iTest2AT <= iTest1AT and iTest2AT <= iTest3AT and iTest2AT <= iTest4AT:
        fAvgAT = (iTest1AT + iTest3AT + iTest4AT) / 3
    elif iTest1AT <= iTest1AT and iTest3AT <= iTest2AT and iTest3AT <= iTest4AT:
        fAvgAT = (iTest1AT + iTest2AT + iTest4AT) / 3
    else:
        fAvgAT = (iTest1AT + iTest2AT + iTest3AT) / 3

if fAvgAT >= 97.0:
    sLetterGradeAT = "A+"
elif fAvgAT >= 93.0:
    sLetterGradeAT = "A"
elif fAvgAT >= 90.0:
    sLetterGradeAT = "A-"
elif fAvgAT >= 87.0:
    sLetterGradeAT = "B+"
elif fAvgAT >= 84.0:
    sLetterGradeAT = "B"
elif fAvgAT >= 80.0:
    sLetterGradeAT = "B-"
elif fAvgAT >= 77.0:
    sLetterGradeAT = "C+"
elif fAvgAT >= 74.0:
    sLetterGradeAT = "C"
elif fAvgAT >= 70.0:
    sLetterGradeAT = "C-"
elif fAvgAT >= 67.0:
    sLetterGradeAT = "D+"
elif fAvgAT >= 64.0:
    sLetterGradeAT = "D"
elif fAvgAT >= 60.0:
    sLetterGradeAT = "D-"
else: 
    sLetterGradeAT = "F"

print(f"Name: {iNameAT}")
print(f"Test Average: {fAvgAT:.1f}")
print(f"Letter grade: {sLetterGradeAT}")

    
