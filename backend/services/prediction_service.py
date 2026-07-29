from models import db
from models.tourist_record import TouristRecord
from models.prediction import PredictionHistory
from prediction.feature_engineering import build_feature_vector
from prediction.model_trainer import train_model
from prediction.predictor import load_model, predict_visitors, predict_revenue, get_confidence
from prediction.recommendation_service import RecommendationService

SHORT_MONTHS_LIST = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

class PredictionService:

    @staticmethod
    def predict(destination=None, month=None, year=None, category=None):
        records = TouristRecord.query.all()
        if not records:
            return {
                'success': False,
                'error': 'No historical data available for prediction in database.',
                'expectedVisitors': 0,
                'expectedRevenue': 0,
                'growth': 0
            }

        # Fallback values if arguments not supplied
        if not destination or not month or not category:
            last_rec = records[-1]
            destination = destination or last_rec.destination
            month = month or last_rec.month
            year = year or (last_rec.year + 1)
            category = category or last_rec.category

        model_payload, scaler = load_model()
        if model_payload is None or scaler is None:
            success, msg, model_payload, scaler = train_model(records)
            if not success or model_payload is None:
                return {
                    'success': False,
                    'error': f'Failed to train prediction model: {msg}'
                }

        features = build_feature_vector(month, year, destination, category, records)

        v_preds = predict_visitors(model_payload, scaler, features)
        r_preds = predict_revenue(model_payload, scaler, features)

        expected_visitors = v_preds[0] if v_preds else 0
        expected_revenue = r_preds[0] if r_preds else 0.0
        confidence = get_confidence(model_payload)

        growth = PredictionService._calculate_growth(records, destination, expected_visitors)
        trend = PredictionService._generate_trend(model_payload, scaler, destination, year, category, records)

        recommendations = RecommendationService.generate_recommendations(
            growth, expected_visitors, expected_revenue, month, destination, category
        )

        PredictionService.save_prediction(destination, month, year, expected_visitors, expected_revenue, growth, confidence)

        return {
            'success': True,
            'expectedVisitors': expected_visitors,
            'expectedRevenue': expected_revenue,
            'growth': growth,
            'confidence': confidence,
            'recommendations': recommendations,
            'trend': trend
        }

    @staticmethod
    def _generate_trend(model_payload, scaler, destination, year, category, records):
        trend = []
        months = SHORT_MONTHS_LIST

        for i in range(6):
            m = months[i % 12]
            features = build_feature_vector(m, year, destination, category, records)
            v = predict_visitors(model_payload, scaler, features)
            trend.append({'month': m, 'visitors': v[0] if v else 0})

        return trend

    @staticmethod
    def _calculate_growth(records, destination, expected_visitors):
        dest_records = [r for r in records if r.destination.lower() == destination.lower()]
        if not dest_records:
            dest_records = records
        avg_hist_visitors = sum(r.visitors for r in dest_records) / max(len(dest_records), 1)
        if avg_hist_visitors <= 0:
            return 0.0
        growth_val = ((expected_visitors - avg_hist_visitors) / avg_hist_visitors) * 100.0
        return round(growth_val, 1)

    @staticmethod
    def save_prediction(destination, month, year, predicted_visitors, predicted_revenue, growth, confidence):
        try:
            entry = PredictionHistory(
                destination=destination,
                month=month,
                year=year,
                predicted_visitors=predicted_visitors,
                predicted_revenue=predicted_revenue,
                growth=growth,
                confidence=confidence
            )
            db.session.add(entry)
            db.session.commit()
        except Exception:
            db.session.rollback()

    @staticmethod
    def get_history():
        try:
            history = PredictionHistory.query.order_by(PredictionHistory.created_at.desc()).all()
            return [h.to_dict() for h in history]
        except Exception:
            return []
