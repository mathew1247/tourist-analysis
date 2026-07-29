from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from models.user import User
from models.tourist_record import TouristRecord, TourismRecord
from models.prediction import PredictionHistory
