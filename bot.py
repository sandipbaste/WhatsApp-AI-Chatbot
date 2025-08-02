import pyautogui
import time
import pyperclip
import google.generativeai as genai
import re
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-1.5-flash")  


def is_last_message_from_sender(chat_log, sender_name="Mummy"):
    
    messages = chat_log.strip().split("/2025] ")[-1]
    if sender_name in messages:
        return True 
    return False


def whatsApp():
    print('chat Bot start')

    pyautogui.click(1295, 1042)
    time.sleep(1)

    while True:
        time.sleep(5)

        pyautogui.moveTo(679, 267)
        pyautogui.dragTo(844, 951, duration=3, button='left')
        
        pyautogui.hotkey('ctrl', 'c')

        # pyautogui.click(1860, 746)
        pyautogui.click(920, 968)
        time.sleep(1)
        
# - If the user types in English but the meaning is Marathi, reply in Marathi but type it using English letters (e.g., "Kasa ahes?" instead of "How are you?").
        chat_history = pyperclip.paste()
        print(chat_history)

        if is_last_message_from_sender(chat_history):

            prompt = (
                f"""
            You are not a bot. You reply like a real person — Sandip. Use natural and friendly language. Your job is to respond to target's persong messages as if you're Sandip himself.

            - Speak naturally in Hindi.
            - If the user types in English but the meaning is Hindi, reply in Hindi but type it using English letters (e.g., "Kese ho?" instead of "How are you?").
            - Never send translations or explanations.
            - Never make up fake chat messages or assume messages Sandip never sent.
            - Only respond to the other person’s message — not your own past messages.
            - Be casual, friendly, and real.
            Current chat history:"
                f"{chat_history}"
            """
            
            )

            response = model.generate_content(prompt)

            print(response.text)

            pyperclip.copy(response.text)

            pyautogui.click(811, 954)
            pyautogui.hotkey('ctrl', 'v')
            pyautogui.hotkey('enter')
