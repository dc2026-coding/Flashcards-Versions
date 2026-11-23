import json
import os
import turtle
import random

# Project Start Date: October 24, 2026
# Project Version 1 Date: October 25, 2026
# Project Version 2 Date: November 01, 2026

# Python Project I: Flashcards, First of 4 Projects

# --- Graphics Configuration ---
screen = turtle.Screen()
screen.title("Python Flashcard App")
screen.setup(width=600, height=400)
screen.bgcolor("#f0f4f8")

# A dedicated turtle specifically for rendering text safely onto the window
drawer = turtle.Turtle()
drawer.hideturtle()
drawer.penup()

DATA_FILE = "flashcards.json"

# defines how flashcard functions work
class Flashcard:

    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning

    def __str__(self):
        return f"{self.word} ( {self.meaning} )"


def save_flashcards(cards_list):
    """Saves the current stack of cards back to the JSON file."""
    serializable_data = [
        {"word": c.word, "meaning": c.meaning} for c in cards_list
    ]
    with open(DATA_FILE, "w") as file:
        json.dump(serializable_data, file, indent=4)


def reset_and_preload_filipino():
    """Clears existing memory and loads starter Filipino flashcards."""
    starter_cards = [
        Flashcard("Bahay", "House"),
        Flashcard("Tubig", "Water"),
        Flashcard("Pagkain", "Food"),
        Flashcard("Aso", "Dog"),
        Flashcard("Pusa", "Cat"),
        Flashcard("Salamat", "Thank you"),
        Flashcard("Kaibigan", "Friend"),
        Flashcard("Araw", "Sun"),
    ]
    # Overwrites and clears memories
    save_flashcards(starter_cards)
    return starter_cards


def draw_card_box(width=440, height=600):
    """Draws a larger white card background with a border."""
    drawer.penup()
    drawer.goto(-width / 2, height / 2)
    drawer.pendown()
    drawer.color("#cbd5e1", "#ffffff")  # Border color, Fill color
    drawer.begin_fill()
    for _ in range(2):
        drawer.forward(width)
        drawer.right(90)
        drawer.forward(height)
        drawer.right(90)
    drawer.end_fill()
    drawer.penup()


def display_message(text, color="black", font_size=16):
    """Clears screen, draws a larger card box, and writes text with custom font size."""
    drawer.clear()
    
    # Draw the larger card box
    draw_card_box()
    
    # Write the text on top
    drawer.color(color)
    drawer.goto(0, 0)
    # Using 'font_size' so we can shrink multi-line text
    drawer.write(text, align="center", font=("Arial", font_size, "normal"))


# Main
# Clear memory, load preset
flash = reset_and_preload_filipino()

display_message(f"Memory cleared! Loaded {len(flash)} Filipino flashcards.")

# Add cards
while True:
    choice = screen.textinput(
        "Add More Cards?",
        "Type '0' to add a new card, or '1' to start the test:",
    )
    if choice != "0":
        break

    word = screen.textinput(
        "Add Flashcard", "Enter the Filipino word you want to learn:"
    )
    if word is None:  # User hit 'Cancel'
        break

    meaning = screen.textinput("Add Meaning", f"Enter the meaning of '{word}':")
    if meaning is None:
        break

    flash.append(Flashcard(word, meaning))
    save_flashcards(flash)

# --- Test Mode (Type the Answer) --- (legacy open response)
#if flash:
 #   score = 0
 #   display_message("Starting Test! Look at the pop-up box.")

  #  for card in flash:
  #      # Show the question on the canvas
 #       display_message(f"What does this mean?\n\n👉 {card.word}")
#
   #     # Prompt the user to type in their answer
  #      user_guess = screen.textinput(
 #           "Test Your Memory", f"Type the English meaning of '{card.word}':"
#        )
#
   #     # If the user clicks 'Cancel', end the test early
  #      if user_guess is None:
 #           break
#
  #      # Check answer (case-insensitive and ignores accidental spaces)
 #       if user_guess.strip().lower() == card.meaning.strip().lower():
         #   score += 1
        #    display_message(
       #         f"✅ Correct!\n\n{card.word} = {card.meaning}", color="#2e7d32"
      #      )
     #   else:
    #        display_message(
   #             f"❌ Wrong!\n\nYou typed: '{user_guess}'\nCorrect answer: {card.meaning}",
  #              color="#c62828",
 #           )
#
  #      # Pause so the user can read whether they were right or wrong
 #       screen.textinput("Next Card", "Press OK to continue...")
#
   # display_message(
  #      f"Test finished!\nYou got {score} out of {len(flash)} right.\n\nClose the window to exit."
 #   )
#else:
 #   display_message("Session finished!\nClose the window to exit.")

 # new test mode - mult choice
 # --- Test Mode (Multiple Choice) ---
if flash:
    score = 0
    display_message("Starting Multiple-Choice Test!")
    screen.textinput("Ready?", "Click OK to begin the test...")

    for card in flash:
        # 1. Get 3 random wrong meanings from other cards
        other_cards = [c for c in flash if c != card]
        
        # Ensure we have enough cards for distractors
        if len(other_cards) >= 3:
            distractors = random.sample([c.meaning for c in other_cards], 3)
        else:
            distractors = [c.meaning for c in other_cards]

        # 2. Combine correct answer with distractors and shuffle
        options = distractors + [card.meaning]
        random.shuffle(options)

        # Find the 1-based index of the correct answer
        correct_index = options.index(card.meaning) + 1

        # 3. Format the choices text for the turtle screen
        options_text = f"What is the meaning of:\n\n👉 {card.word}\n\n"
        for i, opt in enumerate(options, 1):
            options_text += f"{i}. {opt}\n"

        display_message(options_text)

        # 4. Prompt user for a number choice (1, 2, 3, or 4)
        user_choice = screen.textinput(
            "Multiple Choice", f"Enter the number (1-{len(options)}) for '{card.word}':"
        )

        if user_choice is None:  # User hit 'Cancel'
            break

        # 5. Check if their input matches the correct index
        try:
            user_num = int(user_choice.strip())
            if user_num == correct_index:
                score += 1
                display_message(
                    f"✅ Correct!\n\n{card.word} = {card.meaning}", color="#2e7d32"
                )
            else:
                display_message(
                    f"❌ Wrong!\n\nCorrect answer was: {correct_index}. {card.meaning}",
                    color="#c62828",
                )
        except ValueError:
            display_message(
                f"⚠️ Invalid input!\n\nCorrect answer was: {correct_index}. {card.meaning}",
                color="#c62828",
            )

        # Pause so the user can read the result
        screen.textinput("Next Card", "Press OK to continue...")

    display_message(
        f"Test finished!\nYou got {score} out of {len(flash)} right.\n\nClose the window to exit."
    )
else:
    display_message("No cards available to test!\nClose the window to exit.")


turtle.done()