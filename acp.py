# Change provider here
# from hf import generate_response
from groq import generate_response


def run_project():
    print("\n📊 TEXT CLASSIFICATION ACTIVITY (ZERO / ONE / FEW SHOT)\n")

    text = input("Enter a sentence: ").strip()

    if not text:
        print("Please enter a valid sentence.")
        return

    # Categories fixed for clarity
    categories = "Positive, Negative, Neutral"

    # 🔹 ZERO-SHOT
    zero_prompt = f"""
Classify the sentiment of the following text into {categories}.

Text: {text}
Answer:
"""

    print("\n--- ZERO-SHOT ---")
    print(generate_response(zero_prompt, temperature=0.3, max_tokens=200))


    # 🔹 ONE-SHOT
    one_prompt = f"""
Example:
Text: I hate this product.
Sentiment: Negative

Now classify:
Text: {text}
Sentiment:
"""

    print("\n--- ONE-SHOT ---")
    print(generate_response(one_prompt, temperature=0.3, max_tokens=200))


    # 🔹 FEW-SHOT
    few_prompt = f"""
Example 1:
Text: I love this phone.
Sentiment: Positive

Example 2:
Text: This is terrible.
Sentiment: Negative

Example 3:
Text: It is okay, nothing special.
Sentiment: Neutral

Now classify:
Text: {text}
Sentiment:
"""

    print("\n--- FEW-SHOT ---")
    print(generate_response(few_prompt, temperature=0.3, max_tokens=200))


    # 🔹 FEW-SHOT WITH EXPLANATION (Advanced)
    explain_prompt = f"""
Example 1:
Text: I love this phone.
Sentiment: Positive
Reason: The word 'love' shows strong positive emotion.

Example 2:
Text: This is terrible.
Sentiment: Negative
Reason: The word 'terrible' indicates dissatisfaction.

Now classify:
Text: {text}
Sentiment:
Reason:
"""

    print("\n--- FEW-SHOT WITH EXPLANATION ---")
    print(generate_response(explain_prompt, temperature=0.4, max_tokens=300))


    # 🔹 CREATIVE TASK
    creative_prompt = f"""
Write a short motivational line based on the sentiment of the text.

Text: {text}
Motivation:
"""

    print("\n--- CREATIVE TASK ---")
    print(generate_response(creative_prompt, temperature=0.7, max_tokens=100))


    # 🔹 REFLECTION
    print("\n--- REFLECTION QUESTIONS ---")
    print("1. Which method gave the most accurate result?")
    print("2. Did adding examples improve performance?")
    print("3. Why is few-shot better than zero-shot?")


if __name__ == "__main__":
    run_project()