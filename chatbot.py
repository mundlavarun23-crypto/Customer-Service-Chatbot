print("🤖 Welcome to Customer Service Chatbot!")
print("Type 'bye' to exit the chatbot.")

while True:
    user_input = input("\nYou: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hello! How can I help you?")

    elif "working hours" in user_input:
        print("Bot: Our working hours are 9 AM to 6 PM, Monday to Saturday.")

    elif "order" in user_input:
        print("Bot: Please provide your order ID to check your order status.")

    elif "delivery" in user_input:
        print("Bot: Orders are usually delivered within 3-5 business days.")

    elif "payment" in user_input:
        print("Bot: We accept credit cards, debit cards, UPI and cash on delivery.")

    elif "return" in user_input:
        print("Bot: You can return eligible products within 7 days of delivery.")

    elif "contact" in user_input or "support" in user_input:
        print("Bot: You can contact our support team at support@example.com.")

    elif user_input == "bye" or user_input == "exit":
        print("Bot: Thank you for contacting us. Have a great day! 😊")
        break

    else:
        print("Bot: Sorry, I didn't understand your question.")