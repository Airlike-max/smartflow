<!-- PROJECT LOGO -->
<br />
<p align="center">
  <a href="https://github.com/USERNAME/REPO_NAME">
    <img src="https://cdn-icons-png.flaticon.com/512/4712/4712100.png" alt="Logo" width="100" height="100">
  </a>

  <h3 align="center">AI Workflow Assistant 🚀</h3>

  <p align="center">
    AI-ზე დაფუძნებული სამუშაო პროცესების მენეჯმენტის პლატფორმა
    <br />
    <a href="https://github.com/USERNAME/REPO_NAME"><strong>📖 იხილე დოკუმენტაცია »</strong></a>
    <br />
    <br />
    <a href="#">Live Demo</a>
    ·
    <a href="https://github.com/USERNAME/REPO_NAME/issues">Bug Report</a>
    ·
    <a href="https://github.com/USERNAME/REPO_NAME/issues">Feature Request</a>
  </p>

---

## 📌 აღწერა

**AI Workflow Assistant** — ეს არის **FastAPI**-ზე აგებული მოქნილი მიკროსერვისი, რომელიც საშუალებას გაძლევთ:
- ავტომატიზებული სამუშაო პროცესების შექმნა
- AI-ზე დაფუძნებული რეკომენდაციების მიღება
- რეალურ დროში კომუნიკაცია WebSocket-ებით
- მომხმარებელთა მართვა როლებისა და ავტორიზაციის სისტემით

---

## 🛠 გამოყენებული ტექნოლოგიები

- **Backend:** Python 3.11+, FastAPI
- **Database:** PostgreSQL
- **Cache/Queue:** Redis, Celery
- **Frontend (Optional):** Streamlit ან React
- **AI Engine:** OpenAI API
- **Security:** JWT, bcrypt, SQL Injection Protection
- **Deploy:** Docker, Kubernetes

---

## 📂 პროექტის სტრუქტურა

```bash
project-root/
│
├── app/
│   ├── main.py                    # FastAPI მთავარი ფაილი
│   ├── config.py                  # ძირითადი კონფიგურაციები
│   ├── models/
│   │   ├── __init__.py
│   │   ├── ai_config.py           # AI კონფიგურაციებისთვის მონაცემთა კლასები
│   │   └── user.py                # მომხმარებლის მოდელი
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── admin.py               # Admin კონფიგურაციის როუტი
│   │   └── ai_interaction.py      # მომხმარებელთან ურთიერთობის ლოგიკა
│   ├── services/
│   │   ├── __init__.py
│   │   └── ai_engine.py           # AI გადაწყვეტილებების ლოგიკა
│   └── utils/
│       ├── __init__.py
│       └── security.py            # ავტორიზაცია და დაცვა
│
├── frontend/
│   └── streamlit_ui.py            # Streamlit ინტერფეისი
│
├── tests/
│   ├── test_ai_config.py
│   └── test_auth.py
│
├── requirements.txt
├── .env.example
└── README.md
```

---

## 📷 UI და ფუნქციონალი

<p align="center">
  <img src="https://via.placeholder.com/800x400.png?text=Admin+Panel+Preview" alt="Admin Panel Preview" width="80%">
</p>
<p align="center">
  <img src="https://via.placeholder.com/800x400.png?text=AI+Chat+Interface" alt="AI Chat Interface" width="80%">
</p>

---

## 🚀 ინსტალაცია და გაშვება

**რეპოზიტორის კლონირება**
```bash
git clone https://github.com/USERNAME/REPO_NAME.git
cd REPO_NAME
```

**ვირტუალური გარემოს შექმნა**
```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows
```

**დამოკიდებულებების ინსტალაცია**
```bash
pip install -r requirements.txt
```

**.env ფაილის კონფიგურაცია**  
`.env.example` დააკოპირეთ `.env`-ად და შეავსეთ:
```ini
SECRET_KEY=your_secret_key
DATABASE_URL=postgresql://user:password@localhost/dbname
REDIS_URL=redis://localhost:6379
OPENAI_API_KEY=your_openai_key
```

**სერვერის გაშვება**
```bash
uvicorn app.main:app --reload
```

---

## 📌 API Endpoint-ები

**GET /**  
```json
{"message": "AI assistant is running"}
```

**POST /chat**  
_Request_
```json
{"message": "გამარჯობა"}
```
_Response_
```json
{"response": "გამარჯობა! როგორ შემიძლია დაგეხმარო?"}
```

---

## 🔒 უსაფრთხოება

- JWT ავტორიზაცია
- bcrypt-ით დაშიფრული პაროლები
- SQL Injection პრევენცია ORM-ის მეშვეობით
- HTTPS მხარდაჭერა

---

## 📈 მომავალი განვითარება

- ✅ რეალურ დროში ჩატი (WebSockets)
- ✅ როლებზე დაფუძნებული წვდომის კონტროლი
- 🚧 ანალიტიკის და სტატისტიკის დაფა
- 🚧 მრავალენოვანი მხარდაჭერა

---

## 📄 ლიცენზია

MIT License — თავისუფლად გამოიყენეთ და განავითარეთ.

---

<p align="center">დამზადებულია ❤️ და ☕-ზე დაყრდნობით</p>
