# 🧬 Bhupendra — Data Scientist Portfolio

A beautiful, dark-themed Streamlit dashboard showcasing Bhupendra's data science profile.
Built as a Dockerised "Hello World" first post.

---

## 🚀 Quick Start (Docker)

### Option 1 — Docker Compose (recommended)
```bash
docker compose up --build
```

### Option 2 — Docker CLI
```bash
docker build -t bhupendra-portfolio .
docker run -p 8501:8501 bhupendra-portfolio
```

Then open your browser at → **http://localhost:8501**

---

## 🛠️ Run Locally (without Docker)
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure
```
.
├── app.py              # Main Streamlit application
├── Dockerfile          # Container build instructions
├── docker-compose.yml  # Easy multi-container orchestration
├── requirements.txt    # Python dependencies
└── README.md           # You are here
```

---

## ✨ Features
- Dynamic time-based greeting (Good morning / afternoon / evening)
- Live ticker showing randomised "work in progress" messages
- Animated stat cards with key career metrics
- Interactive skill proficiency bars
- Terminal-style profile card
- Detailed experience & project showcase
- Fully dark-themed with cyan accent palette

---

Built with ❤️ using **Streamlit** · Dockerised for easy deployment
