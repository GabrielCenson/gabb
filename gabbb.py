import streamlit as st
import time
from datetime import date

st.set_page_config(layout="wide")
st.sidebar.title ("Navigation")
page = st.sidebar.selectbox("go to", ["Home", 
"Add Task", 
"Task List", 
"Study Timer", 
"Statistics", 
"About"])

if "tasks" not in st.session_state:
    st.session_state.tasks = []

if page == "Home":
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/f/f5/RTU_Logo.jpg/250px-RTU_Logo.jpg")
    st.title("Student study planner")
    st.header("Welcome!")
    name = st.text_input("Enter your name")
    studyhours = st.slider("How many hours do you study per day?", 0, 10)
    if st.button("Apply Preferences"):
        st.success("Preferences applied successfully!")

    st.subheader("Daily Motivation")

    quote = st.selectbox(
        "Choose a motivational quote",
        ["if god is all you have then you have all you need", 
        "everyday may not be good, but there's something good in every day", 
        "never give up on your dream, keep sleeping", 
        "doubt kills more dreams than failure ever will", 
        "don't watch the clock; do what it does. keep going", 
        "if theres a way no way",
        "if youre tired, guitarist",
        "the happiness of your life depends on the quality of your thoughts"]
    )
    st.warning(quote)  

elif page == "Add Task":
    st.title("+ Add Study Task")

    taskname = st.text_input("Task Name")

    subject = st.selectbox(
        "Subject",
        ["Quantitative Methods", 
        "Networking", 
        "Integrative programming", 
        "Computer Graphics", 
        "Multimedia Production Design", 
        "Other"]
    )

    duedate = st.date_input("Due Date", date.today())
    studytime = st.time_input("Go-to study hours")

    priority = st.radio(
        "Priority",
        ["High", "Medium", "Low"]
    )

    difficulty = st.slider("Task Difficulty", 1, 5)
    notes = st.text_area("Side Notes")

    if st.button("Add Task"):
        task = {
            "name": taskname,
            "subject": subject,
            "date": duedate,
            "priority": priority
        }
        st.session_state.tasks.append(task)
        st.success("Task added successfully!")

elif page == "Task List":
    st.title("Your Tasks")
    
    if len(st.session_state.tasks) == 0:
        st.warning("No tasks added yet.")
    else:
        for i, task in enumerate(st.session_state.tasks):
            col1, col2 = st.columns([4, 1])
            with col1:
                task_text = f"**{task['name']}** | {task['subject']} | Due: {task['date']} | Priority: {task['priority']}"
                if task.get('completed'):
                    st.write(f"~~{task_text}~~")
                    st.success(f"Task '{task['name']}' completed!")
                else:
                    st.write(task_text)

            with col2:
                if st.button("Complete", key=f"complete_{i}"):
                    st.session_state.tasks[i]['completed'] = True

                    st.rerun()

elif page == "Study Timer":
    st.title("Study Timer")
    minutes = st.number_input("Study Minutes", 1, 120, 25)

    if st.button("Start Timer"):
        progress = st.progress(0)
        seconds_per_step = (minutes * 60) / 100 
        
        for i in range(100):
            time.sleep(seconds_per_step)
            progress.progress(i + 1)
        st.success("Time’s up! Excellent work. Take a short break before your next session.")

elif page == "Statistics":
    st.title("Study Statistics")

    totaltasks = len(st.session_state.tasks)
    st.metric("Total Tasks", totaltasks)
    productivity = st.slider("How productive do you feel today?", 1, 10)
    st.write("Productivity Level:", productivity)

    if productivity < 3:
        st.error("Clear the clutter and get focused. You can do it!")

    elif productivity < 7:
        st.warning("Doing fine, but let's turn 'good' into 'great'.")

    else:
        st.success("You got so much done! Time to relax.")

elif page == "About":
    st.title("About This App")
    st.header("App description")
    st.write("This is a student study planner application designed to help students organize their study sessions, manage tasks, and stay motivated. It provides features such as task management, a study timer, and productivity tracking to enhance the study experience.")
    st.header("Target Users")
    st.write("This app is ideal for students of all levels who want to improve their study habits, manage their time effectively, and stay motivated throughout their academic journey.")
    st.header("Inputs Collected")
    st.write("""- User name
- Daily study hours preference
- Motivational quote selection      
- Task details (name, subject, due date, priority, difficulty, notes)
- Study timer duration
- Productivity level""")
    st.header("Outputs Provided")
    st.write("""- Personalized motivational quotes
- Task list with completion status
- Study timer with progress indication
- Productivity feedback based on user input""")