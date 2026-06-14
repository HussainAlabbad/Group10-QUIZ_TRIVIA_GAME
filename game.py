from classes import Quiz, MultipleChoice, TrueFalse, ShortAnswer

def add_question_menu(quiz):
    print("\nChoose question type:")
    print("1) MultipleChoice")
    print("2) True/False")
    print("3) ShortAnswer")

    try:
        q_choice = int(input("Type number: "))
    except:
        print("Invalid choice.")
        return

    match q_choice:
        case 1: qtype = "mc"
        case 2: qtype = "tf"
        case 3: qtype = "short"
        case _: 
            print("Invalid type.")
            return

    text = input("Question text: ")
    correct = input("Correct answer: ")
    cat = input("Category: ")
    diff = input("Difficulty (easy/medium/hard): ")

    match qtype:
        case "mc":
            options = []
            for i in range(4):
                options.append(input(f"Option {i+1}: "))
            q = MultipleChoice(text, correct, cat, diff, options)

        case "tf":
            q = TrueFalse(text, correct, cat, diff)

        case "short":
            q = ShortAnswer(text, correct, cat, diff)

    quiz.add_question(q)
    print("Question added.")


def run_menu(quiz):
    while True:
        print("\n=== QUIZ MENU ===")
        print("1) Add question")
        print("2) Register player")
        print("3) Start round")
        print("4) Show scores")
        print("5) Leaderboard")
        print("6) Category stats")
        print("7) Exit")

        try:
            choice = int(input("Choose: "))
        except:
            print("Invalid number.")
            continue

        match choice:
            case 1:
                add_question_menu(quiz)

            case 2:
                name = input("Player name: ")
                quiz.register_player(name)

            case 3:
                name = input("Player: ")

                print("\nAvailable categories:")
                categories = list(quiz.categories)

                if not categories:
                    print("No categories available. Add a question first.")
                    continue

                for i, c in enumerate(categories, start=1):
                    print(f"{i}) {c}")

                try:
                    cat_choice = int(input("Choose category number: "))
                    cat = categories[cat_choice - 1]
                except:
                    print("Invalid category choice.")
                    continue

                print("\nChoose difficulty:")
                print("1) easy")
                print("2) medium")
                print("3) hard")

                try:
                    diff_choice = int(input("Difficulty number: "))
                    match diff_choice:
                        case 1: diff = "easy"
                        case 2: diff = "medium"
                        case 3: diff = "hard"
                        case _: 
                            print("Invalid difficulty.")
                            continue
                except:
                    print("Invalid difficulty.")
                    continue

                quiz.run_round(name, cat, diff)

            case 4:
                quiz.show_scores()

            case 5:
                quiz.leaderboard()

            case 6:
                quiz.category_stats()

            case 7:
                print("Goodbye.")
                break

            case _:
                print("Invalid choice.")
