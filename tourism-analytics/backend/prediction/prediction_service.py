from datetime import date
from models import db
from models.tourism_record import TourismRecord
from models.prediction_history import PredictionHistory
from prediction.feature_engineering import build_feature_vector, MONTH_MAP
from prediction.model_trainer import train_model
from prediction.predictor import load_model, predict_visitors, predict_revenue, get_confidence
from prediction.recommendation_service import RecommendationService

SHORT_MONTHS_LIST = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

class PredictionService:

    @staticmethod
    def predict(destination, month, year, category):
        records = TourismRecord.query.all()
        if not records:
            return {
                'success': False,
                'error': 'No historical data available for prediction.'
            }

        success, msg, model = train_model(records, destination, category)
        if not success or model is None:
            avg_v = int(sum(r.visitors for r in records) / len(records))
            avg_r = round(sum(r.revenue for r in records) / len(records), 2)
            growth = PredictionService._calculate_growth(records, avg_v)
            return PredictionService._fallback_response(avg_v, avg_r, growth, 50, destination, month, year)

        target_time_idx = model['n_samples']
        features = build_feature_vector(month, year, destination, category, target_time_idx)

        v_preds = predict_visitors(model, features)
        r_preds = predict_revenue(model, features)

        expected_visitors = v_preds[0] if v_preds else 0
        expected_revenue = r_preds[0] if r_preds else 0
        confidence = get_confidence(model)

        growth = PredictionService._calculate_growth(records, expected_visitors)

        trend = PredictionService._generate_trend(model, destination, category, target_time_idx)

        recommendations = RecommendationService.generate_recommendations(
            growth, expected_visitors, expected_revenue, month, destination
        )

        PredictionService.save_prediction(destination, month, year, expected_visitors, expected_revenue, growth, confidence)

        return {
            'success': True,
            'prediction': {
                'expectedVisitors': expected_visitors,
                'expectedRevenue': expected_revenue,
                'growth': growth,
                'confidence': confidence
            },
            'recommendations': recommendations,
            'trend': trend
        }

    @staticmethod
    def _generate_trend(model, destination, category, start_idx):
        trend = []
        months = SHORT_MONTHS_LIST

        for i in range(6):
            m = months[i % 12]
            features = build_feature_vector(m, 2026, destination, category, start_idx + i)
            v = predict_visitors(model, features)
            trend.append({'month': m, 'visitors': v[0] if v else 0})

        return trend

    @staticmethod
    def _calculate_growth(records, expected_visitors):
        if not records or len(records) < 2:
            return 0
        sorted_recs = sorted(records, key=lambda x: (x.year, MONTH_MAP.get(x.month, 1)))
        rates = []
        for i in range(1, len(sorted_recs)):
            prev = sorted_recs[i-1].visitors
            curr = sorted_recs[i].visitors
            if prev > 0:
                rates.append(((curr - prev) / prev) * 100)
        baseline = sum(rates) / len(rates) if rates else 0
        return round(((expected_visitors - sorted_recs[-1].visitors) / sorted_recs[-1].visitors) * 100, 1) if sorted_recs[-1].visitors > 0 else 0

    @staticmethod
    def _fallback_response(avg_v, avg_r, growth, confidence, destination, month, year):
        recommendations = RecommendationService.generate_recommendations(
            growth, avg_v, avg_r, month, destination
        )
        trend = [{'month': m, 'visitors': avg_v} for m in SHORT_MONTHS_LIST[:6]]

        PredictionService.save_prediction(destination, month, year, avg_v, avg_r, growth, confidence)

        return {
            'success': True,
            'prediction': {
                'expectedVisitors': avg_v,
                'expectedRevenue': avg_r,
                'growth': growth,
                'confidence': confidence
            },
            'recommendations': recommendations,
            'trend': trend
        }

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
