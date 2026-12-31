from inference.inference_functions import gather_match_features
import joblib 

scaler = joblib.load("models/scaler_2000.joblib")
lr_model = joblib.load("models/logistic_regression_worldcup_model.joblib")

features = gather_match_features("Algeria", "Ghana", "2022-01-05", "Friendly", "Qatar")
scaled_features = scaler.transform(features)

prediction = lr_model.predict(scaled_features) 
probabilities = lr_model.predict_proba(scaled_features)

class_names = {
    0: "away_win",
    1: "draw",
    2: "home_win"
}

prediction_label = class_names[prediction[0]] 
print("start") 
print(features.T) 




