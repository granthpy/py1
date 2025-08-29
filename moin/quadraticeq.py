import math
a=float(input("Enter the coefficient of x^2: "))
b=float(input("Enter the coefficient of x: "))
c=float(input("Enter the constant term: "))
x=[(-b+math.sqrt(b**2-4*a*c))/(2*a),(-b-(b**2-4*a*c)**0.5)/(2*a)]
print(x[0])
print("The solutions for x are",x[0],"and",x[1])