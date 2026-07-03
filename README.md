# CodeAlpha Python Programming Internship — Tasks

This repository contains my completed task submissions for the **CodeAlpha Python Programming Internship**. The internship is a hands-on program focused on building practical skills in Python fundamentals, data structures, file handling, and object-oriented programming, with exposure to real-world scripting and automation problems.

Out of the four tasks offered in the Python Programming track, I completed **three**:

| # | Task | Status |
|---|------|--------|
| 1 | Hangman Game | ⬜ Not attempted |
| 2 | Stock Portfolio Tracker | ✅ Completed |
| 3 | Task Automation with Python Scripts | ✅ Completed |
| 4 | Basic Chatbot | ✅ Completed |

---

## 📁 Repository Structure

The repository is organized with **one folder per task**, so each project is self-contained with its own source code and (where applicable) sample input/output files.

```
Codealpha_tasks/
│
├── Task2_Stock_Portfolio_Tracker/
│   ├── stock_tracker.py
│
├── Task3_Automation/
│   ├── automation_script.py
│   └── sample_input.txt   # example files used to demo the script
│   └── sample_output.txt   # example files used to demo the script
│
├── Task4_Simple_Chatbot/
│   └── chatbot.py
│
└── README.md                  # you are here
```

---

## 🖥 Internship Overview

This internship, offered by **CodeAlpha**, provides hands-on experience in Python development and scripting. It emphasizes mastering:

- Python fundamentals and control flow
- Data structures (lists, dictionaries)
- File handling (reading/writing `.txt` and `.csv` files)
- Object-oriented programming concepts
- Practical automation and scripting patterns

Interns are required to complete a minimum of **two to three tasks** from the provided task list to qualify for the internship completion certificate.

---

## ✅ Task Details

### Task 2: Stock Portfolio Tracker

**Goal:** Build a simple console-based tool that calculates the total value of a user's stock investments.

**What it does:**
- Prompts the user to input stock names and the quantity held for each.
- Looks up the price per share from a hardcoded dictionary of stock prices (e.g. `{"AAPL": 180, "TSLA": 250}`).
- Calculates and displays the total investment value across all entered stocks.
- Optionally saves a summary of the portfolio to a `.txt` or `.csv` file for record-keeping.

**Key concepts used:** dictionaries, user input/output, basic arithmetic operations, optional file handling.

**How to run:**
```bash
cd Stock Portfolio Tracker (Task 2)
python stock_tracker.py
```

---

### Task 3: Task Automation with Python Script

**Goal:** Automate a small, repetitive real-world task using Python's standard library.

**What it does:** This script automates a routine file-related task — such as organizing files, extracting structured data from a text file, or fetching and saving information from a fixed source — removing the need to do it manually.

**Key concepts used:** `os`, `shutil`, `re`, file handling, exception handling for robust error reporting (e.g. handling missing files, malformed input, or permission errors gracefully).

**How to run:**
```bash
cd Task3_Automation
python automation_script.py
```

---

### Task 4: Basic Chatbot

**Goal:** Build a simple rule-based chatbot that responds to a fixed set of user greetings and questions.

**What it does:**
- Accepts user text input such as `"hello"`, `"how are you"`, or `"bye"`.
- Matches the input against predefined patterns using conditional logic.
- Returns a predefined, friendly response for each recognized input (e.g. `"Hi!"`, `"I'm fine, thanks!"`, `"Goodbye!"`).
- Runs in a loop until the user ends the conversation.

**Key concepts used:** `if-elif` conditional logic, functions, loops, string matching, input/output handling.

**How to run:**
```bash
cd Task4_Simple_Chatbot
python chatbot.py
```

---

## 🛠 Tech Stack

- **Language:** Python 3.x
- **Libraries:** Standard library only — `os`, `shutil`, `re`, file I/O (no external dependencies required unless noted in an individual task folder)

---

## ▶️ Getting Started

To run any of the tasks locally:

1. Clone this repository:
   ```bash
   git clone https://github.com/shaheershaikh943/Codealpha_tasks.git
   cd Codealpha_tasks
   ```
2. (Optional but recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
3. Navigate into the task folder you want to run and execute the script as shown in each task's section above.

No external packages are required beyond the Python standard library unless otherwise specified.

---

## 📚 What I Learned

Working through these tasks strengthened my understanding of:

- Structuring small Python programs around clear, single-purpose functions
- Using dictionaries and basic arithmetic to model real-world data (stock prices/holdings)
- Writing automation scripts that interact safely with the file system
- Applying layered exception handling to make scripts resilient to bad input, missing files, and unexpected runtime errors
- Designing simple rule-based logic flows for interactive, conversational programs

---

## 🎓 About the Internship

This repository was built as part of the **CodeAlpha Python Programming Internship**, which includes:

- Internship Offer Letter
- Completion Certificate (QR Verified)
- Unique ID Certificate
- Letter of Recommendation (based on performance)
- Job Opportunities / Placement Support
- Resume Building Support

Learn more: [www.codealpha.tech](https://www.codealpha.tech)

---

## 📬 Contact

**Author:** Shaheer Shaikh
**GitHub:** [@shaheershaikh943](https://github.com/shaheershaikh943)

---

## 📄 License

This project is shared for educational and portfolio purposes as part of the CodeAlpha internship program.
