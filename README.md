# Bharat Content AI – Multilingual Smart Content Assistant

## 🚀 Project Status: Codebase Ready
The full codebase for Backend (FastAPI) and Frontend (Next.js + Three.js) has been generated.

**Note**: Due to environment issues, you need to manually install dependencies for the frontend.

## 🛠️ Setup Instructions

### 1. Backend Setup (Python)
1. **Environment Variables**:
   - Copy `backend/.env.example` to `backend/.env`
   - Fill in your `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_REGION`.

2. **Run Server**:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```
*Server will start at `http://localhost:8000`*

### 2. Frontend Setup (Node.js)
Term 2:
```bash
cd frontend
npm install
npm run dev
```
*App will start at `http://localhost:3000`*

## 🌟 Features Implemented
- **Modern UI**: Dark mode, glassmorphism, 3D particle background.
- **AI Content Engine**: Prompts tailored for "Tier 2 Youth", "Corporate", etc.
- **Multilingual**: Hindi, Hinglish, Tamil, English.
- **Analytics**: Heuristic Engagement Scoring & Sentiment Analysis.

## 📂 Project Structure
- `backend/ai/`: Bedrock & Prompt Logic.
- `frontend/src/app/page.tsx`: Main UI Logic.
- `frontend/src/components/3d/`: R3F Visualizations.
