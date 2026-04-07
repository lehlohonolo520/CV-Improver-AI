import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def improve_cv(text):
    prompt = f"""
    Improve the following CV content to sound professional:

    {text}
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']

user_input = input("Paste your CV:\n")
print(improve_cv(user_input))
