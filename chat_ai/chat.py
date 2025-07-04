import openai

openai.api_key = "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"

response = openai.ChatCompletion.create(
  model="gpt-4",
  messages=[{"role": "user", "content": "1 + 1 是多少？"}]
)

print(response['choices'][0]['message']['content'])
