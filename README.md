# ✈️ Travel Itinerary Planner

A smart travel itinerary planner built with Streamlit, LangChain, and LangGraph that generates personalized 5-day travel plans based on your preferences.

## 🌟 Features

- **Personalized Recommendations**: Select from multiple travel preferences (adventure, culture, relaxation, food, outdoor activities, shopping)
- **AI-Powered Suggestions**: Get curated recommendations for:
  - Tourist attractions
  - Restaurants
  - Activities
- **5-Day Itinerary**: Receive a complete day-by-day travel plan
- **LangGraph Workflow**: Intelligent workflow management that processes recommendations and creates cohesive itineraries

## 🛠️ Tech Stack

- **Streamlit**: Interactive web interface
- **LangChain**: AI prompt management and LLM integration
- **LangGraph**: Workflow orchestration
- **OpenAI GPT**: Natural language generation

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key

## 🚀 Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd <repo-name>
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:
```bash
cp .env.example .env
```

4. Add your OpenAI API key to the `.env` file:
```
OPENAI_API_KEY=your_openai_api_key_here
```

## 💻 Usage

1. Run the Streamlit app:
```bash
streamlit run app.py
```

2. Open your browser and navigate to `http://localhost:8501`

3. Enter your destination and select your travel preferences

4. Click "Generate Itinerary" to get your personalized 5-day travel plan

## 📁 Project Structure

```
.
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variable template
├── .env                  # Your API keys (not tracked in git)
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

## 🔧 How It Works

1. **User Input**: Select destination and travel preferences
2. **LangGraph Workflow**:
   - Node 1: Generate attraction recommendations
   - Node 2: Generate restaurant recommendations
   - Node 3: Generate activity recommendations
   - Node 4: Combine all recommendations into a cohesive 5-day itinerary
3. **Output**: Display recommendations and complete itinerary

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📝 License

This project is open source and available under the MIT License.

## ⚠️ Note

Make sure to keep your `.env` file secure and never commit it to version control. Your OpenAI API key should remain private.
