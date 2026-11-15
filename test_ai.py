
import os
from anthropic import Anthropic
from openai import OpenAI

claude = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
openai = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

response = claude.messages.create(
    model="claude-sonnet-4-5",
    max_tokens=500,
    messages=[{
        "role": "user",
        "content": "Türkçe 100 kelimelik gizemli bir hikaye yaz. Sonunda A veya B seçeneği sun."
    }]
)

story = response.content[0].text
print("CLAUDE HIKAYESI:", story)

result = openai.responses.create(
    model="gpt-4.1-mini",
    instructions="Bu hikayeyi etkileyici bir YouTube Shorts seslendirme metnine donustur.",
    input=story
)

print("OPENAI DUZENLEMESI:", result.output_text)
