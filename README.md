# TKR Chatbot 🤖

TKR Chatbot is a simple AI-powered chatbot built using **Streamlit** and **Ollama**.
It allows users to interact with a local AI model through a clean web interface. The chatbot maintains conversation history and generates responses using the **Gemma 2B** model.

---

## 🚀 Features

* Interactive chatbot interface
* Maintains conversation history
* Uses a local AI model via Ollama
* Real-time streaming responses
* Simple and lightweight design using Streamlit

---

## 🛠️ Technologies Used

* Python
* Streamlit
* Ollama
* Gemma 2B Model

---

## 📂 Project Structure

```
TKR-Chatbot
│
├── chatbotapp.py      # Main Streamlit chatbot application
├── requirements.txt   # Required Python libraries
└── README.md          # Project documentation
```

---

## ⚙️ Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/tkr-chatbot.git
cd tkr-chatbot
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama from:
https://ollama.com/download

### 4. Download the AI model

```
ollama pull gemma:2b
```

---

## ▶️ Running the Chatbot

Start the Streamlit app:

```
python -m streamlit run chatbotapp.py
```

## 💬 Example Prompt

You can ask the chatbot questions like:

* "Explain Artificial Intelligence in simple terms."
* "Write a Python program to reverse a string."
* "What is machine learning?"

---

## ⚠️ Notes

* Make sure Ollama is installed and running.
* The chatbot uses the **Gemma 2B** model locally, so responses depend on your system resources.

---

## 📌 Future Improvements

* Add chat history download
* Improve UI design
* Add voice response support
* Use more advanced AI models

---

## 👨‍💻 Author

Aman Kumar

---

⭐ If you found this project useful, consider giving it a star on GitHub!
