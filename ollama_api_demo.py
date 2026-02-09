from dotenv import load_dotenv
load_dotenv()

import ollama


response = ollama.chat(
    model='llama3.2:1b',   # ← USE THIS
    messages=[
        {'role': 'user', 'content': 'Tell me the sentiment of: I love this phone'}
    ]
)

print(response['message']['content'])