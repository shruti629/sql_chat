# 🤖 SQL Chatbot – Chat with Your Database Using LangChain

An AI-powered SQL Chatbot that allows users to interact with databases using natural language instead of writing SQL queries manually.

Built using **LangChain, Groq (Qwen), Streamlit, SQLite, and MySQL**, this project uses an AI-powered SQL Agent to understand user questions, generate SQL queries, execute them, and return meaningful responses.

## 🚀 Project Overview

Working with databases often requires knowledge of SQL. This project simplifies database interaction by allowing users to ask questions in plain English.

For example, instead of writing:

```sql
SELECT * FROM EMPLOYEES;
```

You can simply ask:

```text
Show me all employees.
```

The SQL Agent understands the question, interacts with the connected database, and provides the result.

## ✨ Features

- **Natural Language to SQL:** Ask database-related questions in simple English.
- **AI-Powered SQL Agent:** Uses LangChain's `create_sql_agent` to generate and execute SQL queries.
- **Multiple Database Support:** Connect to SQLite and MySQL databases.
- **Groq LLM Integration:** Uses Qwen through the Groq API.
- **Interactive Chat Interface:** Built with Streamlit.
- **Database Selection:** Choose between a local SQLite database and a MySQL database.
- **Conversation History:** Maintains chat messages during the session.
- **Clear Chat:** Reset the conversation using the sidebar option.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | AI agent framework |
| Groq API | LLM integration |
| Qwen | Language model |
| Streamlit | User interface |
| SQLite | Local database |
| MySQL | Relational database |
| SQLAlchemy | Database connectivity |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
sql_chat/
│
├── app.py              # Main Streamlit application
├── sqlite.py           # SQLite database setup
├── company.db          # SQLite company database
├── student.db          # Student database
├── requirements.txt    # Project dependencies
├── Readme.md           # Project documentation
└── .gitignore          # Git ignored files
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shruti629/sql_chat.git
```

### 2. Navigate to the Project Directory

```bash
cd sql_chat
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Get Your Groq API Key

- Visit https://console.groq.com/
- Create an account.
- Generate your API key.
- Keep your API key private.

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 💬 How to Use

1. Launch the Streamlit application.
2. Select your preferred database from the sidebar.
3. Enter your Groq API key.
4. For MySQL, provide the hostname, username, password, and database name.
5. Start asking questions in natural language.
6. The SQL Agent processes your question and returns the database response.

## 🧠 How It Works

```text
       User Question
             |
             ▼
     Streamlit Chat UI
             |
             ▼
       LangChain SQL Agent
             |
             ▼
         Groq LLM
          (Qwen)
             |
             ▼
      SQL Query Generation
             |
             ▼
       Database Execution
        /            \
       ▼              ▼
    SQLite           MySQL
       \              /
        ▼            ▼
        Query Results
             |
             ▼
       AI Response
             |
             ▼
       Streamlit UI
```

## 📌 Example Questions

You can ask questions such as:

- Show all employees.
- What is the average salary?
- Find employees belonging to a particular department.
- Which employee has the highest salary?
- Count the total number of records.
- Show the top five highest-paid employees.

*The questions depend on the tables and columns available in your connected database.*

## 🔐 Security Considerations

- Never upload API keys or database passwords to GitHub.
- Use environment variables for sensitive credentials.
- Restrict database permissions wherever possible.
- Avoid granting unrestricted write or administrative access to an AI agent.
- Validate generated SQL queries before executing them in production.

## 🎯 Learning Outcomes

Through this project, I explored:

- Building AI agents using LangChain.
- Understanding SQL Database Agents.
- Natural Language to SQL generation.
- Connecting LLMs with relational databases.
- Working with SQLite and MySQL.
- Integrating Groq API with Qwen.
- Developing interactive AI applications using Streamlit.

## 🔮 Future Improvements

- Add support for more database systems.
- Improve SQL query validation and error handling.
- Add database schema visualization.
- Implement authentication and role-based access.
- Add query execution history.
- Improve response accuracy and conversational memory.

## 👩‍💻 Author

**Shruti Kumari**

- GitHub: https://github.com/shruti629
- LinkedIn: https://www.linkedin.com/in/shruti-kumari-a83724286/

---

⭐ If you find this project useful, consider giving the repository a star!

**Built with Python, LangChain, and Generative AI.**