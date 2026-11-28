import streamlit as st

st.set_page_config(
    page_title="Customer Service Chatbot",
    page_icon="🤖"
)

st.title("🤖 Customer Service Chatbot")
st.caption("Your Virtual Customer Support Assistant")

def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hello! How can I help you?"

    elif "working hours" in message:
        return "Our working hours are 9 AM to 6 PM, Monday to Saturday."

    elif "return" in message:
        return "You can return eligible products within 7 days of delivery."

    elif "payment" in message:
        return "We accept credit cards, debit cards, UPI and cash on delivery."

    elif "delivery" in message:
        return "Orders are usually delivered within 3-5 business days."

    elif "order" in message:
        return "Please contact customer support to check your order status."

    elif "contact" in message or "support" in message:
        return "Demo support email: support@example.com"

    elif message in ["bye", "exit"]:
        return "Thank you for contacting us. Have a great day!"

    else:
        return "Sorry, I didn't understand your question. Please try again."

with st.sidebar:
    st.header("Customer Support")
    st.write("You can ask me about:")
    st.write("📦 Order status")
    st.write("🚚 Delivery")
    st.write("💳 Payment methods")
    st.write("🔄 Return policy")
    st.write("🕒 Working hours")
    st.write("📞 Customer support")

    if st.button("Clear Chat"):
        st.session_state.messages = []

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.chat_message("assistant"):
    st.write("Welcome! How can I help you today?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Type your question here..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    response = chatbot_response(prompt)

    with st.chat_message("assistant"):
        st.write(response)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )
