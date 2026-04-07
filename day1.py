import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-opus-4-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "Explain what a transformer is in AI, as if I am a data analyst hearing it for the first time."}
    ]
)

print(message.content[0].text)