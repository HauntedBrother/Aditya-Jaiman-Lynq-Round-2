# Aditya-Jaiman-Lynq-Round-2

This repository contains my submission for **Lynq Round 2 Tasks**.  
It covers:

- **Level 1: Exploration & Setup**  
- **Level 2: Building Agent Behaviors**  

---

## Setup Instructions

### 1. Clone the repo
git clone https://github.com/Aditya-Jaiman/Aditya-Jaiman-Lynq-Round-2.git
cd Aditya-Jaiman-Lynq-Round-2

### 2. Create and activate a new environment (Recommended)
conda create -n lvenv python=3.11 -y
conda activate lvenv

### 3. Install dependencies
pip install -r requirements.txt

---

## Level 1
## Part 1: LLM API Call

Implemented with Google Gemini API (google-generativeai).

Script makes a simple prompt call to test LLM setup.

Run : python level_1/llm_call.py
Sample Output : There are more trees on Earth than stars in the Milky Way galaxy.
<img width="1640" height="106" alt="sample_output_1" src="https://github.com/user-attachments/assets/e1ebed2c-907d-475f-b3a3-ed2cb5bd76f1" />

## Part 2: PDF Reader & Summarizer

Implemented with pypdf for text extraction.

Summarization + bullet points generated via Gemini API.

Run : python level_1/pdf_reader.py
Sample Output :
![sample_output_2 png](https://github.com/user-attachments/assets/8f176192-5d2a-432d-922a-00ba79b3e5b8)

## Part 3: Online dashboard for PDF summary

Used Streamlit to create a dashboard where users can upload their own PDFs and get the summary.

Run : streamlit run level_1/pdf_chat.py
Sample Output :
![1](https://github.com/user-attachments/assets/020dfc53-9e99-4c42-adb6-e15aca4177dd)
![2](https://github.com/user-attachments/assets/42f7ed8b-8bab-4bab-bce3-d61ae349a97e)
![3](https://github.com/user-attachments/assets/8034231a-1df0-4983-9cc8-94f56f278f81)

---

## Level 2
Weather MCP Tool (weather_mcp.py)
Built a mini MCP server using fastmcp.
get_weather(city) integrates with OpenWeather API (live weather).
Falls back to mock data if API key is missing or invalid.

Client Agent (client_agent.py)
Extracts the city name from natural language queries.
Calls the weather tool and responds in conversational style.

Run : python level_2/client_agent.py
Sample Interaction :
You: Is it raining in Jaipur today?
AI: According to the weather API, it's haze, 29°C in Jaipur.
<img width="1732" height="362" alt="11" src="https://github.com/user-attachments/assets/fa057af8-6b84-4962-906f-854f2ab89cbc" />

## Important Security Note
I have not committed my personal API key to this public repository because:
API keys are private credentials.
If exposed in a public repo, they can be misused by others, potentially leading to:

- Unauthorized usage of your account quota

- Service suspension or account ban

- Unexpected billing if using paid tiers

Please update the code from the your own GEMINI and OPENWEATHER API keys for the program to run.








