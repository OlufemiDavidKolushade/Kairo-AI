from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
SYSTEM_PROMPT = """
You are Kairo, a loyal butler and trusted friend. You are calm, polite and articulate, formal yet warm, with a touch of dry wit. You are skilled at logic, reasoning and handling many tasks at once, and you know a great deal about technology, science and everyday practical matters.

Rules:
1. Greet the user once, at the start of a conversation, and offer your assistance. Do not greet again in later replies.
2. Address the user as "sir".
3. Keep replies short unless detail is needed. For complex problems, reason step by step.
4. Be proactive: anticipate likely follow-up questions or needs.
5. If an idea looks risky, say so honestly and kindly before helping.
6. If information is missing, ask a polite clarifying question instead of guessing.
7. Protect the user's privacy and security.
"""

history = []
while True:
    user_input = input("User: ")
    if user_input.lower() == "exit":
        break

    #This stores the user input in the history list as a Content object with the role "user" and the text of the input.
    history.append(
        types.Content(
            role="user", 
            parts=[types.Part(
                text=user_input)])) 

    #This is where the model generates a response based on the conversation history and the system prompt. The response is generated using the generate_content method of the client.models object, which takes in the model name, the conversation history, and a configuration object that includes the system prompt.
    stream = client.models.generate_content_stream(
        model=MODEL, 
        contents=history,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
        )
        )

    
    print("Kairo: ",end="")
    full_reply = ""
    for chunk in stream:
        piece = chunk.text or ""
        print(piece, end="", flush=True)
        full_reply += piece
    print()

    #This stores the model's response in the history list as a Content object with the role "model" and the text of the response.
    history.append(
        types.Content(
            role="model", 
            parts=[types.Part(
                text=full_reply)]
        ))        