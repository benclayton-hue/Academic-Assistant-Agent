import time
import requests
from dotenv import load_dotenv
from agent_hub import agent
from email_tracker import get_recent_emails
from syllabus_tracker import get_syllabus_details
# Loads the Gemini API key into the environment
load_dotenv()
# Gives the agent the email and syllabus functions to use
agent.tool_plain(get_recent_emails)
agent.tool_plain(get_syllabus_details)

def run_academic_assistant():
    print("Starting UWaterloo Academic Agent. Press Ctrl+C to stop.")
    
    while True:
        print("\nChecking for new updates...")
        
        # The recurring prompt that triggers the agent's workflow
        prompt = (
            "Check my unread emails, and send me a summary as a telegram message to my phone."
        )
        
        try:
            result = agent.run_sync(prompt)
            print("Agent Output:\n")
            print(result.output)

            # Send the output to phone if there's something new
            if "No new unread messages" not in result.output:
                send_to_phone(result.output)

        except Exception as e:
            print(f"An error occurred during execution: {e}")
            
        # Pause for 15 minutes (900 seconds) before checking again
        time.sleep(900)



def send_to_phone(message_text: str):
    """Push the agent's report to your phone via Telegram."""
    bot_token = "9217923280:AAH2waz7AdPieUOTRhWxFImr2uQANbejHbs"
    chat_id = "9260563871"
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message_text,
        "parse_mode": "Markdown" # Allows for bolding and structure
    }
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Failed to send notification: {e}")


if __name__ == '__main__':
    run_academic_assistant()