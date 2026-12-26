# AI Learning Path Generator

**Task ID:** AI-SS-013  
**Organization:** Data Alcott Systems

## Project Overview
The AI Learning Path Generator is a personalized learning platform that recommends learning modules based on a student's existing skills, current learning level, and career goals.

## Features
- Student profile management
- Personalized learning path generation
- 15+ learning modules
- Prerequisite checking
- Q-Learning algorithm integration
- Adaptive difficulty adjustment
- Learning progress tracking
- Learning module details and summary

## Technologies Used
- Python
- Streamlit
- NumPy
- Pandas
- Reinforcement Learning (Q-Learning)

## Project Files
- `app.py` – Main Streamlit application
- `learning_content.py` – Learning module dataset
- `path_generator.py` – Personalized path generation
- `q_learning.py` – Q-Learning implementation
- `requirements.txt` – Required Python libraries

## How to Run

1. Install dependencies:

   `py -m pip install -r requirements.txt`

2. Run the application:

   `py -m streamlit run app.py`

## How It Works
Students enter their profile, existing skills, and learning goals. The application generates a learning path while considering module prerequisites. Students track completed modules, and the system adjusts its difficulty recommendation based on progress using a basic Q-Learning implementation.

## Organization
Data Alcott Systems