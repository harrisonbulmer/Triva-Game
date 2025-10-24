import random


def welcome():
    print("""\n----------------Welcome-----------------
This is a triva game would you like to play?

1. Play
2. Exit
          """)
    while True:

        choice = input("Choice: ").strip()
        if choice == "1":
            print("Thank you for playing")
            game()
            break
        elif choice == "2":
            print("Goodbye!")
            exit()
        else:
            print("Invalid Input")
            continue


def game():
    questions = [
        {
            "question": "Which country has the longest coastline",
            "answer": "Canada"
        },
        {
            "question": "What planet is known as the red planet",
            "answer": "Mars"
        },
        {
            "question": "What does RAM stand for",
            "answer": "Random Access Memory"    
        },
        {
            "question": "What is the capital city of France?",
            "answer": "Paris"
        },
        {
            "question": "Who wrote the play 'Romeo and Juliet'?",
            "answer": "William Shakespeare"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "answer": "Pacific Ocean"
        },
        {
            "question": "In what year did the Titanic sink?",
            "answer": "1912"
        },
        {
            "question": "What is the chemical symbol for gold?",
            "answer": "Au"
        },
        {
            "question": "Who painted the Mona Lisa?",
            "answer": "Leonardo da Vinci"
        },
        {
            "question": "Which country hosted the 2020 Summer Olympics?",
            "answer": "Japan"
        },
        {
            "question": "What is the tallest mountain in the world?",
            "answer": "Mount Everest"
        },
        {
            "question": "How many continents are there?",
            "answer": "7"
        },
    ]

    score = 0
    questionNum = 1

    while questions:
        qa = random.choice(questions)
        
        userAnswer = input(f"\nQ{questionNum}: {qa['question']}: ").strip()
        if userAnswer.lower() == qa['answer'].lower():
            print("That is correct!")
            score += 1
        else:
            print(f"That is incorrect. The answer was: {qa['answer']}")

        questions.remove(qa)
        questionNum += 1
    print(f"You got {score}/{questionNum - 1}")

welcome()