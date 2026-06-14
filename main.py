# PROJECT 10 : QUIZ / TRIVIA GAME 🎮

from classes import Quiz, MultipleChoice, TrueFalse, ShortAnswer
from game import run_menu

def main():
    quiz = Quiz()

    quiz.add_question(MultipleChoice(
        "What's the output of print(2 ** 3)?",
        "B",
        "Python",
        "easy",
        ["6", "8", "9", "23"]
    ))

    quiz.add_question(TrueFalse(
        "A tuple can be modified after creation.",
        "F",
        "Python",
        "easy"
    ))

    quiz.add_question(ShortAnswer(
        "What keyword defines a function in Python?",
        "def",
        "Python",
        "easy"
    ))

    for name in ["Sara", "Omar", "Fatima", "Hussain"]:
        quiz.register_player(name)

    run_menu(quiz)


if __name__ == "__main__":
    main()
