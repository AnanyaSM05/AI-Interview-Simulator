# AI Interview Simulator 🎤🤖

An AI-powered Interview Preparation Platform that helps users practice technical and HR interviews using Generative AI.  
The application generates interview questions, analyzes responses, and provides intelligent feedback to improve interview performance.

Built using Python, Streamlit, OpenAI/Gemini APIs, and NLP techniques.

---

## 🚀 Features

- 🎯 AI-generated interview questions
- 💬 Real-time interview simulation
- 🧠 NLP-based answer evaluation
- 📄 Resume-based question generation
- 📊 Performance feedback & scoring
- 🔍 Context-aware response generation using RAG
- 📁 Upload PDF/DOCX resumes
- ⚡ Interactive Streamlit UI

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### AI & NLP
- OpenAI API / Gemini API
- LangChain
- Sentence Transformers
- Transformers

### Vector Database
- FAISS

### File Processing
- PyPDF2
- python-docx

---

## 📂 Project Structure

```bash
AI-Interview-Simulator/
│── app.py
│── requirements.txt
│── .env
│── README.md
│── uploads/
│── utils/
│── data/
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/AnanyaSM05/AI-Interview-Simulator.git
cd AI-Interview-Simulator
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Mac/Linux

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add API Key

Create a `.env` file in the root folder and add:

```env
GOOGLE_API_KEY=your_api_key_here
```

OR

```env
OPENAI_API_KEY=your_api_key_here
```

⚠️ Never upload your API key to GitHub.

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Application runs on:

```bash
http://localhost:8501
```

---

## 📸 Demo Workflow

1. Upload Resume or Documents  
2. AI extracts text from uploaded files  
3. Generates interview questions  
4. User answers questions  
5. AI evaluates responses  
6. Displays performance feedback and score  

---

## 🧠 How It Works

- Uploaded documents are processed using NLP techniques
- Text embeddings are generated using Sentence Transformers
- FAISS performs semantic similarity search
- LLM generates interview questions and evaluates answers
- Streamlit provides an interactive frontend interface

---

## 🔥 Future Enhancements

- 🎙️ Voice-based interview simulation
- 📈 Advanced analytics dashboard
- 🌐 Cloud deployment on AWS/Render
- 👤 User authentication system
- 🧾 Interview history tracking

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit changes
4. Push changes
5. Create a Pull Request

---

## 📜 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Ananya S M**

GitHub: https://github.com/AnanyaSM05

---

⭐ If you like this project, give it a star on GitHub!
