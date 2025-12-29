import openai

import os
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


response = openai.ChatCompletion.create(
  model="gpt-4",
  messages=[{"role": "user", "content": "1 + 1 是多少？"}]
)

print(response['choices'][0]['message']['content'])
