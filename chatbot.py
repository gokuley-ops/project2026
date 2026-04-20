import time
import sys

# Define pre-defined responses for the EdTech Chatbot
# Enhanced with emojis, UI improvements, and new menu options
responses = {
    "courses": "Bot: 📘 Available Courses:\n  - Full Stack Web Development\n  - Data Science & AI\n  - Cloud Computing & DevOps\n  - UI/UX Design",
    "fees": "Bot: 💰 Fee Details:\n  - Web Development: $500\n  - Data Science: $600\n  - Cloud Computing: $550\n  - Scholarships available for eligible students.",
    "contact": "Bot: 📞 Contact Info:\n  - Email: support@edtech.edu\n  - Phone: 1-800-EDTECH-99\n  - Working Hours: 9 AM - 5 PM EST",
    "help": "Bot: ❓ Help: \n  You can enter a number (1-6) from the menu,\n  or type natural commands like 'show courses', 'fees', or 'contact'.\n  Other Intents kept: Status, Deployment, Metrics, Server Actions.",
    "status": "Bot: 📊 System Status:\n  [✓] All EdTech infrastructure systems are operational.\n  - Learning Management System (LMS): Online\n  - Video Streaming Server: Online\n  - Main Database: Online",
    "deploy": "Bot: 🚀 [⏳] Initiating deployment pipeline...\n  [✓] New course modules deployed successfully.",
    "metrics": "Bot: 📈 System Metrics:\n  - Active Students: 1,452\n  - CPU Usage: 45%\n  - Memory Usage: 62%\n  - Database Connections: 312",
    "server": "Bot: ⚙️ [!] Attempting server operation...\n  [✓] Operation successful. System state has been updated.",
    "unknown": "⚠️ Sorry, I didn't understand that. Please choose a valid option.",
    "greeting": "Bot: 👋 Hello! I am your EdTech Assistant. How can I assist you today?",
    "exit": "Bot: ❌ Shutting down the terminal interface. Goodbye!"
}

def parse_intent(user_input):
    """
    Uses simple keyword matching to determine the user's intent.
    This simulates a basic Natural Language Interface.
    Now supports both menu numbers and natural language keywords.
    """
    user_input = user_input.lower().strip()
    
    # Matching rules for dual input (numbers and text)
    if user_input == "1" or any(word in user_input for word in ["courses", "show courses", "course", "programs"]):
        return "courses"
    elif user_input == "2" or any(word in user_input for word in ["fee", "fees", "cost", "price"]):
        return "fees"
    elif user_input == "3" or any(word in user_input for word in ["status", "up", "down", "running"]):
        return "status"
    elif user_input == "4" or any(word in user_input for word in ["contact", "info", "reach", "email", "phone"]):
        return "contact"
    elif user_input == "5" or any(word in user_input for word in ["help", "what can you do", "commands"]):
        return "help"
    elif user_input == "6" or any(word in user_input for word in ["quit", "exit", "bye", "shutdown"]):
        return "exit"
    # Keep existing functions/intents
    elif any(word in user_input for word in ["hi", "hello", "hey"]):
        return "greeting"
    elif any(word in user_input for word in ["deploy", "update", "push", "release"]):
        return "deploy"
    elif any(word in user_input for word in ["metrics", "logs", "error", "usage", "students"]):
        return "metrics"
    elif any(word in user_input for word in ["restart", "stop", "start", "server", "database"]):
        return "server"
    else:
        return "unknown"

def simulate_typing(text):
    """Simulates realistic terminal output for a better UX."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()

def display_menu():
    """Displays the main menu with options."""
    print(" " + "-"*35)
    print(" Please choose an option:")
    print(" 📘 1. Show Courses")
    print(" 💰 2. Fee Details")
    print(" 📊 3. System Status")
    print(" 📞 4. Contact Info")
    print(" ❓ 5. Help")
    print(" ❌ 6. Exit")
    print(" " + "-"*35)

def main():
    # 1. Main Heading
    print("=====================================")
    print("    🎓 EDTECH CHATBOT SYSTEM")
    print("=====================================")
    
    # Welcome message below heading
    print("\nWelcome! How can I assist you with your education journey today?")
    
    # 4. Loop Behavior: Keep chatbot running continuously
    while True:
        try:
            # 2. Menu System: Display before every user input
            display_menu()
            
            # Get user input
            user_input = input("You> ")
            
            # Skip empty inputs
            if not user_input.strip():
                continue
                
            # Parse intent
            intent = parse_intent(user_input)
            
            # Improve spacing for readability
            print() 
            
            # Action logic based on Intent
            if intent == "exit":
                simulate_typing(responses["exit"])
                break
            else:
                simulate_typing(responses[intent])
                
        except KeyboardInterrupt:
            # Handle CTRL+C gracefully
            print("\n")
            simulate_typing(responses["exit"])
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
