import pickle
import json
import pandas as pd

from utils.fao import calculate_fao_features
from utils.features import build_feature_vector

with open("config.json") as f:
    CONFIG = json.load(f)

with open("models/random_forest_classifier.pkl", "rb") as f:
    clf = pickle.load(f)

with open("models/random_forest_duration.pkl", "rb") as f:
    reg_duration = pickle.load(f)

with open("models/random_forest_volume.pkl", "rb") as f:
    reg_volume = pickle.load(f)

def predict_irrigation(sensor_data, weather_data):

    plant_age_days = CONFIG["plant_age_days"]

    fao_data = calculate_fao_features(
        sensor_data,
        weather_data,
        plant_age_days
    )

    features = build_feature_vector(
        sensor_data,
        weather_data,
        fao_data,
        plant_age_days
    )

    X = pd.DataFrame([features])

    pump_on = int(clf.predict(X)[0])

    duration = float(reg_duration.predict(X)[0])

    volume = float(reg_volume.predict(X)[0])

    return {
        "pump_on": pump_on,
        "duration_s": round(duration, 2),
        "volume_L": round(volume, 3)
    }
