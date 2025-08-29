discOnLap = .1
discOnDesk = .05

lapPrice = float(input("Enter the base cost laptop(s): "))
deskPrice = float(input("Enter the base cost of desktop(s): "))

lapDisc = lapPrice*discOnLap
deskDisc = deskPrice*discOnDesk

totalDisc = lapDisc + deskDisc

print("The total discount on laptop(s) and desktop(s) is",totalDisc)