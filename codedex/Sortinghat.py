
g,r,h,s=0,0,0,0

print("Answer the following questions to find your house! \n")


q1=int(input("Q1) Do you like dawn or dusk?\n 1) Dawn\n 2) Dusk\n Answer: "))

if q1==1:
  g+=1
  r+=1

elif q1==2:
  h+=1
  s+=1

else: print("Wrong Input")


q2=int(input("Q2) When I’m dead, I want people to remember me as:\n 1) The Good\n 2) The Great\n 3) The Wise\n 4) The Bold\n Answer: "))

if q2==1:
  h+=2

elif q2==2:
  s+=2

elif q2==3:
  r+=2

elif q2==4:
  g+=2

else: print("Wrong Input")


q3=int(input("Q3) Which kind of instrument most pleases your ear?\n 1) The violin\n 2) The trumpet\n 3) The piano\n 4) The drum\n Answer: "))

if q3==1:
  s+=4
elif q3==2:
  h+=4
elif q3==3:
  r+=4
elif q3==4:
  g+=4
else: print("Wrong Input")



print("The score for each house in order Gryffindor, Hufflepuff, RavenClaw, Slyhterin is: ",g,h,r,s)