from groq import Groq
from prompts import SYSTEM_PROMPT

conversations = {}

def ask_ai(client, user_id, message):

    if user_id not in conversations:
        conversations[user_id] = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            }
        ]

    conversations[user_id].append(
        {
            "role": "user",
            "content": message
        }
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversations[user_id]
    )

    answer = response.choices[0].message.content

    conversations[user_id].append(
        {
            "role": "assistant",
            "content": answer
        }
    )

    return answer