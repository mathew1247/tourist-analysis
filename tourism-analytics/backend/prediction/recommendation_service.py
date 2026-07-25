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
    def generate_recommendations(growth, predicted_visitors, predicted_revenue, month_str, destination, category="Leisure"):
        month_short = SHORT_MONTHS.get(month_str, month_str[:3] if month_str else 'Jan')
        recs = []

        if growth > 15:
            recs.append(f"High growth ({growth}%): Expand hotel capacity & partner with local stay providers in {destination}")
            recs.append(f"Scale up digital marketing campaigns targeting {category} travelers")
            recs.append(f"Hire seasonal staff to manage expected influx in {destination}")
        elif growth > 5:
            recs.append(f"Moderate growth ({growth}%): Optimize transport connectivity and tour guide availability")
            recs.append(f"Promote local {category} attractions in {destination} via targeted ads")
        elif growth > 0:
            recs.append(f"Steady footfall ({growth}% growth): Offer early-bird booking discounts and experience bundles")
            recs.append(f"Partner with regional tourism boards to boost {destination} appeal")
        else:
            recs.append(f"Low growth ({growth}%): Launch promotional campaigns and off-season price cuts for {destination}")
            recs.append(f"Organize special cultural & {category} events to reignite visitor interest")

        if predicted_visitors > 12000:
            recs.append(f"High visitor volume ({predicted_visitors:,}): Increase hotel inventory & crowd management personnel")
        elif predicted_visitors > 8000:
            recs.append(f"Strong visitor volume ({predicted_visitors:,}): Pre-allocate transit and tour packages")

        if predicted_revenue > 250000:
            recs.append(f"High revenue forecast (₹{predicted_revenue:,.0f}): Increase marketing investment to capture premium segment")
        elif predicted_revenue > 150000:
            recs.append(f"Solid revenue forecast (₹{predicted_revenue:,.0f}): Introduce upselling packages and luxury tours")

        if month_short in PEAK_MONTHS:
            recs.append(f"Peak season ({month_short}): Add extra transport routes and certified guides for {destination}")
        elif month_short in OFF_MONTHS:
            recs.append(f"Monsoon/Off-season ({month_short}): Offer discounted wellness & indoor packages for {destination}")

        return list(dict.fromkeys(recs))[:6]
