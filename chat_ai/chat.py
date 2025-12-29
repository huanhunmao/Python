import openai

# openai.api_key = "xxxx"

response = openai.ChatCompletion.create(
  model="gpt-4",
  messages=[{"role": "user", "content": "1 + 1 是多少？"}]
)

print(response['choices'][0]['message']['content'])
