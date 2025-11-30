CodeBros – Real-Time Collaborative Coding Platform

A simple real-time coding platform built using  React,TypeScript,FastAPI,WebSockets and OpenAI GPT-4o-mini.
users can create/join a coding room, edit code together live, see participants,  
and ask AI (OpenAI GPT-4o-mini) for coding help.

---

🚀 Tech Stack
Frontend: Next.js, React, Monaco Editor, WebSockets  
Backend: FastAPI, SQLAlchemy, WebSockets, OpenAI API  
Database: MYSql

---

 📌 Features
- Create / Join coding rooms  
- Real-time collaborative code editor  
- Shows participants & typing status  
- AI code assistant  
- Copy Room ID  
- Simple and clean UI  


⚙️ Backend Setup

1. Go to the backend folder:
```bash
cd backend
Create .env:
OPENAI_API_KEY=your-openai-key
Install dependencies:
pip install -r requirements.txt
Start backend:
uvicorn main:app --reload
⚙️ Frontend Setup
2.Go to frontend:

cd frontend
Install packages:
npm install
Start frontend:
npm run dev