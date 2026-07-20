from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from models.user import User
from models.tourism_record import TourismRecord
from models.prediction_history import PredictionHistory
