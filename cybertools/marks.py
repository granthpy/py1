roll = int(input("Enter your roll no: "))
stname = input("Enter your name: ")
marks = [
         float(input("Enter your marks in Maths: ")),
         float(input("Enter your marks in Science: ")),
         float(input("Enter your marks in SST: ")),
         float(input("Enter your marks in English: ")),
         float(input("Enter your marks in Hindi: ")),
        ]
totalMarks = sum(marks)
percentage = totalMarks/len(marks)
print("The total marks are",totalMarks,"with a percentage of",percentage)