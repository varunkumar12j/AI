from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
  base_url = "https://integrate.api.nvidia.com/v1",
  api_key = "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"
)

request = input("Enter you scenerio : ")

completion = client.chat.completions.create(
  model="z-ai/glm-5.1",
  messages=[
        {
            "role": "user",
            "content": request
        }
    ],
  temperature=1,
  top_p=1,
  max_tokens=16384,
  
  stream=True
)

for chunk in completion:
  if not getattr(chunk, "choices", None):
    continue
  if len(chunk.choices) == 0 or getattr(chunk.choices[0], "delta", None) is None:
    continue
  delta = chunk.choices[0].delta
  if getattr(delta, "content", None) is not None:
    print(delta.content, end="")