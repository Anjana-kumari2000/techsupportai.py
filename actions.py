from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionAiResponse(Action):

    def name(self) -> Text:
        return "action_ai_response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        intent = tracker.get_intent_of_latest_message()
        user_message = tracker.latest_message.get("text", "").lower().strip()

        if "python" in user_message:
            response = "Python ek popular programming language hai jo easy aur powerful hai! Ye data science, web development, aur AI mein use hoti hai."

        elif "ai" in user_message or "artificial intelligence" in user_message:
            response = "AI matlab Artificial Intelligence - machines ko smart banana ka science! Jaise chatbots, image recognition, self-driving cars."

        elif "laptop" in user_message or "fix" in user_message:
            response = "Laptop fix karne ke liye: 1) Restart karo 2) Updates check karo 3) Antivirus chalao 4) Disk cleanup karo"

        elif "computer" in user_message:
            response = "Computer ek electronic device hai jo data process karta hai! CPU, RAM, Storage iske main parts hain."

        elif "wifi" in user_message or "internet" in user_message or "network" in user_message:
            response = "WiFi fix karne ke liye: 1) Router restart karo 2) Airplane mode on/off karo 3) Network settings reset karo"

        elif "slow" in user_message or "hang" in user_message or "lag" in user_message:
            response = "Computer fast karne ke liye: 1) Restart karo 2) Unnecessary apps band karo 3) Disk cleanup chalao"

        elif "virus" in user_message or "malware" in user_message:
            response = "Virus remove karne ke liye: 1) Windows Defender scan chalao 2) Malwarebytes install karo 3) Suspicious apps delete karo"

        elif "windows" in user_message:
            response = "Windows Microsoft ka operating system hai. Windows 10 aur 11 abhi popular hain."

        elif "password" in user_message:
            response = "Password bhool gaye? 1) Forgot password option use karo 2) Email se reset karo 3) Security questions answer karo"

        elif "printer" in user_message:
            response = "Printer problem? 1) Cable check karo 2) Driver reinstall karo 3) Printer restart karo"

        elif "blue screen" in user_message or "bsod" in user_message:
            response = "Blue Screen of Death? 1) Computer restart karo 2) Recent updates uninstall karo 3) RAM check karo"

        elif "battery" in user_message:
            response = "Battery problem? 1) Power settings check karo 2) Battery calibrate karo 3) Background apps band karo"

        else:
            response = f"Aapne pucha: '{user_message}'. Kya aap thoda aur detail mein bata sakte hain? Main help karne ki koshish karunga!"

        dispatcher.utter_message(text=response)
        return []