#Name: Derrick Chan
#Date of this Version: December 20, 2026
#What has been accomplished: Presets have been added to hopefully allow tagalog learners begin learning tagalog, the PRESETS have some basic nouns, pronouns, and greetings. Instead of relying on a .json file now, through hardcoded presets! I've decided to shift it from a more modular tool to 
#an easier to read, more focused one, in order to supplement my tagalog learning, and hopefully others' as well. THe presetes are defined, and then called, and are selected through the menu at the start. Basically, each preset has an index it calls, and it shuffles them, using the 'random' module
#and then lets you choose. Next, I seek to add a dictionary or vocab book.

import random
import turtle

screen = turtle.Screen()
screen.title("Tagalog Flashcard App")
screen.setup(width=640, height=440)
screen.bgcolor("#f0f4f8")
screen.tracer(0)

drawer = turtle.Turtle()
drawer.hideturtle()
drawer.penup()


class Flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning


PRESETS = {
    "Greetings & Basics": [
        Flashcard("Magandang araw", "Good day"),
        Flashcard("Salamat", "Thank you"),
        Flashcard("Oo", "Yes"),
        Flashcard("Hindi", "No"),
        Flashcard("Pasensya na", "Sorry / Excuse me"),
    ],
    "Everyday Nouns": [
        Flashcard("Bahay", "House"),
        Flashcard("Tubig", "Water"),
        Flashcard("Pagkain", "Food"),
        Flashcard("Aso", "Dog"),
        Flashcard("Pusa", "Cat"),
    ],
    "Pronouns & People": [
        Flashcard("Ako", "I / Me"),
        Flashcard("Ikaw", "You (singular)"),
        Flashcard("Siya", "He / She"),
        Flashcard("Kaibigan", "Friend"),
        Flashcard("Pamilya", "Family"),
    ],
}


class QuizController:
    def __init__(self, presets):
        self.presets = presets
        self.preset_names = list(presets.keys())
        self.selected_preset = None
        self.deck = []
        self.index = 0
        self.score = 0
        self.phase = "preset"  # "preset", "question", "feedback", "done"
        self.options = []
        self.correct_index = 0
        self.feedback_text = ""
        self.feedback_color = "black"
        self.hitboxes = []
        self.render()

    def select_preset(self, num):
        if self.phase != "preset" or not (1 <= num <= len(self.preset_names)):
            return

        name = self.preset_names[num - 1]
        self.selected_preset = name
        self.deck = self.presets[name][:]
        random.shuffle(self.deck)
        self.index = 0
        self.score = 0
        self.setup_question()

    def setup_question(self):
        if self.index >= len(self.deck):
            self.phase = "done"
            self.render()
            return

        card = self.deck[self.index]
        others = [c.meaning for c in self.deck if c != card]
        k = min(3, len(others))
        self.options = random.sample(others, k) + [card.meaning]
        random.shuffle(self.options)
        self.correct_index = self.options.index(card.meaning) + 1
        self.phase = "question"
        self.render()

    def submit_choice(self, num):
        if self.phase != "question" or not (1 <= num <= len(self.options)):
            return

        card = self.deck[self.index]
        if num == self.correct_index:
            self.score += 1
            self.feedback_text = f"Correct! {card.word} = {card.meaning}"
            self.feedback_color = "#15803d"
        else:
            self.feedback_text = (
                f"Not quite. Answer: {self.correct_index}. {card.meaning}"
            )
            self.feedback_color = "#b91c1c"

        self.phase = "feedback"
        self.render()

    def next_card(self):
        if self.phase == "feedback":
            self.index += 1
            self.setup_question()

    def draw_box(self, x1, y1, x2, y2, fill="#ffffff", border="#cbd5e1"):
        drawer.goto(x1, y2)
        drawer.pendown()
        drawer.color(border, fill)
        drawer.begin_fill()
        for _ in range(2):
            drawer.forward(x2 - x1)
            drawer.right(90)
            drawer.forward(y2 - y1)
            drawer.right(90)
        drawer.end_fill()
        drawer.penup()

    def render_preset_screen(self):
        drawer.color("#1e293b")
        drawer.goto(-290, 185)
        drawer.write("Choose a Tagalog Preset", font=("Arial", 13, "bold"))

        self.draw_box(-260, -155, 260, 155)
        drawer.color("#0f172a")
        drawer.goto(0, 100)
        drawer.write(
            "Select a Starter Deck",
            align="center",
            font=("Arial", 18, "bold"),
        )

        top_y = 55
        box_h = 44
        gap = 12
        for idx, name in enumerate(self.preset_names, start=1):
            y2 = top_y - (idx - 1) * (box_h + gap)
            y1 = y2 - box_h
            x1, x2 = -220, 220
            self.draw_box(x1, y1, x2, y2, fill="#f8fafc", border="#94a3b8")
            self.hitboxes.append((x1, y1, x2, y2, ("preset", idx)))

            count = len(self.presets[name])
            drawer.color("#1e293b")
            drawer.goto(-205, y1 + 14)
            drawer.write(
                f"{idx}. {name} ({count} cards)", font=("Arial", 13, "normal")
            )

        drawer.color("#64748b")
        drawer.goto(0, -182)
        drawer.write(
            "Press 1-3 or click a deck",
            align="center",
            font=("Arial", 11, "normal"),
        )

    def render(self):
        drawer.clear()
        self.hitboxes = []

        if self.phase == "preset":
            self.render_preset_screen()
            screen.update()
            return

        total = len(self.deck)
        shown_num = min(self.index + 1, total) if total else 0
        drawer.color("#1e293b")
        drawer.goto(-290, 185)
        drawer.write(
            f"{self.selected_preset}  |  Card {shown_num}/{total}  |  Score: {self.score}",
            font=("Arial", 12, "bold"),
        )

        if self.phase == "done":
            self.draw_box(-240, -110, 240, 120)
            drawer.color("#0f172a")
            drawer.goto(0, 20)
            drawer.write(
                f"Test Complete!\nScore: {self.score} / {total}",
                align="center",
                font=("Arial", 20, "bold"),
            )
            screen.update()
            return

        card = self.deck[self.index]
        self.draw_box(-260, -155, 260, 155)
        drawer.color("#0f172a")
        drawer.goto(0, 95)
        drawer.write(
            f"What does '{card.word}' mean?",
            align="center",
            font=("Arial", 18, "bold"),
        )

        top_y = 55
        box_h = 36
        gap = 8
        for idx, opt in enumerate(self.options, start=1):
            y2 = top_y - (idx - 1) * (box_h + gap)
            y1 = y2 - box_h
            x1, x2 = -220, 220
            self.draw_box(x1, y1, x2, y2, fill="#f8fafc", border="#94a3b8")
            self.hitboxes.append((x1, y1, x2, y2, ("choice", idx)))

            drawer.color("#1e293b")
            drawer.goto(-205, y1 + 10)
            drawer.write(f"{idx}. {opt}", font=("Arial", 13, "normal"))

        if self.phase == "feedback":
            drawer.color(self.feedback_color)
            drawer.goto(0, -135)
            drawer.write(
                self.feedback_text, align="center", font=("Arial", 13, "bold")
            )

            nx1, ny1, nx2, ny2 = 135, -195, 260, -165
            self.draw_box(nx1, ny1, nx2, ny2, fill="#dbeafe", border="#3b82f6")
            self.hitboxes.append((nx1, ny1, nx2, ny2, ("next", None)))
            drawer.color("#1d4ed8")
            drawer.goto((nx1 + nx2) / 2, ny1 + 8)
            drawer.write("Next (N)", align="center", font=("Arial", 12, "bold"))
        else:
            drawer.color("#64748b")
            drawer.goto(0, -182)
            drawer.write(
                "Press 1-4 or click an option",
                align="center",
                font=("Arial", 11, "normal"),
            )

        screen.update()

    def handle_number(self, num):
        if self.phase == "preset":
            self.select_preset(num)
        elif self.phase == "question":
            self.submit_choice(num)

    def handle_click(self, x, y):
        for x1, y1, x2, y2, action in self.hitboxes:
            if x1 <= x <= x2 and y1 <= y <= y2:
                kind, value = action
                if kind == "preset":
                    self.select_preset(value)
                elif kind == "choice":
                    self.submit_choice(value)
                elif kind == "next":
                    self.next_card()
                return


quiz = QuizController(PRESETS)

screen.listen()
screen.onkey(lambda: quiz.handle_number(1), "1")
screen.onkey(lambda: quiz.handle_number(2), "2")
screen.onkey(lambda: quiz.handle_number(3), "3")
screen.onkey(lambda: quiz.handle_number(4), "4")
screen.onkey(quiz.next_card, "n")
screen.onkey(quiz.next_card, "N")
screen.onclick(quiz.handle_click)

turtle.done()