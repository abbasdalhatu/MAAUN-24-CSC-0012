

quiz = [
    {
        "question": "What is the capital of Nigeria?",
        "options": ["A. Lagos", "B. Abuja", "C. Kano", "D. Ibadan"],
        "correct_answer": "B"
    },
    {
        "question": "Which data type stores multiple values in Python?",
        "options": ["A. int", "B. float", "C. list", "D. string"],
        "correct_answer": "C"
    },
    {
        "question": "What symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "correct_answer": "C"
    }
]


def calculate_percentage(score, total):
    return (score / total) * 100


def run_quiz():
    score = 0

    for question in quiz:
        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        user_answer = input("Enter your answer (A, B, C, D): ").strip().upper()

        if user_answer == question["correct_answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")
            print("Correct answer is:", question["correct_answer"])

    total_questions = len(quiz)
    percentage = calculate_percentage(score, total_questions)

    print("\nQuiz Completed")
    print("Your score:", score, "out of", total_questions)
    print("Your percentage:", percentage, "%")

    if percentage >= 50:
        print("Status: PASS")
    else:
        print("Status: FAIL")


run_quiz()