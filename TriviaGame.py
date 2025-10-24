import random

print("""\n----------------Welcome-----------------
This is a triva game would you like to play?

1. Play
2. Exit
          """)
while True:
        
    choice = input("Choice: ").strip()
    if choice == "1":
        print("Thank you for playing")
        break
    elif choice == "2":
        print("Goodbye!")
        exit()
    else:
        print("Invalid Input")
        continue