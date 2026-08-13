import csv
import os



# Question Class

class Question:
    def __init__(self, question, options, answer, category, difficulty):
        self.question = question
        self.options = options
        self.answer = answer
        self.category = category
        self.difficulty = difficulty

    def display(self):
        print("\n" + self.question)

        for i, option in enumerate(self.options, 1):
            print(f"{i}. {option}")



# Quiz Class

class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0
        self.attempted = set()

        self.load_questions()

    # Load quiz questions
    def load_questions(self):

        # Tuple used for options
        questions_data = [
            (
                "Which language is used for Python programming?",
                ("Java", "Python", "C++", "HTML"),
                2,
                "Programming",
                "Easy"
            ),

            (
                "Which keyword is used to create a class in Python?",
                ("function", "class", "object", "define"),
                2,
                "Programming",
                "Easy"
            ),

            (
                "Which data type stores key-value pairs?",
                ("List", "Tuple", "Dictionary", "Set"),
                3,
                "Python",
                "Easy"
            ),

            (
                "Which method is used as a constructor in Python?",
                ("__start__", "__init__", "__create__", "__newclass__"),
                2,
                "OOP",
                "Medium"
            ),

            (
                "Which collection does not allow duplicate values?",
                ("List", "Tuple", "Set", "Dictionary"),
                3,
                "Python",
                "Medium"
            ),

            (
                "What does CSV stand for?",
                (
                    "Comma Separated Values",
                    "Computer Stored Values",
                    "Common Separated Variables",
                    "Code Stored Values"
                ),
                1,
                "File Handling",
                "Medium"
            )
        ]

        for data in questions_data:
            question = Question(
                data[0],
                data[1],
                data[2],
                data[3],
                data[4]
            )

            self.questions.append(question)

    # Start the quiz
    def start_quiz(self):

        if not self.questions:
            print("No questions available.")
            return

        self.score = 0
        self.attempted = set()

        print("\n===== START QUIZ =====")
        print("Answer each question by entering the option number.")

        for index, question in enumerate(self.questions):

            question.display()

            while True:
                try:
                    choice = int(input("Enter your answer: "))

                    if choice < 1 or choice > len(question.options):
                        print("Please enter a valid option number.")
                        continue

                    break

                except ValueError:
                    print("Invalid input! Please enter a number.")

            self.attempted.add(index)

            if choice == question.answer:
                print("Correct!")
                self.score += 1
            else:
                print(
                    f"Wrong! Correct answer: "
                    f"{question.options[question.answer - 1]}"
                )

        self.show_result()
        self.save_score()

    # Display result
    def show_result(self):

        total = len(self.questions)
        percentage = (self.score / total) * 100

        print("\n===== QUIZ RESULT =====")
        print(f"Correct Answers : {self.score}")
        print(f"Wrong Answers   : {total - self.score}")
        print(f"Total Questions : {total}")
        print(f"Score           : {percentage:.2f}%")

        if percentage >= 80:
            print("Excellent performance!")
        elif percentage >= 50:
            print("Good job! Keep practicing.")
        else:
            print("Keep learning and try again!")

    # Save score to CSV file
    def save_score(self):

        file_exists = os.path.exists("quiz_scores.csv")

        with open("quiz_scores.csv", "a", newline="") as file:

            writer = csv.writer(file)

            if not file_exists:
                writer.writerow(["Score", "Total", "Percentage"])

            total = len(self.questions)
            percentage = (self.score / total) * 100

            writer.writerow([
                self.score,
                total,
                f"{percentage:.2f}"
            ])

        print("Your score has been saved.")



# View Previous Scores

def view_scores():

    if not os.path.exists("quiz_scores.csv"):
        print("\nNo previous scores found.")
        return

    print("\n===== PREVIOUS SCORES =====")

    try:
        with open("quiz_scores.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            found = False

            for number, row in enumerate(reader, 1):
                found = True

                print(
                    f"Attempt {number}: "
                    f"{row['Score']}/{row['Total']} "
                    f"({row['Percentage']}%)"
                )

            if not found:
                print("No scores available.")

    except FileNotFoundError:
        print("Score file not found.")



# Quiz Instructions

def show_instructions():

    print("\n===== QUIZ INSTRUCTIONS =====")
    print("1. The quiz contains multiple-choice questions.")
    print("2. Enter the number of your chosen answer.")
    print("3. Each correct answer gives you 1 mark.")
    print("4. There is no negative marking.")
    print("5. Your score will be saved automatically.")
    print("6. You can view your previous scores from the menu.")


# Main Menu

def main():

    quiz = Quiz()

    while True:

        print("\n================================")
        print("       QUIZ APPLICATION")
        print("================================")
        print("1. Start Quiz")
        print("2. View Previous Scores")
        print("3. Quiz Instructions")
        print("4. Exit")
        print("================================")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                quiz.start_quiz()

            elif choice == 2:
                view_scores()

            elif choice == 3:
                show_instructions()

            elif choice == 4:
                print("\nThank you for using Quiz Application!")
                break

            else:
                print("Invalid choice! Please select 1-4.")

        except ValueError:
            print("Invalid input! Please enter a number.")



# Run the Application
if __name__ == "__main__":
    main()