from models.tourist_record import TouristRecord

class AnalyticsService:

    @staticmethod
    def calculate_analytics():
        records = TouristRecord.query.all()
        count = len(records)

        if count == 0:
            return {
                'totalVisitors': 0,
                'totalRevenue': 0,
                'averageVisitors': 0,
                'averageRevenue': 0,
                'highestRevenueMonth': None,
                'lowestRevenueMonth': None,
                'topDestination': None,
                'growthPercentage': 0
            }

        total_visitors = sum(r.visitors for r in records)
        total_revenue = sum(r.revenue for r in records)
        avg_visitors = round(total_visitors / count, 1)
        avg_revenue = round(total_revenue / count, 2)

        highest = max(records, key=lambda r: r.revenue)
        lowest = min(records, key=lambda r: r.revenue)

        dest_revenue = {}
        for r in records:
            dest_revenue[r.destination] = dest_revenue.get(r.destination, 0) + r.revenue
        top_dest = max(dest_revenue, key=dest_revenue.get) if dest_revenue else None

        growth = 0
        if count >= 2:
            sorted_rec = sorted(records, key=lambda x: (x.year, x.month))
            last = sorted_rec[-1]
            prev = sorted_rec[-2]
            if prev.visitors > 0:
                growth = round(((last.visitors - prev.visitors) / prev.visitors) * 100, 1)

        return {
            'totalVisitors': total_visitors,
            'totalRevenue': total_revenue,
            'averageVisitors': avg_visitors,
            'averageRevenue': avg_revenue,
            'highestRevenueMonth': f"{highest.month} {highest.year}",
            'lowestRevenueMonth': f"{lowest.month} {lowest.year}",
            'topDestination': top_dest,
            'growthPercentage': growth
        }
