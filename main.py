import requests
import random
import html

API_URL = "https://opentdb.com/api.php?amount=5&type=multiple"


def get_trivia_questions():
    """Fetch 5 multiple-choice trivia questions from the Open Trivia DB API."""
    response = requests.get(API_URL)

    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data["results"]:
            return data["results"]

    return None


def run_quiz():
    questions = get_trivia_questions()

    if not questions:
        print("Failed to fetch trivia questions.")
        return

    print("\n🎉 Welcome to the Trivia Quiz! 🎉\n")
    score = 0

    for i, q in enumerate(questions, start=1):
        # Decode any HTML characters in text (quotes, symbols, etc.)
        question_text = html.unescape(q["question"])
        correct_answer = html.unescape(q["correct_answer"])
        incorrect_answers = [html.unescape(ans) for ans in q["incorrect_answers"]]

        # Build list of answer options and shuffle them
        options = incorrect_answers + [correct_answer]
        random.shuffle(options)

        # Display question
        print(f"\nQuestion {i}: {question_text}")
        for idx, option in enumerate(options, start=1):
            print(f"  {idx}. {option}")

        # Get validated answer
        while True:
            try:
                choice = int(input("Your answer (1–4): "))
                if 1 <= choice <= 4:
                    break
                else:
                    print("Please enter a number between 1 and 4.")
            except ValueError:
                print("Invalid input! Enter a number between 1 and 4.")

        # Check answer
        if options[choice - 1] == correct_answer:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was: {correct_answer}\n")

    # Final Score
    print("====================================")
    print(f"Final Score: {score} out of {len(questions)}")
    percentage = (score / len(questions)) * 100
    print(f"Percentage: {percentage:.1f}%")
    print("====================================")


if __name__ == "__main__":
    run_quiz()
