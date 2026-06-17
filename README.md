# 🎓 CareerPath AI

### Advanced AI-Powered Career Guidance Chatbot

CareerPath AI is an intelligent career counseling chatbot built using **Python, Streamlit, and Google Gemini AI**. The application helps students discover suitable career paths through personalized conversations, structured profiling, and AI-driven guidance.

Unlike traditional chatbots, CareerPath AI follows a step-by-step counseling approach to understand a student's educational background, interests, skills, preferences, and future goals before providing guidance.

---

## 🚀 Overview

Choosing the right career can be overwhelming for students.

CareerPath AI simplifies this process by acting as a virtual career counselor that interacts with users conversationally and gathers important information before suggesting suitable career directions.

The application is powered by Google's Gemini models and includes intelligent model discovery, session memory, error handling, and dynamic API configuration.

---

## ✨ Key Features

### 🤖 AI-Powered Career Counseling

* Personalized career guidance
* Interactive student profiling
* Context-aware conversations
* Human-like counseling experience

### 📋 Structured Information Collection

The chatbot gathers information in stages:

* Basic Information
* Educational Background
* Academic Performance
* Interests
* Skills
* Preferences
* Career Goals

### ⚡ Universal Model Discovery Engine

The application automatically:

* Validates API keys
* Detects supported Gemini models
* Selects the best available model
* Creates a compatible chat session

Supported Models:

* Gemini 2.5 Flash
* Gemini 1.5 Flash
* Gemini 1.5 Pro
* Gemini 1.0 Pro

### 🔒 Secure API Key Handling

* User-controlled API configuration
* Dynamic key validation
* Safe session initialization

### 💬 Persistent Conversation Memory

* Session State Management
* Multi-turn conversations
* Context preservation

### 🛠 Robust Error Handling

Instead of crashing, the application:

* Detects model issues
* Handles invalid API keys
* Displays meaningful error messages
* Provides debugging feedback

### 📡 Live Connection Status

The sidebar displays the active Gemini model currently being used.

Example:

Connected via:
models/gemini-1.5-flash

---

## 🛠️ Technology Stack

| Technology        | Purpose                |
| ----------------- | ---------------------- |
| Python            | Core Programming       |
| Streamlit         | User Interface         |
| Google Gemini API | AI Model               |
| Session State     | Conversation Memory    |
| Generative AI     | Career Guidance Engine |

---

## 📂 Project Structure

```text
agent/
│
├── app.py
│
└── screenshots/
    ├── 001.png
    └── preview.png
```

---

## 🔄 Career Counseling Workflow

### Step 1

Basic Information

* Name
* Age

### Step 2

Educational Background

* Class 10
* Class 12
* Diploma
* Graduation
* Career Transition

### Step 3

Academic Information

* Stream
* Grades
* Favorite Subjects
* Weak Subjects

### Step 4

Interest Assessment

* Technology
* Business
* Design
* Healthcare
* Government Jobs
* Entrepreneurship

### Step 5

Skills Assessment

* Technical Skills
* Communication
* Leadership
* Creativity
* Problem Solving

### Step 6

Preferences

* Budget
* Location
* Learning Mode

### Step 7

Career Goals

* Desired Career
* Future Aspirations
* Long-Term Objectives

---

## 📸 Application Preview

### Home Screen

![CareerPath AI Chat](agent/CareerPath-AI/screenshots/preview.png)

### Chat Interface

![CareerPath AI](agent/CareerPath-AI/screenshots/001.png)

---

## ⚙️ Installation Guide

### Clone Repository

```bash
git clone https://github.com/your-username/CareerPath-AI.git
```

### Navigate to Project Folder

```bash
cd CareerPath-AI
```

### Install Dependencies

```bash
pip install streamlit google-generativeai
```

Or use:

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 📦 Requirements

Create a file named `requirements.txt`

```text
streamlit
google-generativeai
```

---

## 🔑 API Key Setup

1. Visit Google AI Studio
2. Generate a Gemini API Key
3. Launch the application
4. Enter the API key in the sidebar
5. Start your career counseling session

---

## 🎯 Use Cases

This application can assist:

* Class 10 Students
* Class 12 Students
* Diploma Students
* Undergraduate Students
* Graduates
* Career Switchers

---

## 🚀 Future Enhancements

* Career Recommendation Dashboard
* Student Profile Summary Generator
* PDF Career Reports
* College Recommendation System
* Scholarship Suggestions
* Resume Review Assistant
* Multi-Language Support
* Voice-Based Counseling
* Career Aptitude Assessment

---

## 📚 Learning Outcomes

This project demonstrates practical implementation of:

* Generative AI
* Prompt Engineering
* Streamlit Development
* API Integration
* Session State Management
* Conversational AI
* Error Handling
* Dynamic Model Selection

---

## ⭐ Support

If you found this project useful, consider giving it a star.

It helps support future development and improvements.

---

## 👨‍💻 Developer

Khushal Dak

B.Tech – Computer Science Engineering

Techno NJR Institute of Technology

---

### 🚀 Empowering Students Through AI-Powered Career Guidance
