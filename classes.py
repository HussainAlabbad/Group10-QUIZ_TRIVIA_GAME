class Question:
    # كلاس الأساس لكل أنواع الأسئلة
    def __init__(self, text, correct, category, difficulty):
        self.text = text
        self.correct = correct
        self.category = category
        self.difficulty = difficulty

    def ask(self):
        print(self.text)

    def check_answer(self, ans):
        return False

    def points_value(self):
        return 0


class MultipleChoice(Question):
    # سؤال اختيار من متعدد
    def __init__(self, text, correct, category, difficulty, options):
        super().__init__(text, correct, category, difficulty)
        self.options = options 

    def ask(self):
        print(f"[MC] {self.text}")
        letters = ["A", "B", "C", "D"]
        for i, opt in enumerate(self.options):
            print(f"  {letters[i]}) {opt}")

    def check_answer(self, ans):
        return ans.strip().upper() == self.correct.upper()

    def points_value(self):
        return 10


class TrueFalse(Question):
    # سؤال صح أو خطأ
    def ask(self):
        print(f"[T/F] {self.text} (T/F)")

    def check_answer(self, ans):
        return ans.strip().upper().startswith(self.correct.upper())

    def points_value(self):
        return 5


class ShortAnswer(Question):
    # سؤال إجابة قصيرة
    def ask(self):
        print(f"[Short] {self.text}")

    def check_answer(self, ans):
        return ans.strip().lower() == self.correct.strip().lower()

    def points_value(self):
        return 15


class Player:
    # كلاس اللاعب (اسم + نقاط + تاريخ)
    def __init__(self, name):
        self.name = name
        self._score = 0
        self.history = []

    def add_points(self, n):
        self._score += n

    def get_score(self):
        return self._score

    def record(self, question, correct):
        self.history.append((question.category, question.text, correct))


class Quiz:
    # الكلاس الرئيسي لإدارة اللعبة
    def __init__(self):
        self.questions = []
        self.players = {}
        self.categories = set()

    def add_question(self, q):
        self.questions.append(q)
        self.categories.add(q.category)

    def register_player(self, name):
        if name in self.players:
            print("Player already exists.")
            return
        self.players[name] = Player(name)
        print("Player registered:", name)

    def run_round(self, player_name, category, difficulty):
        if player_name not in self.players:
            print("Player not found.")
            return

        player = self.players[player_name]

        filtered = [
            q for q in self.questions
            if q.category == category and q.difficulty == difficulty
        ]

        if not filtered:
            print("No questions match this category/difficulty.")
            return

        for q in filtered:
            q.ask()
            ans = input("Your answer: ")

            try:
                correct = q.check_answer(ans)
            except:
                print("Invalid answer format.")
                continue

            match difficulty:
                case "easy": mult = 1
                case "medium": mult = 2
                case "hard": mult = 3
                case _: mult = 1

            if correct:
                pts = q.points_value() * mult
                player.add_points(pts)
                print("✓ Correct! +", pts)
            else:
                print("✗ Incorrect.")

            player.record(q, correct)

    def show_scores(self):
        for name, p in self.players.items():
            print(name, ":", p.get_score())

    def leaderboard(self):
        board = [(p.get_score(), name) for name, p in self.players.items()]
        board.sort(reverse=True)

        print("\nTop 5 Players:")
        for score, name in board[:5]:
            print(name, "-", score)

    def category_stats(self):
        for cat in self.categories:
            total = 0
            correct = 0

            for p in self.players.values():
                for entry in p.history:
                    e_cat, text, was_correct = entry
                    if e_cat == cat:
                        total += 1
                        if was_correct:
                            correct += 1

            if total == 0:
                print(cat, ": no answers yet")
            else:
                pct = (correct / total) * 100
                print(f"{cat}: {correct}/{total} ({pct:.1f}%)")
