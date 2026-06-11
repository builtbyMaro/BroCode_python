questions = ("1. Where is Rome located?",
             "2. What is the biggest country in the world?",
             "3. What is the fastest land animal?",
             "4. What is the biggest 4 digit number?",
             "5. How many main built-in data types are commonly taught in Python?")

options = (("A. France", "B. Italy", "C. Spain", "D. Germany"),
           
           ("A. Canada", "B. China", "C. Russia", "D. USA"),
           
           ("A. Lion", "B. Cheetah", "C. Tiger", "D. Horse"),
           
           ("A. 999", "B. 10000", "C. 9999", "D. 9000"),
           
           ("A. 4", "B. 7", "C. 10", "D. 14"))

answers = ("b", "c", "b", "c", "b")
guesses = []
score = 0
question_num = 0

# MY VERSION
option_index = 0

for question in questions:
    print("--------------------")
    print(question)
    for option in options[option_index]:
        print(option)
    answer = input("Enter your answer (A/B/C/D): ").lower()
    choice = ["a", "b", "c", "d"]
    while not choice.count(answer):
        answer = input("Please enter A/B/C/D: ").lower()
    else:
        guesses.append(answer)
    option_index += 1

guesses_index = 0

for guess in guesses:
    if guess == answers[guesses_index]:
        print("--------------")
        print(f"You got question {guesses_index + 1} correct.")
        score += 1
    else:
        print("--------------")
        print(f"You got question {guesses_index + 1} wrong.")
    guesses_index += 1

print("---------------")
print(f"You got a total of {score}/{len(questions)}")


#VERSION FROM TUTORIAL (Bro Code)
# for question in questions:
#     print("------------")
#     print(question)
#     for option in options[question_num]:
#         print(option)

#     guess = input("Enter (A, B, C, D)").lower()
#     guesses.append(guess)
#     if guess == answers[question_num]:
#         score += 1
#         print("Correct")
#     else:
#         print("Incorrect")
#         print(f"{answers[question_num]} is the correct answer")
#     question_num += 1

# print("-----------------")
# print("     RESULTS     ")
# print("-----------------")

# print("answers: ", end = "")
# for answer in answers:
#     print(answer, end = " ")
# print() 

# print("guesses: ", end = "")
# for guess in guesses:
#     print(guess, end = " ")
# print()

# score = (score / len(questions) * 100)
# print(f"Your score is: {score}%")