from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

prompt = input("Input something: ")

try:
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": "Write me 5 blog posts related with" + prompt}],
    )

    result = resp.choices[0].message.content

    with open("blog_post_ideas.txt", "w") as file:
        file.write(result)

    print("DONE")

except Exception as e:
    print(f"An error occurred: {e}")
