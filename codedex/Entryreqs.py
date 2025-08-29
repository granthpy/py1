# Write code below 💖
height=float(input("Enter your height: "))
credits=float(input("How many credits do you have? "))
if height>=137 and credits>+10:
  print("Enjoy the ride!")
elif credits>=10 and not height>=137:
  print("You are not tall enough to ride.")
elif height>=137 and not credits>=10:
  print("You don't have enough credits.")
else:
  print("You don't meet either requirement")
