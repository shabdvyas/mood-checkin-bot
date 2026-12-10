#!/usr/bin/env python3
"""Mood Check-in Bot - checks how you feel, suggests coping tips and a journal prompt."""
TIPS = {
    "happy": ["Enjoy it! Tell a friend what made you happy today.", "Write down this good moment so you can re-read it later."],
    "sad": ["It's okay to feel sad. Talk to someone you trust.", "Go for a short walk or listen to your favourite song."],
    "stressed": ["Take 3 slow deep breaths: in for 4, hold for 4, out for 4.", "Write down the one thing worrying you most, then one small step to handle it."],
    "angry": ["Pause before reacting. Drink some water and count to 10.", "Go for a walk or do some exercise to release the energy."],
    "tired": ["Rest is productive too. Try a 20-minute nap or an early night.", "Drink water and step away from screens for a while."],
    "bored": ["Try something new for 10 minutes - draw, read, or learn a word in a new language.", "Teach someone something you already know."],
    "anxious": ["Name 5 things you can see, 4 you can touch, 3 you can hear - it grounds you.", "Talk it out with a friend, parent or teacher."],
}
PROMPTS = [
    "What was the best moment of your day, and why?",
    "What is one thing you are grateful for right now?",
    "If today had a title, what would it be?",
    "What would you tell a friend who felt exactly like you do now?",
]

def advice_for(mood, score):
    if score <= 3:
        return "That sounds tough. Please talk to a parent, teacher or friend today - you don't have to carry it alone."
    if score <= 6:
        return "A middle day. One small kind thing for yourself could lift it."
    return "Great to hear! Keep doing whatever is working."

def main():
    print("=== Mood Check-in Bot ===")
    print("A quick daily check-in. Moods: happy, sad, stressed, angry, tired, bored, anxious")
    print("Type 'quit' at any prompt to exit.\n")
    try:
        while True:
            mood = input("How are you feeling today? ").strip().lower()
            if mood in ("quit", "exit", "bye"):
                print("Take care of yourself. I'm here whenever you need a check-in.")
                break
            if mood not in TIPS:
                print(f"I know these moods: {', '.join(TIPS)}. Pick the closest one.")
                continue
            try:
                score = int(input("Rate your day from 1 (worst) to 10 (best): "))
                score = max(1, min(10, score))
            except ValueError:
                score = 5
                print("Using 5 as a neutral score.")
            print(f"\nYou feel {mood} and rated your day {score}/10.")
            print(advice_for(mood, score))
            print("\nTry this:")
            for tip in TIPS[mood]:
                print(f"  - {tip}")
            import random
            print(f"\nJournal prompt: {random.choice(PROMPTS)}")
            again = input("\nCheck in again? (yes/no): ").strip().lower()
            if again not in ("yes", "y"):
                print("Take care of yourself. I'm here whenever you need a check-in.")
                break
    except (EOFError, KeyboardInterrupt):
        print("\nTake care of yourself!")

if __name__ == "__main__":
    main()
