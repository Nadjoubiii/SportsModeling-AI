import streamlit as st
import os
import requests
from dotenv import load_dotenv

load_dotenv()

def render(sport):
    """AI Assistant Tab - Chat interface for sports analysis"""
    
    st.markdown("## 🤖 AI Sports Analysis Assistant")
    st.markdown(f"*Specialized in {sport} analysis, player evaluation, and team insights*")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.info(
            "💡 **Ask questions like:**\n"
            "- Who are the top 5 players in the league by WAR?\n"
            "- How does player X compare to their peers?\n"
            "- What's the historical performance trend for team Y?\n"
            "- Generate a predictive model for [sport] outcomes\n"
            "- Analyze recent trades and their impact"
        )
    
    with col2:
        api_key_input = st.text_input(
            "DeepSeek API Key (Optional)",
            type="password",
            help="Leave blank to use demo mode. You can also set DEEPSEEK_API_KEY in .env"
        )
    
    # Chat interface
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat history
    st.markdown("### Conversation")
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # st.chat_input is not supported inside tabs, so use a form-based input.
    with st.form(key=f"chat_form_{sport}", clear_on_submit=True):
        input_col, button_col = st.columns([5, 1])
        with input_col:
            user_input = st.text_input(
                "Ask a question",
                placeholder=f"Ask me anything about {sport}...",
                label_visibility="collapsed",
                key=f"chat_input_{sport}"
            )
        with button_col:
            send_clicked = st.form_submit_button("Send", use_container_width=True)
    
    if send_clicked and user_input.strip():
        # Add user message to chat history
        st.session_state.messages.append({
            "role": "user",
            "content": user_input.strip()
        })
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input.strip())
        
        # Demo response (replace with OpenAI API call if key provided)
        with st.chat_message("assistant"):
            response_text = generate_sports_response(user_input.strip(), sport, api_key_input)
            st.markdown(response_text)
        
        # Add assistant response to history
        st.session_state.messages.append({
            "role": "assistant",
            "content": response_text
        })



def generate_sports_response(query, sport, api_key=None):
    """Generate sports analysis response"""

    deepseek_key = (api_key or os.getenv("DEEPSEEK_API_KEY", "")).strip()

    if deepseek_key:
        try:
            response = requests.post(
                "https://api.deepseek.com/chat/completions",
                headers={
                    "Authorization": f"Bearer {deepseek_key}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "deepseek-chat",
                    "messages": [
                        {
                            "role": "system",
                            "content": f"You are an expert {sport} analyst with deep knowledge of player statistics, team dynamics, historical trends, and predictive modeling. Provide detailed, data-driven insights.",
                        },
                        {"role": "user", "content": query},
                    ],
                    "temperature": 0.7,
                    "max_tokens": 500,
                },
                timeout=30,
            )
            response.raise_for_status()

            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            return f"Error: {str(e)}\n\nNote: Standard demo response available below.\n\n---\n\n{get_demo_response(query, sport)}"
    else:
        return get_demo_response(query, sport)


def get_demo_response(query, sport):
    """Generate demo response for testing"""
    
    demo_responses = {
        "top_players": f"The top players in {sport} by recent performance metrics are...",
        "compare": f"Here's a comparative analysis of the players/teams you asked about including advanced statistics...",
        "trend": f"Historical trend analysis shows significant changes in {sport} over the past 5 years...",
        "model": f"I can help you build a predictive model for {sport} outcomes using multiple features...",
        "trade": f"Recent trades have significantly impacted team compositions and championship odds..."
    }
    
    # Simple keyword matching for demo
    query_lower = query.lower()
    
    for key, response in demo_responses.items():
        if any(word in query_lower for word in key.split("_")):
            return response
    
    return (
        f"I'm analyzing your question about {sport}. Here's what I found:\n\n"
        f"**Query Analysis:** Your question appears to be asking about {query[:50]}...\n\n"
        f"**Recommendation:** To get detailed AI analysis, please provide your DeepSeek API key in the settings panel "
        f"or set DEEPSEEK_API_KEY in your environment. SportsAI Pro integrates with advanced language models for comprehensive sports insights.\n\n"
        f"**Demo Features Available:**\n"
        f"- View historical statistics\n"
        f"- Build custom models\n"
        f"- Compare players and teams\n"
        f"- Generate predictions"
    )
