emName = input("Enter the employee's name: ")
basicSalary = float(input("Enter the basic salary: "))

dA = .2*basicSalary
hRA = .15*basicSalary
pF = .092*basicSalary

netPay = basicSalary + hRA
grossPay = netPay - pF

print("\t Employee Salary Details \n Employee Name is:",emName,"\n Total Gross Pay: Rs",grossPay,"\n Total Net Pay: Rs",netPay)