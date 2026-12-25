
import streamlit as st
import json

from dotenv import load_dotenv
from agent import build_agent
from tools.weather import get_weather

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Agno Weather AI",
    page_icon="🌦️",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "agent" not in st.session_state:
    st.session_state.agent = build_agent()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("🌦️ Agno Weather AI")

    st.write("Your AI-powered weather and search assistant.")

    st.divider()

    st.subheader("Features")

    st.write("🌤️ Current Weather")
    st.write("📅 Weather Forecast")
    st.write("🔎 Web Search")
    st.write("🤖 AI Chat Assistant")

    st.divider()

    st.subheader("Weather Quick Search")

    city = st.text_input(
        "Enter city name",
        placeholder="e.g. Hyderabad"
    )

    days = st.slider(
        "Forecast days",
        min_value=1,
        max_value=7,
        value=3
    )

    if st.button("Get Weather", use_container_width=True):

        if city.strip():

            with st.spinner("Fetching weather..."):

                weather_data = get_weather(city, days)

                st.session_state.weather_result = json.loads(
                    weather_data
                )

        else:
            st.warning("Please enter a city name.")

    if "weather_result" in st.session_state:

        result = st.session_state.weather_result

        if "error" in result:
            st.error(result["error"])

        else:
            st.success(
                f"Weather for {result['location']['name']}"
            )

            current = result["current"]
            units = result["current_units"]

            st.metric(
                "Temperature",
                f"{current['temperature_2m']} "
                f"{units['temperature_2m']}"
            )

            st.metric(
                "Feels Like",
                f"{current['apparent_temperature']} "
                f"{units['apparent_temperature']}"
            )

            st.metric(
                "Humidity",
                f"{current['relative_humidity_2m']}%"
            )

            st.metric(
                "Wind Speed",
                f"{current['wind_speed_10m']} "
                f"{units['wind_speed_10m']}"
            )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []
        st.session_state.agent = build_agent()

        st.rerun()


# ---------------- MAIN UI ----------------

st.title("🌦️ Agno Weather & Search Assistant")

st.caption(
    "Ask questions about weather, news, events and more."
)

st.divider()

# Welcome message
if not st.session_state.messages:

    st.info(
        "Hello! I'm your AI assistant. "
        "Ask me anything or try one of the examples below."
    )

    st.write("### Try these questions")

    col1, col2 = st.columns(2)

    with col1:
        st.write("🌤️ What's the weather in Hyderabad?")
        st.write("🌧️ Give me a 5-day forecast for Pune.")

    with col2:
        st.write("📰 What are today's AI news stories?")
        st.write("✈️ Plan a trip to Goa this weekend.")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# Chat input
prompt = st.chat_input(
    "Ask about weather, news, events..."
)

if prompt:

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:

                response = st.session_state.agent.run(
                    prompt
                )

                answer = response.content

                if not answer:
                    answer = "I couldn't generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
