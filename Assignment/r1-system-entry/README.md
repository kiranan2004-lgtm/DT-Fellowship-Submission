# 🚀 Career Recommendation System (Decision Tree + AI Agent)

## 📌 Overview

This project builds a **Career Recommendation System** using two approaches:

* 🧠 **Decision Tree (Deterministic Logic)**
* 🤖 **AI Agent (Flexible Reasoning)**

The goal is to demonstrate how structured logic and AI can be combined to create better decision-making systems.

---

## ❗ Problem Statement

Students often struggle to choose the right career path due to:

* Lack of structured guidance
* Unclear understanding of their interests
* Confusing or generic advice

---

## 💡 Solution

We designed a **hybrid system**:

* **Decision Tree**

  * Uses predefined rules
  * Provides clear and consistent outputs

* **AI Agent**

  * Understands natural language input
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
* User-friendly interface (Flask Web App)
* Input validation for better user experience
* Explanation-based AI recommendations
* Guardrails to reduce AI hallucination

---

## 🛡️ AI Guardrails

To ensure reliable outputs:

* AI suggests only predefined career options
* Avoids assumptions beyond user input
* Provides reasoning for each recommendation
* Uses controlled language (no overconfidence)
* Handles unclear inputs with fallback responses

---

## 🎥 Demo

### Example 1

Input:
"I like math and coding"

Output:
Data Science

---

### Example 2

Input:
"I like creativity but not coding"

Output:
UI/UX Design

---

### Example 3

Input:
"I like problem solving but not coding"

Output:
Business Analytics / Product Roles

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

## 📸 Screenshot


```
![App Screenshot](screenshot.png)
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
