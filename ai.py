from prompts import SYSTEM_PROMPT

conversations = {}

MAX_MESSAGES = 20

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

    if len(conversations[user_id]) > MAX_MESSAGES:
        conversations[user_id] = (
            conversations[user_id][:1]
            + conversations[user_id][-(MAX_MESSAGES - 1):]
        )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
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