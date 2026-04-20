# 🚀 Career Recommendation System (Decision Tree + AI Agent)

## 📌 Overview

This project builds a **Career Recommendation System** using two approaches:

* 🧠 **Decision Tree (Deterministic Logic)**
* 🤖 **AI Agent (Flexible Reasoning)**

The system demonstrates how structured logic and AI can be combined to create better decision-making systems.

---

## ❗ Problem Statement

Students often face confusion while choosing career paths due to:

* Lack of structured guidance
* Unclear understanding of their interests
* Generic or non-personalized advice

---

## 💡 Solution

We designed a **hybrid system**:

### 🧠 Decision Tree

* Uses predefined rules
* Provides consistent and structured outputs
* Works well for clear, binary decisions

### 🤖 AI Agent

* Accepts natural language input
* Interprets user preferences
* Provides flexible and personalized recommendations

---

## ⚙️ System Architecture

```
User Input
   ↓
Choose Mode
   ↓
--------------------------
|                        |
Decision Tree        AI Agent
(Structured)         (Flexible)
|                        |
Fixed Output        Smart Output
--------------------------
        ↓
Final Recommendation
```

---

## 🧠 Key Insights

* Unstructured thinking leads to confusion
* Structured logic improves clarity
* AI improves flexibility but introduces uncertainty
* Combining both creates a more effective system

---

## 🧩 Features

* Dual-mode system (Decision Tree + AI Agent)
* User-friendly Flask web interface
* Input validation for better user experience
* Explanation-based recommendations
* Guardrails to reduce AI hallucination

---

## 🛡️ AI Guardrails

To ensure reliable output:

* AI suggests only predefined career options
* Avoids assumptions beyond user input
* Provides reasoning for each recommendation
* Uses controlled language (avoids overconfidence)
* Handles unclear inputs safely

---



## 📸 Screenshot

![App Screenshot](screenshot.png)

---

## 🛠️ Tech Stack

* Python
* Flask
* HTML + CSS

---

## ▶️ How to Run

1. Install dependencies:

```bash
pip install flask
```

2. Run the application:

```bash
python app.py
```

3. Open in browser:

```
http://127.0.0.1:5000/
```

---

## 🎯 Outcome

This project demonstrates:

* How deterministic systems provide clarity
* How AI systems provide flexibility
* How combining both leads to better decision-making

---

## 👤 Author

KIRAN A N

---

## 📌 Note

This project was developed as part of the DT Fellowship assignment to explore structured thinking and AI-based problem solving.
