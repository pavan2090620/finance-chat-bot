import streamlit as st
import matplotlib.pyplot as plt
import openai

# -------------------------------
# Setup OpenAI API key
openai.api_key = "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"  # Replace with your OpenAI API key

# -------------------------------
# Setup Streamlit page
st.set_page_config(page_title="Finance Chatbot 3D", layout="wide")

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = True
if 'user' not in st.session_state:
    st.session_state.user = {"username": "DemoUser", "email": "demo@example.com"}
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'users_db' not in st.session_state:
    st.session_state.users_db = {}
if 'savings' not in st.session_state:
    st.session_state.savings = 12500
if 'investments' not in st.session_state:
    st.session_state.investments = 8000
if 'expenses' not in st.session_state:
    st.session_state.expenses = 3200

# -------------------------------
# OpenAI Chatbot function
def get_bot_response(messages):
    response = openai.ChatCompletion.create(
         model="gpt-3.5-turbo",
        messages=messages,
        max_tokens=150, 
        temperature=0.7
    )
    return response.choices[0].message['content']

# -------------------------------
# Logout function
def logout():
    st.session_state.logged_in = False
    st.session_state.user = {}
    st.session_state.messages = []
    st.session_state.savings = 12500
    st.session_state.investments = 8000
    st.session_state.expenses = 3200

# -------------------------------
# Sidebar content
def sidebar():
    with st.sidebar:
        st.image("https://i.ibb.co/4f1r8Kr/avatar.png", width=100)
        st.subheader(f"👤 {st.session_state.user['username']}")
        st.caption(f"📧 {st.session_state.user['email']}")

        st.markdown("### 📊 Update Finance Stats")
        st.session_state.savings = st.number_input("💰 Savings", min_value=0, value=st.session_state.savings, step=100)
        st.session_state.investments = st.number_input("📈 Investments", min_value=0, value=st.session_state.investments, step=100)
        st.session_state.expenses = st.number_input("💳 Expenses", min_value=0, value=st.session_state.expenses, step=100)

        st.markdown("### Current Overview")
        st.info(f"💰 Savings: **${st.session_state.savings}**")
        st.success(f"📈 Investments: **${st.session_state.investments}**")
        st.error(f"💳 Expenses: **${st.session_state.expenses}**")

        if st.button("🚪 Logout"):
            logout()

# -------------------------------
# Dashboard content
def dashboard():
    st.title("💰 Personal Finance Dashboard")

    st.subheader("Services")
    cols = st.columns(4)
    services = ["📊 Budgeting", "💵 Savings", "📈 Investments", "🧾 Taxes",
                "🏦 Loans", "🛡 Insurance", "💹 Crypto", "🎯 Goals"]
    for i, service in enumerate(services):
        with cols[i % 4]:
            st.button(service)

    st.subheader("Charts")
    fig, ax = plt.subplots()
    categories = ['Savings 💰', 'Investments 📈', 'Expenses 💳']
    values = [st.session_state.savings, st.session_state.investments, st.session_state.expenses]
    bars = ax.bar(categories, values, color=['#6a11cb','#43cea2','#ff5e62'])
    ax.set_title("Financial Overview")
    ax.set_ylabel("Amount ($)")
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height}',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0,3),
                    textcoords="offset points",
                    ha='center', va='bottom')
    st.pyplot(fig)

    fig2, ax2 = plt.subplots()
    ax2.pie(values, labels=categories, autopct='%1.1f%%', startangle=90)
    ax2.set_title("Finance Distribution")
    ax2.axis('equal')
    st.pyplot(fig2)

    st.subheader("💬 Chat with Finance Bot")

    # Display existing messages
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    # New message input
    if prompt := st.chat_input("Ask me about your finances..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        # Get bot response
        messages = [{"role": "system", "content": "You are a helpful personal finance advisor."}]
        messages.extend(st.session_state.messages)
        response = get_bot_response(messages)

        # Add bot message
        st.session_state.messages.append({"role": "assistant", "content": response})
        with st.chat_message("assistant"):
            st.write(response)

# -------------------------------
# Main function
def main():
    sidebar()
    dashboard()

if __name__ == "__main__":
    main()
