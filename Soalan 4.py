print("Question 4 – Grade Classification (Nested if-else)")

score=int(input("Please enter your score: "))
if score >= 80:
    print("Grade A")
elif score in range(60,80):
    print("Grade B")
elif score in range(50,60):
    print("Grade C")
else: print("Fail") 