import streamlit as st
import pandas as pd

# --- App Title ---
st.set_page_config(page_title="Student Report Generator", layout="centered")
st.title("🎓 Student Report Generator")

# Initialize session state to store students
if "students" not in st.session_state:
    st.session_state.students = []

# --- Add Student Form ---
with st.form("student_form", clear_on_submit=True):
    st.subheader("Add a New Student")
    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, max_value=100, step=1)
    
    subjects = st.text_area(
        "Enter subjects separated by commas (e.g., Math, Science, English)"
    )
    
    marks_input = st.text_area(
        "Enter marks for each subject separated by commas in the same order "
        "(e.g., 95, 88, 76)"
    )
    
    submitted = st.form_submit_button("Add Student")
    
    if submitted:
        try:
            subject_list = list({s.strip(): None for s in subjects.split(",")}.keys())  # unique
            marks_list = [float(m.strip()) for m in marks_input.split(",")]
            
            if len(subject_list) != len(marks_list):
                st.error("Number of subjects and marks must match.")
            else:
                student = {
                    "personal_info": (name, age),
                    "subjects": set(subject_list),
                    "marks": list(zip(subject_list, marks_list))
                }
                st.session_state.students.append(student)
                st.success(f"Student {name} added successfully!")
        except Exception as e:
            st.error(f"Error: {e}")

# --- Display Student Reports ---
if st.session_state.students:
    st.subheader("📋 Student Summary Report")
    
    for i, student in enumerate(st.session_state.students, start=1):
        name, age = student["personal_info"]
        st.markdown(f"**Student {i}: {name}, Age: {age}**")
        
        # Prepare DataFrame for display
        df = pd.DataFrame(student["marks"], columns=["Subject", "Marks"])
        st.table(df)
        
        total = df["Marks"].sum()
        avg = df["Marks"].mean()
        st.write(f"**Total Marks:** {total}, **Average:** {avg:.2f}")
        
        # Optional: Chart
        st.bar_chart(df.set_index("Subject")["Marks"])
        
        st.markdown("---")

# --- Footer ---
st.caption("Created with ❤️ using Streamlit")
