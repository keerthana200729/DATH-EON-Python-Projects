DATH EON – Python Projects

A collection of four Python projects developed as part of the DATH EON Internship Program. These projects demonstrate practical Python programming, problem-solving, file handling, data processing, automation, and interactive application development.

Projects Included

1. Hangman Word Guessing Game (Console)

File: "hangman.py"

A terminal-based word guessing game where users try to identify a hidden word one letter at a time.

Features:

- Random word selection from a word list.
- Maximum of 6 incorrect attempts.
- ASCII-based hangman graphics.
- Tracks previously guessed letters.
- Prevents duplicate penalty deductions.
- Displays win or lose messages.

Technologies: Python 3, Random Module, File Handling, String Manipulation.

2. Stock Portfolio Performance Tracker

File: "portfolio.py"

A Python-based investment portfolio tracking utility that calculates portfolio value and tracks stock performance.

Features:

- Accepts stock ticker symbols, purchase prices, and share quantities.
- Calculates total portfolio value.
- Computes investment gain or loss for each holding.
- Tracks portfolio performance.
- Exports transaction summaries into a CSV file.

Technologies: Python 3, CSV Module, File Handling, Stock Price Data.

Output: "portfolio_summary.csv"

3. Automated File Organizer & Cleanup Utility

File: "organizer.py"

An automated file management utility that organizes files into separate folders based on their file extensions.

Features:

- Scans files in a selected directory.
- Identifies files based on their extensions.
- Automatically creates category-based folders.
- Moves files into appropriate folders.
- Handles naming conflicts and file permission errors.
- Displays an execution summary.

Technologies: Python 3, OS Module, Shutil Module, Pathlib.

4. Rule-Based Interactive Terminal Assistant / Chatbot

File: "chatbot.py"

A rule-based conversational chatbot that responds to user queries using keyword recognition and predefined responses.

Features:

- Recognizes multiple user intents.
- Uses keywords and regular expressions.
- Provides responses to frequently asked questions.
- Uses a JSON dataset for sample FAQ responses.
- Handles unknown queries with fallback responses.
- Supports exit commands such as bye, exit, and quit.

Technologies: Python 3, Regular Expressions, JSON Module, String Processing.

Dataset: "sample_faq.json"

---

Technologies Used

- Python 3
- Random Module
- CSV Module
- OS Module
- Shutil Module
- Pathlib Module
- JSON Module
- Regular Expressions
- File Handling

Project Structure

DATH-EON-Python-Projects/
│
├── README.md
│
├── hangman.py
├── words.txt
│
├── portfolio.py
├── portfolio_summary.csv
│
├── organizer.py
│
├── chatbot.py
├── sample_faq.json
│
└── constituents.txt

Installation and Execution

Prerequisites

- Python 3 installed on your system.
- A code editor such as VS Code or PyCharm.

Steps to Run

1. Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_LINK

2. Navigate to the project directory:

cd DATH-EON-Python-Projects

3. Run the required project:

Hangman Game

python3 hangman.py

Stock Portfolio Tracker

python3 portfolio.py

File Organizer

python3 organizer.py

Interactive Chatbot

python3 chatbot.py

Note: Keep the required datasets in the same directory as their corresponding Python programs. Use the appropriate input directory when running the file organizer.

Learning Outcomes

Through these four projects, I gained practical experience in:

- Python fundamentals and problem-solving.
- Conditional statements, loops, and functions.
- Data structures and string manipulation.
- File handling and CSV operations.
- Directory management and automation.
- JSON processing and regular expressions.
- Building interactive console-based applications.

Acknowledgement

I sincerely thank DATH EON for providing this internship opportunity and helping me improve my Python programming skills through practical project development.

---

Internship: DATH EON – Python Projects
Programming Language: Python 3
Projects Completed: 4
