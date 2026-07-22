import random

QUESTION_BANK = {
    "Python": [
        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["func", "define", "def", "function"],
            "answer": "C"
        },
        {
            "question": "Which data type is immutable?",
            "options": ["List", "Dictionary", "Set", "Tuple"],
            "answer": "D"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["//", "#", "/*", "--"],
            "answer": "B"
        },
        {
            "question": "What is the output type of input()?",
            "options": ["int", "float", "str", "bool"],
            "answer": "C"
        },
        {
            "question": "Which loop is used to iterate over a sequence?",
            "options": ["for", "repeat", "loop", "do"],
            "answer": "A"
        },
        {
            "question": "Which operator is used for exponentiation?",
            "options": ["^", "**", "//", "%"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to create a class?",
            "options": ["Class", "class", "define", "new"],
            "answer": "B"
        },
        {
            "question": "Which function returns the length of a list?",
            "options": ["count()", "size()", "len()", "length()"],
            "answer": "C"
        },
        {
            "question": "Which keyword is used to handle exceptions?",
            "options": ["catch", "except", "error", "finally"],
            "answer": "B"
        },
        {
            "question": "Which method adds an element to the end of a list?",
            "options": ["insert()", "append()", "extend()", "push()"],
            "answer": "B"
        }
    ],

    "Java": [
        {
            "question": "Who developed Java?",
            "options": ["Microsoft", "Sun Microsystems", "Google", "Apple"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to create an object?",
            "options": ["class", "new", "object", "create"],
            "answer": "B"
        },
        {
            "question": "Which method is the entry point of a Java program?",
            "options": ["run()", "start()", "main()", "init()"],
            "answer": "C"
        },
        {
            "question": "Java is a ____ language.",
            "options": ["Compiled", "Interpreted", "Both", "None"],
            "answer": "C"
        },
        {
            "question": "Which package is imported automatically?",
            "options": ["java.util", "java.io", "java.lang", "java.sql"],
            "answer": "C"
        },
        {
            "question": "Which keyword is used for inheritance?",
            "options": ["implements", "extends", "inherits", "super"],
            "answer": "B"
        },
        {
            "question": "Which operator compares objects?",
            "options": ["==", "equals()", "=", "compare()"],
            "answer": "B"
        },
        {
            "question": "Java supports ____.",
            "options": ["OOP", "Procedural", "Functional", "Assembly"],
            "answer": "A"
        },
        {
            "question": "Which keyword is used to stop inheritance?",
            "options": ["const", "final", "static", "private"],
            "answer": "B"
        },
        {
            "question": "Which loop executes at least once?",
            "options": ["for", "while", "do-while", "foreach"],
            "answer": "C"
        }
    ]
}


def show_subjects():
    print("\nAvailable Subjects:")
    subjects = list(QUESTION_BANK.keys())

    for i, subject in enumerate(subjects, start=1):
        print(f"{i}. {subject}")

    while True:
        choice = input("\nChoose Subject: ")

        if choice.lower() == "q":
            print("👋 Quiz Closed.")
            exit()

        if choice.isdigit() and 1 <= int(choice) <= len(subjects):
            return subjects[int(choice) - 1]

        print("❌ Invalid Choice")


def start_quiz(subject):
    questions = QUESTION_BANK[subject].copy()
    random.shuffle(questions)

    score = 0
    report = []

    print(f"\n========== {subject.upper()} QUIZ ==========\n")

    for i, q in enumerate(questions, start=1):

        print(f"Question {i}")
        print(q["question"])
        print(f"A. {q['options'][0]}")
        print(f"B. {q['options'][1]}")
        print(f"C. {q['options'][2]}")
        print(f"D. {q['options'][3]}")

        while True:
            ans = input("\nEnter Answer (A/B/C/D or q): ").upper()

            if ans == "Q":
                print("\n👋 Quiz Ended.")
                return

            if ans in ["A", "B", "C", "D"]:
                break

            print("❌ Invalid Input")

        correct = ans == q["answer"]

        if correct:
            score += 1

        report.append({
            "Question": i,
            "Your": ans,
            "Correct": q["answer"],
            "Result": "✔" if correct else "✘"
        })

        print("-" * 50)

    print("\n================ QUIZ REPORT ================")
    print(f"Subject : {subject}")
    print(f"Score   : {score}/{len(questions)}")
    print(f"Correct : {score}")
    print(f"Wrong   : {len(questions)-score}")
    print(f"Percent : {(score/len(questions))*100:.2f}%")

    print("\n-----------------------------------------------")
    print(f"{'Q.No':<8}{'Your':<8}{'Correct':<10}{'Result'}")
    print("-----------------------------------------------")

    for r in report:
        print(f"{r['Question']:<8}{r['Your']:<8}{r['Correct']:<10}{r['Result']}")

    print("-----------------------------------------------")

    if score == len(questions):
        print("🏆 Excellent! Perfect Score!")
    elif score >= 8:
        print("🎉 Great Job!")
    elif score >= 5:
        print("😊 Good Attempt!")
    else:
        print("📚 Keep Practicing!")


def main():
    print("=" * 45)
    print("      TERMINAL QUIZ SYSTEM")
    print("=" * 45)
    print("Type 'q' anytime to quit.\n")

    while True:
        subject = show_subjects()
        start_quiz(subject)

        again = input("\nDo you want another quiz? (y/n): ").lower()

        if again != "y":
            print("\n👋 Thank you for using the Quiz System!")
            break


if __name__ == "__main__":
    main()