from openai import OpenAI
import os

client = OpenAI(
    base_url="https://rxxwmyrh6f6rntlrs6hqtsgpau0fzoim.lambda-url.us-east-1.on.aws/v1",
    api_key=os.environ["BLOCKCONVEY_API_KEY"],
    timeout=480,
)
r = client.chat.completions.create(
    model="blockconvey-research",
    messages=[{"role": "user", "content": "When does a financial institution have to file a CTR?"}],
    extra_body={"thinking": False},
)
print(r.choices[0].message.content)