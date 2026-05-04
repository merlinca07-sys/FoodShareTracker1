import pandas as pd
from geopy.distance import geodesic

def recommend_donations(donor_df, ngo_df):
    results = []

    for _, ngo in ngo_df.iterrows():
        best_match = None
        best_score = float('inf')

        for _, donor in donor_df.iterrows():
            dist = geodesic(
                (ngo['location_lat'], ngo['location_lon']),
                (donor['location_lat'], donor['location_lon'])
            ).km

            type_penalty = 0 if ngo['required_food_type'] == donor['food_type'] else 10
            urgency_weight = 1 if ngo['urgency_level'] == "High" else 0.5

            score = dist * urgency_weight + type_penalty

            if score < best_score:
                best_score = score
                best_match = donor

        results.append({
            "ngo": ngo['ngo_name'],
            "matched_donor": best_match['donor_type'],
            "food_type": best_match['food_type'],
            "score": round(best_score, 2)
        })

    return pd.DataFrame(results)