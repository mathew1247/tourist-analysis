from models.tourism_record import TourismRecord

class PredictionService:

    @staticmethod
    def predict():
        records = TourismRecord.query.all()
        count = len(records)

        if count == 0:
            return {
                'expectedVisitors': 0,
                'expectedRevenue': 0,
                'growth': 0,
                'recommendation': 'No data available for prediction.'
            }

        avg_visitors = sum(r.visitors for r in records) / count
        avg_revenue = sum(r.revenue for r in records) / count

        growth = 0
        if count >= 2:
            sorted_rec = sorted(records, key=lambda x: (x.year, x.month))
            rates = []
            for i in range(1, len(sorted_rec)):
                prev_v = sorted_rec[i-1].visitors
                curr_v = sorted_rec[i].visitors
                if prev_v > 0:
                    rates.append(((curr_v - prev_v) / prev_v) * 100)
            if rates:
                growth = sum(rates) / len(rates)

        expected_visitors = int(avg_visitors * (1 + growth / 100))
        expected_revenue = round(avg_revenue * (1 + growth / 100), 2)

        if growth > 10:
            recommendation = f"Increase marketing for peak season. Projected growth of {round(growth, 1)}%."
        elif growth > 0:
            recommendation = f"Steady growth of {round(growth, 1)}% expected. Maintain current strategy."
        else:
            recommendation = "Consider promotions to boost off-season traffic."

        return {
            'expectedVisitors': expected_visitors,
            'expectedRevenue': expected_revenue,
            'growth': round(growth, 1),
            'recommendation': recommendation
        }
