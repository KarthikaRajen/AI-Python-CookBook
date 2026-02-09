import json

import ollama

text_samples = [
    "I love this product! It works perfectly.",
    "This is the worst experience I have ever had.",
    "The service was okay, nothing special."
]

for sample in text_samples:
    # Call Ollama chat model
    response = ollama.chat(
        model='llama3.2:1b',
        messages=[
            {"role": "system", "content": (
                "You are going to rate the sentiment of a text sample on a scale of -1 to 1, "
                "where -1 is very negative, 1 is very positive, and 0 is neutral. "
                "Respond ONLY with a JSON object containing 'score' (float) and 'reason' (string)."
            )},
            {"role": "user", "content": sample}
        ]
    )

    # Use .text to get model output
    text_output = response.message.content


    try:
        # Parse JSON
        result = json.loads(text_output)
        score = result.get("score")
        reason = result.get("reason")
        print(f"Sample: {sample}")
        print(f"Score: {score}, Reason: {reason}")
        print("-" * 50)
    except json.JSONDecodeError:
        print(f"Could not parse JSON for sample: {sample}")
        print(f"Model output: {text_output}")
        print("-" * 50)