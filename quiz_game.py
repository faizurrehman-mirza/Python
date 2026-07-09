# Python quiz game

questions = (
    "What is Python?",
    "Which function is used to take input from the user?",
    "Which function is used to display output on the screen?",
    "Which of the following is a mutable data type in Python?",
    "What does the len() function return?",
)

options = (
    (
        "A. A database",
        "B. A programming language",
        "C. An operating system",
        "D. A web browser",
    ),
    ("A. print()", "B. input()", "C. type()", "D.len()"),
    ("A. show()", "B. display()", "C. print()", "D. output()"),
    ("A. Tuple", "B. String", "C. List", "D. Integer"),
    (
        "A. The largest value in a list",
        "B. The data type of a variable",
        "C. The number of characters or elements in an object",
        "D. The memory size of a variable",
    ),
)

answers = ("B", "B", "C", "C", "C")
guesses = []
score = 0
question_num = 0


for question in questions :
    print()
    print(f"{questions.index(question)+1}. {question}")
    
    for  option in options[question_num]:
        print(option)

    guess = input("Enter your answer (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score +=1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answers")
    

    
    question_num +=1
   
print("-"*20)
print("RESULT")
print("-"*20)

print("answers: ", end = " ")
for answer in answers:
    print(answer, end = " ")

print()

print("guesses: ", end = " ")
for guess in guesses:
    print(guess, end = " ")
       
score = int(score / len(questions) * 100)
print()
print(f"Your score is: {score}")