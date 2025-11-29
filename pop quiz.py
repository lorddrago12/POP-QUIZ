print("******** POP QUIZ! *********")
total_score = 0
print("First Question: What is the capital of France?")
answer = input("Your answer: ")
if answer.strip().lower() == "paris":
    total_score = total_score + 1
    print("Correct!")
else:
    print("incorrect. The correct answer is Paris.")
print("Your total score is:", total_score)
print("Second Question: What is 2 + 2?")
answer = input("Your answer:")
if answer.strip() == "4":
    total_score = total_score + 1
    print("Correct!")
    print("Your total score is:", total_score)
else:
    print("incorrect. The correct answer is 4.")
    print("Your total score is:", total_score)
