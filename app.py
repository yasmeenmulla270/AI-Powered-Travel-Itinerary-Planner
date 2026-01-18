import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize LLM
llm = ChatOpenAI(temperature=0.7, model="gpt-3.5-turbo")

# Define state for LangGraph
class ItineraryState(TypedDict):
    preferences: List[str]
    destination: str
    attractions: str
    restaurants: str
    activities: str
    itinerary: str

# LangChain prompts
attraction_prompt = ChatPromptTemplate.from_template(
    "Based on these preferences: {preferences} in {destination}, suggest 5 tourist attractions. Be concise."
)

restaurant_prompt = ChatPromptTemplate.from_template(
    "Based on these preferences: {preferences} in {destination}, suggest 5 restaurants. Be concise."
)

activity_prompt = ChatPromptTemplate.from_template(
    "Based on these preferences: {preferences} in {destination}, suggest 5 activities. Be concise."
)

itinerary_prompt = ChatPromptTemplate.from_template(
    """Create a 5-day travel itinerary for {destination} based on:
    Preferences: {preferences}
    Attractions: {attractions}
    Restaurants: {restaurants}
    Activities: {activities}
    
    Format as Day 1, Day 2, Day 3, Day 4, Day 5 with activities for each day."""
)

# LangGraph nodes
def get_attractions(state: ItineraryState) -> ItineraryState:
    chain = attraction_prompt | llm
    result = chain.invoke({
        "preferences": ", ".join(state["preferences"]),
        "destination": state["destination"]
    })
    state["attractions"] = result.content
    return state

def get_restaurants(state: ItineraryState) -> ItineraryState:
    chain = restaurant_prompt | llm
    result = chain.invoke({
        "preferences": ", ".join(state["preferences"]),
        "destination": state["destination"]
    })
    state["restaurants"] = result.content
    return state

def get_activities(state: ItineraryState) -> ItineraryState:
    chain = activity_prompt | llm
    result = chain.invoke({
        "preferences": ", ".join(state["preferences"]),
        "destination": state["destination"]
    })
    state["activities"] = result.content
    return state

def create_itinerary(state: ItineraryState) -> ItineraryState:
    chain = itinerary_prompt | llm
    result = chain.invoke({
        "destination": state["destination"],
        "preferences": ", ".join(state["preferences"]),
        "attractions": state["attractions"],
        "restaurants": state["restaurants"],
        "activities": state["activities"]
    })
    state["itinerary"] = result.content
    return state

# Build LangGraph
def build_graph():
    workflow = StateGraph(ItineraryState)
    
    workflow.add_node("attractions", get_attractions)
    workflow.add_node("restaurants", get_restaurants)
    workflow.add_node("activities", get_activities)
    workflow.add_node("itinerary", create_itinerary)
    
    workflow.set_entry_point("attractions")
    workflow.add_edge("attractions", "restaurants")
    workflow.add_edge("restaurants", "activities")
    workflow.add_edge("activities", "itinerary")
    workflow.set_finish_point("itinerary")
    
    return workflow.compile()

# Streamlit UI
st.set_page_config(page_title="Travel Itinerary Planner", page_icon="✈️")

st.title("✈️ Travel Itinerary Planner")
st.write("Get personalized travel recommendations based on your preferences!")

# User inputs
destination = st.text_input("Destination", placeholder="e.g., Paris, Tokyo, New York")

st.subheader("Select Your Preferences")
col1, col2, col3 = st.columns(3)

with col1:
    adventure = st.checkbox("Adventure")
    culture = st.checkbox("Culture")
    
with col2:
    relaxation = st.checkbox("Relaxation")
    food = st.checkbox("Food")
    
with col3:
    outdoor = st.checkbox("Outdoor Activities")
    shopping = st.checkbox("Shopping")

if st.button("Generate Itinerary", type="primary"):
    if not destination:
        st.error("Please enter a destination!")
    else:
        # Collect selected preferences
        preferences = []
        if adventure: preferences.append("adventure")
        if culture: preferences.append("culture")
        if relaxation: preferences.append("relaxation")
        if food: preferences.append("food")
        if outdoor: preferences.append("outdoor activities")
        if shopping: preferences.append("shopping")
        
        if not preferences:
            st.error("Please select at least one preference!")
        else:
            with st.spinner("Creating your personalized itinerary..."):
                try:
                    # Initialize state
                    initial_state = {
                        "preferences": preferences,
                        "destination": destination,
                        "attractions": "",
                        "restaurants": "",
                        "activities": "",
                        "itinerary": ""
                    }
                    
                    # Run graph
                    graph = build_graph()
                    result = graph.invoke(initial_state)
                    
                    # Display results
                    st.success("Itinerary generated successfully!")
                    
                    with st.expander("🏛️ Recommended Attractions", expanded=True):
                        st.write(result["attractions"])
                    
                    with st.expander("🍽️ Recommended Restaurants", expanded=True):
                        st.write(result["restaurants"])
                    
                    with st.expander("🎯 Recommended Activities", expanded=True):
                        st.write(result["activities"])
                    
                    st.subheader("📅 Your 5-Day Itinerary")
                    st.write(result["itinerary"])
                    
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    st.info("Make sure you have set your OPENAI_API_KEY in the .env file")

