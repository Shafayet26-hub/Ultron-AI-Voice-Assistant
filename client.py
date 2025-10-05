from openai import OpenAI
client = OpenAI(

    api_key = "your_api_key_here"
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo", 
    messages=[
        {"role": "system", "content": "You are a AI ,skilled in general tasks Also fetch latest news headlines."},
        {"role": "user", "content": "What is coding?"}
    ]
)
print(completion.choices[0].message.content)