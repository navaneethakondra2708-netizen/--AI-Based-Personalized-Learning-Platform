
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="AI Personalized Learning Platform",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 AI-Based Personalized Learning Platform")
st.write("Learn smarter with personalized course recommendations!")

# Course dataset
courses = pd.DataFrame({
    "Course": [
        "Python Programming",
        "Java Programming",
        "Artificial Intelligence",
        "Machine Learning",
        "Data Science",
        "DBMS",
        "Web Development",
        "Computer Networks"
    ],
    "Category": [
        "Programming", "Programming", "AI", "AI",
        "Data Science", "Database", "Web", "Networking"
    ],
    "Level": [
        "Beginner", "Beginner", "Intermediate",
        "Advanced", "Intermediate", "Beginner",
        "Beginner", "Intermediate"
    ],
    "Duration": [
        "4 Weeks", "5 Weeks", "6 Weeks", "8 Weeks",
        "6 Weeks", "4 Weeks", "5 Weeks", "6 Weeks"
    ]
})

# Session state
if "completed" not in st.session_state:
    st.session_state.completed = []

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

# Sidebar
st.sidebar.title("Student Details")

name = st.sidebar.text_input("Enter your name")

interest = st.sidebar.selectbox(
    "Select your interest",
    ["Programming", "AI", "Data Science",
     "Database", "Web", "Networking"]
)

level = st.sidebar.selectbox(
    "Select your skill level",
    ["Beginner", "Intermediate", "Advanced"]
)

st.sidebar.write("---")
st.sidebar.info("Choose your interests to get personalized courses.")

# Main dashboard
if name:
    st.session_state.student_name = name

    st.subheader("👋 Welcome " + name)

    # Dashboard metrics
    col1, col2, col3 = st.columns(3)

    col1.metric("Total Courses", len(courses))
    col2.metric("Completed Courses", len(st.session_state.completed))

    progress = (
        len(st.session_state.completed) / len(courses)
    ) * 100

    col3.metric("Learning Progress", f"{progress:.1f}%")

    # Personalized recommendations
    st.header("🤖 Personalized Course Recommendations")

    recommended = courses[
        courses["Category"] == interest
    ]

    if recommended.empty:
        recommended = courses

    st.write(
        f"Recommended courses for your interest: **{interest}**"
    )

    st.dataframe(
        recommended,
        use_container_width=True,
        hide_index=True
    )

    # All courses
    st.header("📚 Available Courses")

    selected_course = st.selectbox(
        "Select a course to complete",
        courses["Course"].tolist()
    )

    if st.button("Mark Course as Completed"):
        if selected_course not in st.session_state.completed:
            st.session_state.completed.append(selected_course)
            st.success("Course completed successfully!")
        else:
            st.warning("This course is already completed.")

    # Completed courses
    st.header("✅ Completed Courses")

    if st.session_state.completed:
        for course in st.session_state.completed:
            st.write("✔️", course)
    else:
        st.info("No courses completed yet.")

    # Progress visualization
    st.header("📊 Learning Progress Analysis")

    completed_count = len(st.session_state.completed)
    remaining_count = len(courses) - completed_count

    fig, ax = plt.subplots()

    ax.bar(
        ["Completed", "Remaining"],
        [completed_count, remaining_count]
    )

    ax.set_ylabel("Number of Courses")
    ax.set_title("Student Learning Progress")

    st.pyplot(fig)
    plt.close(fig)

    # Quiz section
    st.header("📝 Python Basic Quiz")

    question = st.radio(
        "Which language is commonly used for AI development?",
        ["HTML", "Python", "CSS", "SQL"]
    )

    if st.button("Submit Quiz"):
        if question == "Python":
            st.success("Correct Answer! 🎉")
        else:
            st.error("Incorrect. The correct answer is Python.")

else:
    st.info("Please enter your name in the sidebar to start learning.")

# Footer
st.write("---")
st.caption("AI-Based Personalized Learning Platform | Python Project")
