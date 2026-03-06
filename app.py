import streamlit as st
import ast
import datetime

st.set_page_config(page_title="Code Quality Assistant", layout="wide")

# -------------------------------
# Initialize session state variables
# -------------------------------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "progress" not in st.session_state:
    st.session_state.progress = []
if "mistakes" not in st.session_state:
    st.session_state.mistakes = {}

# -------------------------------
# Tabs for separate pages
# -------------------------------
tab1, tab2 = st.tabs(["🔑 Login Page", "💻 Code Checker"])

# -------------------------------
# Authentication Page
# -------------------------------
with tab1:
    st.title("Login Page")

    valid_users = {
        "elaya": "12345",
        "admin": "admin123",
        "student": "pass123"
    }

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in valid_users and valid_users[username] == password:
            st.session_state.authenticated = True
            st.success(f"✅ Login successful! Welcome, {username}")
        else:
            st.error("❌ Invalid username or password.")
            st.info("💡 Suggestion: Check spelling and case sensitivity.")

# -------------------------------
# Code Checker Page
# -------------------------------
with tab2:
    if not st.session_state.authenticated:
        st.error("⚠️ You must log in first on the Login Page.")
        st.stop()

    # Sidebar dashboard
    st.sidebar.title("📖 Instructions")
    st.sidebar.write("""
    1. Choose your language (Python, C, C++).
    2. Paste your code in the text area.
    3. Click 'Check Code'.
    4. If errors are found → you'll see suggestions and corrected Hello World code.
    5. If correct → you'll see efficiency and complexity.
    """)

    # Toggle for progress
    if st.sidebar.checkbox("📈 Show Progress"):
        st.sidebar.subheader("Your Progress")
        if st.session_state.progress:
            for day, eff in st.session_state.progress:
                st.sidebar.write(f"- {day}: {eff}")
        else:
            st.sidebar.write("No progress yet. Try running some code!")

    # Toggle for mistakes
    if st.sidebar.checkbox("🔁 Show Mistakes"):
        st.sidebar.subheader("Repeated Mistakes")
        if st.session_state.mistakes:
            for day, trials in st.session_state.mistakes.items():
                st.sidebar.write(f"- {day}: Took {trials} trial(s) to fix errors.")
        else:
            st.sidebar.write("No mistakes recorded yet.")

    # Main Code Checker UI
    st.title("Code Checker")

    language = st.selectbox("Choose your language:", ["Python", "C", "C++"])
    code_input = st.text_area("Enter your code here:", height=200)

    HELLO_WORLD = {
        "Python": "print('Hello World')\nprint('hii')",
        "C": "#include <stdio.h>\nint main() {\n    printf(\"Hello World\\n\");\n    printf(\"hii\\n\");\n    return 0;\n}",
        "C++": "#include <iostream>\nusing namespace std;\nint main() {\n    cout << \"Hello World\" << endl;\n    cout << \"hii\" << endl;\n    return 0;\n}"
    }

    def check_code(language, code):
        if language == "Python":
            try:
                ast.parse(code)
                return None
            except Exception as e:
                return str(e)
        elif language == "C":
            if "printf" not in code or "#include" not in code:
                return "C code must include <stdio.h> and use printf."
        elif language == "C++":
            if "cout" not in code or "#include" not in code:
                return "C++ code must include <iostream> and use cout."
        return None

    if st.button("Check Code"):
        error_message = check_code(language, code_input)

        if error_message:
            st.error(f"❌ Error detected: {error_message}")
            st.write("💡 Correct Hello World program:")
            st.code(HELLO_WORLD[language], language.lower())
            st.info("Fix the code and re-run to see efficiency and complexity.")

            # Track mistakes
            today = str(datetime.date.today())
            st.session_state.mistakes[today] = st.session_state.mistakes.get(today, 0) + 1

        else:
            loop_count = code_input.count("for") + code_input.count("while")
            if loop_count == 0:
                efficiency = "Good efficiency"
            elif loop_count == 1:
                efficiency = "Better efficiency"
            else:
                efficiency = "Bad efficiency"

            st.success("✅ Code is correct!")
            st.info(f"🕒 Time Complexity: {'O(n)' if loop_count else 'O(1)'}")
            st.info(f"💾 Space Complexity: {'O(n)' if 'list' in code_input or 'malloc' in code_input else 'O(1)'}")
            st.write(f"⚡ Efficiency: {efficiency}")

            # Track progress
            today = str(datetime.date.today())
            st.session_state.progress.append((today, efficiency))
