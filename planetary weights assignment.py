# Name: Aidan
# Assignment: Planetary Weights
# Reflection: I enjoyed this as a nice, quick ease into what we've been learning thus far.
# While I didn't struggle with this assignemnt in particular, I will say that generally remembering the order of where to put which commands has been a little difficult to wrap my head around.
# The formatting options were used to ensure that every float had a limit of two decimal places after the period.
# 1. I learned how to properly align in columns 2. How to convert weight/numbers 3. What my weight would be on various planets



MERCURY = .38
VENUS = .91
MOON = .165
MARS = .38
JUPITER = 2.34
SATURN = .93
URANUS = .92
NEPTUNE = 1.12
PLUTO = .066

sNameAT = input("What is your name?")
fWeightAT = float(input(f"What is {sNameAT}'s weight: "))


fMercuryWtAT = fWeightAT * MERCURY
fVenusWtAT = fWeightAT * VENUS
fMoonWtAT = fWeightAT * MOON
fMarsWtAT = fWeightAT * MARS
fJupiterWtAT = fWeightAT * JUPITER
fSaturnWtAT = fWeightAT * SATURN
fUranusWtAT = fWeightAT * URANUS
fNeptuneWtAT = fWeightAT * NEPTUNE
fPlutoWtAT = fWeightAT * PLUTO



print(f"on Mercury          {fMercuryWtAT:.2f}")
print(f"on Venus            {fVenusWtAT:.2f}")
print(f"on Moon             {fMoonWtAT:.2f}")
print(f"on Mars             {fMarsWtAT:.2f}")
print(f"on Jupiter          {fJupiterWtAT:.2f}")
print(f"on Saturn           {fSaturnWtAT:.2f}")
print(f"on Uranus           {fUranusWtAT:.2f}")
print(f"on Neptune          {fNeptuneWtAT:.2f}")
print(f"on Pluto            {fPlutoWtAT:.2f}")
