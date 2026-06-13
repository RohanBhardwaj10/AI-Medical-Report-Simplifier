🎯 Project Goal

Build an AI-powered application that can:

Accept any medical report (PDF/TXT)
Extract medical test values
Detect abnormal results
Explain results in simple language
Present everything through a Streamlit UI

🏗️ Project Architecture
User Uploads Report
          ↓
File Reader
          ↓
Raw Report Text
          ↓
Agent State
          ↓
Extraction Tool
          ↓
Analysis Tool
          ↓
LLM Explanation Tool
          ↓
Streamlit Dashboard

📂 Project Structure
medical_agent/
│
├── streamlit_app.py
├── core_engine.py
├── tools.py
├── llm.py
├── file_reader.py
├── state.py
│
├── reports/
│
└── .env


📄 File Responsibilities
1. state.py
Purpose

Defines the agent's memory structure.

Stores:

Raw report text
Extracted tests
Analyzed tests
Explanations
Current step
Completion status
Concept Learned

State-driven agents.

2. file_reader.py
Purpose

Handles report ingestion.

Supports:

PDF
TXT

Returns:

raw_text
Concept Learned

Document ingestion layer.

3. tools.py
Purpose

Contains deterministic tools.

Tool 1
extract_medical_tests()

Converts:

Hemoglobin 10.5 g/dL 13-17

Into:

{
    "test_name":"Hemoglobin",
    "value":10.5
}
Tool 2
analyze_tests()

Determines:

Low
Normal
High
Concept Learned

Business logic should not require an LLM.

4. core_engine.py
Purpose

Custom agent orchestrator.

Workflow:

Observe State
     ↓
Decide Action
     ↓
Run Tool
     ↓
Update State
     ↓
Repeat
Concept Learned

How agents work internally without CrewAI/LangGraph.

5. llm.py
Purpose

Handles all OpenAI/Groq interactions.

Used for:

Medical explanations
Simplification
Summaries
Concept Learned

Use LLMs for language tasks, not system control.

6. streamlit_app.py
Purpose

Frontend/UI layer.

Provides:

File upload
Analysis button
Results display
Explanation display
Concept Learned

Rapid AI app prototyping.

🤖 Agent Workflow

Current Agent Logic:

Start
  ↓
Extract Tests
  ↓
Analyze Tests
  ↓
Generate Explanations
  ↓
Finish
