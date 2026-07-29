# Tourist Analysis & Analytics Platform

A comprehensive Flask-based web application for managing tourist records, running data analytics, and predicting future visitor volume and revenue using machine learning.

## Project Structure

```
tourist-analysis/
│
├── backend/
│   ├── app.py                  # Main Flask application
│   ├── config.py               # App configuration
│   ├── requirements.txt        # Python dependencies
│   ├── runtime.txt             # Python version
│   ├── .env                    # Environment variables
│   │
│   ├── database/
│   │   ├── tourism.db          # SQLite database
│   │   └── init_db.py          # Database initialization script
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── tourist_record.py   # TouristRecord model
│   │   └── prediction.py       # PredictionHistory model
│   │
│   ├── routes/
│   │   ├── auth.py             # Authentication endpoints
│   │   ├── dashboard.py        # Dashboard summary endpoints
│   │   ├── analytics.py        # Analytics data endpoints
│   │   ├── prediction.py       # ML prediction routes
│   │   ├── records.py          # Tourist record CRUD & export routes
│   │   └── reports.py          # Monthly, yearly & destination report routes
│   │
│   ├── services/
│   │   ├── analytics_service.py # Data calculation services
│   │   └── prediction_service.py# Machine learning prediction services
│   │
│   ├── prediction/
│   │   ├── predictor.py        # Model loader and inference engine
│   │   ├── model.pkl           # Trained ML model payload
│   │   ├── feature_engineering.py
│   │   └── model_trainer.py    # Training logic
│   │
│   ├── templates/
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── records.html
│   │   ├── analytics.html
│   │   ├── prediction.html
│   │   └── reports.html
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   ├── images/
│   │   ├── icons/
│   │   └── uploads/
│   │
│   └── utils/
│       └── validator.py
│
├── README.md
├── .gitignore
└── LICENSE
```

## Getting Started

### Prerequisites
- Python 3.8+

### Installation & Setup

1. **Navigate to the backend directory**:
   ```bash
   cd backend
   ```

2. **Create a virtual environment & install dependencies**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. **Initialize the Database**:
   ```bash
   python database/init_db.py
   ```

4. **Run the Flask Application**:
   ```bash
   python app.py
   ```

5. Open `http://localhost:5000` in your browser.
