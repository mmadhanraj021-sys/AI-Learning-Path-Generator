
import streamlit as st
import pandas as pd

from learning_content import learning_modules
from path_generator import generate_learning_path
from q_learning import QLearning

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Learning Path Generator",
    page_icon="🎓",
    layout="wide"
)

# SESSION STATE INITIALIZATION
if "student" not in st.session_state:
    st.session_state.student = None

if "path" not in st.session_state:
    st.session_state.path = []

if "completed_modules" not in st.session_state:
    st.session_state.completed_modules = []

if "q_agent" not in st.session_state:
    st.session_state.q_agent = QLearning(
        ["Beginner", "Intermediate", "Advanced"],
        ["Beginner", "Intermediate", "Advanced"]
    )

if "last_progress" not in st.session_state:
    st.session_state.last_progress = None

# APPLICATION TITLE
st.title("🎓 AI Learning Path Generator")
st.subheader("Your Personalized AI-Powered Learning Assistant")

st.write(
    "Create a personalized learning journey "
    "based on your skills, goals and performance."
)

# SIDEBAR
st.sidebar.header("👨‍🎓 Student Profile")

name = st.sidebar.text_input("Enter your name")

level = st.sidebar.selectbox(
    "Current Learning Level",
    ["Beginner", "Intermediate", "Advanced"]
)

skills = st.sidebar.multiselect(
    "Existing Skills",
    [
        "Python Basics",
        "Python Functions",
        "NumPy",
        "Pandas",
        "Mathematics for AI",
        "Statistics"
    ]
)

goal = st.sidebar.selectbox(
    "Learning Goal",
    [
        "Artificial Intelligence",
        "Machine Learning",
        "Data Science",
        "Deep Learning",
        "Python Programming"
    ]
)

# GENERATE LEARNING PATH
if st.sidebar.button("Generate Learning Path"):

    if name.strip():

        st.session_state.student = {
            "name": name,
            "level": level,
            "skills": skills,
            "goal": goal
        }

        st.session_state.path = generate_learning_path(
            level, skills, goal
        )

        st.session_state.completed_modules = []
        st.session_state.last_progress = None

        st.rerun()

    else:
        st.sidebar.warning("Please enter your name.")

# DISPLAY STUDENT INFORMATION
if st.session_state.student:

    student = st.session_state.student
    path = st.session_state.path

    st.success(f"Welcome, {student['name']}!")

    st.header("👨‍🎓 Student Profile")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Name:**", student["name"])
        st.write("**Current Level:**", student["level"])

    with col2:
        st.write("**Learning Goal:**", student["goal"])
        st.write("**Existing Skills:**", student["skills"])

    # PERSONALIZED LEARNING PATH
    st.header("📚 Your Personalized Learning Path")

    if path:

        for index, module in enumerate(path, start=1):

            st.write(
                f"**{index}. {module['name']}** "
                f"({module['level']})"
            )

    else:
        st.info("You have completed all recommended modules.")

    # LEARNING PROGRESS
    st.header("📊 Learning Progress")

    completed_modules = []

    for module in path:

        module_name = module["name"]

        is_completed = st.checkbox(
            f"Completed: {module_name}",
            value=module_name in st.session_state.completed_modules,
            key=f"completed_{module_name}"
        )

        if is_completed:
            completed_modules.append(module_name)

    st.session_state.completed_modules = completed_modules

    total = len(path)
    completed = len(completed_modules)

    if total > 0:

        percentage = completed / total

        st.progress(percentage)

        st.write(
            f"Completed: {completed}/{total} modules"
        )

        st.write(
            f"Overall Progress: {percentage * 100:.1f}%"
        )

    else:
        percentage = 1.0
        st.success("All recommended modules completed!")

    # ADAPTIVE DIFFICULTY
    st.header("🧠 Adaptive Difficulty Adjustment")

    if percentage < 0.40:
        target_difficulty = "Beginner"

    elif percentage < 0.75:
        target_difficulty = "Intermediate"

    else:
        target_difficulty = "Advanced"

    # Q-LEARNING RECOMMENDATION
    agent = st.session_state.q_agent

    recommended_difficulty = agent.choose_action(
        student["level"]
    )

    # UPDATE Q-LEARNING WHEN PROGRESS CHANGES
    if percentage != st.session_state.last_progress:

        reward = (
            1 if recommended_difficulty == target_difficulty
            else -0.1
        )

        agent.learn(
            student["level"],
            recommended_difficulty,
            reward,
            target_difficulty
        )

        st.session_state.last_progress = percentage

    st.write(
        "**Q-Learning Recommended Difficulty:**",
        recommended_difficulty
    )

    st.write(
        "**Progress-Based Difficulty:**",
        target_difficulty
    )

    if target_difficulty == "Beginner":
        st.info("Focus on basic concepts and practice.")

    elif target_difficulty == "Intermediate":
        st.info("You are progressing! Try intermediate topics.")

    else:
        st.success(
            "Excellent progress! You are ready for advanced topics."
        )

    # MODULE DETAILS
    st.header("📋 Learning Module Details")

    if path:

        df = pd.DataFrame(path)

        st.dataframe(
            df,
            use_container_width=True
        )

    # LEARNING SUMMARY
    st.header("📈 Learning Summary")

    st.metric("Total Modules", total)
    st.metric("Completed Modules", completed)
    st.metric("Remaining Modules", total - completed)

    st.success("Your learning dashboard is updated!")

else:

    st.info(
        "Enter your student details in the sidebar "
        "and click Generate Learning Path."
    )

# SIDEBAR FOOTER
st.sidebar.markdown("---")
st.sidebar.caption(
    "AI Learning Path Generator | Data Alcott Systems"
)
