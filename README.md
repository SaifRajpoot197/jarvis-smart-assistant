# 🤖 Jarvis - Smart Self-Learning CLI Assistant

A versatile, self-learning command-line AI assistant built in Python. Beyond basic conversation and persistent memory, Jarvis can solve math expressions, check even/odd numbers, recall your friends list, and learn new responses directly from you.

## ✨ Features

* **🧠 Self-Learning Memory:** Learns answers to unknown questions from the user and saves them permanently in `brain.json`.
* **🧮 Built-in Math Calculator:** Evaluates basic arithmetic expressions (`+`, `-`, `*`, `/`, `%`) directly in the chat.
* **🔢 Even / Odd Checker:** Extracts numbers from your message and tells you whether they are even or odd.
* **👥 Personal Info & Friends List:** Remembers your friends (`Jason`, `Lucia`, `Mandy`) and its own persona details.
* **⚡ Zero External Dependencies:** Runs using only Python's built-in `json` module.

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your system.

### Installation & Usage
1. Clone the repository or download the script:
   ```bash
   git clone https://github.com
   cd jarvis-smart-assistant
   ```
2. Run the Python script:
   ```bash
   python jarvis.py
   ```
3. Chat, calculate, or teach Jarvis new things. Type `bye` to exit.

## 💬 Commands & Capabilities

| Feature | Example Input | Jarvis Response |
| :--- | :--- | :--- |
| **Greetings** | `Hi` / `How are you?` | `Hello! How are you?` |
| **Identity** | `What is your owner name?` | `My owner name is Saif!` |
| **Favorites** | `What is your favourite color?` | `Black is my favourite color` |
| **Friends List** | `Who is my friend?` | `Your friends are Jason, Lucia, Mandy` |
| **Even / Odd** | `Is 42 even or odd?` | `42 is Even!` |
| **Math Solver** | `25 * 4 + 10` | `The answer is 110` |
| **Self-Learning** | *Any unknown question* | Prompts you to teach it and saves to `brain.json` |

## 📂 Project Structure

```text
jarvis-smart-assistant/
│
├── jarvis.py      # Main assistant script
├── brain.json     # Auto-generated JSON file storing learned responses
└── README.md      # Project documentation
```

## 👤 Author
* **Saif**
