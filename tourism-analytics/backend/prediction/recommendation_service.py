PEAK_MONTHS = {'Nov', 'Dec', 'Jan', 'Feb', 'Mar'}
OFF_MONTHS = {'May', 'Jun', 'Jul', 'Aug', 'Sep'}
SHORT_MONTHS = {'Jan': 'Jan', 'Feb': 'Feb', 'Mar': 'Mar', 'Apr': 'Apr',
                'May': 'May', 'Jun': 'Jun', 'Jul': 'Jul', 'Aug': 'Aug',
                'Sep': 'Sep', 'Oct': 'Oct', 'Nov': 'Nov', 'Dec': 'Dec',
                'January': 'Jan', 'February': 'Feb', 'March': 'Mar',
                'April': 'Apr', 'May': 'May', 'June': 'Jun',
                'July': 'Jul', 'August': 'Aug', 'September': 'Sep',
                'October': 'Oct', 'November': 'Nov', 'December': 'Dec'}

class RecommendationService:

    @staticmethod
    def generate_recommendations(growth, predicted_visitors, predicted_revenue, month_str, destination):
        month_short = SHORT_MONTHS.get(month_str, month_str[:3])
        recs = []

        if growth > 15:
            recs.append(f"Increase hotel inventory and partnerships in {destination}")
            recs.append(f"Schedule additional tour guides for projected {growth}% surge")
            recs.append(f"Launch premium travel packages to maximize revenue")
        elif growth > 5:
            recs.append(f"Expand transport services to {destination}")
            recs.append(f"Promote {destination} through social media campaigns")
            recs.append(f"Prepare for moderate peak season with extra staffing")
        elif growth > 0:
            recs.append(f"Offer early-bird discounts to maintain steady flow")
            recs.append(f"Bundle accommodation with local experiences")
            recs.append(f"Run targeted ads for weekend getaways to {destination}")
        else:
            recs.append(f"Launch discount campaign to attract off-season visitors")
            recs.append(f"Collaborate with influencers to boost {destination} visibility")
            recs.append(f"Introduce monsoon specials and indoor packages")

        if month_short in PEAK_MONTHS:
            recs.append(f"Prepare for peak tourist season in {destination}")
            recs.append(f"Ensure sufficient inventory and staffing levels")

        if month_short in OFF_MONTHS:
            recs.append(f"Create off-season adventure packages for {destination}")

        if predicted_visitors > 15000:
            recs.append(f"Increase marketing budget by 10% to capture demand")

        if predicted_revenue > 2000000:
            recs.append(f"Develop VIP experiences to increase per-visitor spend")

        return recs[:6]

    @staticmethod
    def peak_season(month_str):
        m = SHORT_MONTHS.get(month_str, month_str[:3])
        return m in PEAK_MONTHS

    @staticmethod
    def off_season(month_str):
        m = SHORT_MONTHS.get(month_str, month_str[:3])
        return m in OFF_MONTHS

    @staticmethod
    def budget_suggestion(growth):
        if growth > 15:
            return 'Increase marketing budget by 10%'
        elif growth > 5:
            return 'Maintain current marketing budget'
        elif growth > 0:
            return 'Reduce marketing budget by 5%'
        else:
            return 'Increase marketing budget by 10% for promotions'
