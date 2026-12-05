from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import json
import os
import re

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY") or "ollama"
)


messages = [{
    "role": "system",
    "content": "Use earlier messages in this chat to answer. If the user has said their name, use it when asked."
}]
user_name = None

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the assistant.")
        break

    name_match = re.search(r"\bmy name is\s+([A-Za-z][A-Za-z'-]*)", user_input, re.IGNORECASE)
    if name_match:
        user_name = name_match.group(1)

    messages.append({"role": "user", "content": user_input})

    name_question = re.search(
        r"\bwhat(?:\s+is|['’]?s)\s+my\s+name\b",
        user_input,
        re.IGNORECASE
    )
    if name_question and user_name:
        assistant_message = f"Your name is {user_name}."
    else:
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS,
        )


        msg = response.choices[0].message
        if msg.tool_calls:
            messages.append(msg)


            for tool_call in msg.tool_calls:
                function_name = tool_call.function.name
                function_args = json.loads(tool_call.function.arguments or "{}")



                fn = FUNCTION_NAME_TO_FUNCTION_MAP[function_name]
                result = fn(**function_args)


                messages.append({
                    "role": "tool",
                    "tool_id": tool_call.id,        
                    "content": str(result)
                })


            #2nd call to llm

            response = client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=messages,
            )   



            msg = response.choices[0].message


        messages.append({
            "role": "assistant",
            "content": msg.content
        })    



        print("Assistant: " + msg.content)


    
       