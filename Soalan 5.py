print("Question 5 – Access Control System (Nested if-else)")

staff=input("Are you a staff?\nEnter [y/n]: ").lower()
if staff == "y":
    acc=int(input("What your access level?\n:"))
    if acc >= 5:
        print("Access granted")
    else: print("Access denied: insufficient level")
else:print("Access denied: staff only")