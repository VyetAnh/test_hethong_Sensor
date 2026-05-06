import time
from firebase_config import get_sensor_data, update_pump_control
from weather import get_weather_data
from predict import predict_irrigation

print("AI Smart Irrigation Server Started")

while True:
    try:
        sensor_data = get_sensor_data()
        weather_data = get_weather_data()

        result = predict_irrigation(sensor_data, weather_data)

        update_pump_control(result)

        print("Prediction:", result)

    except Exception as e:
        print("Error:", e)

    time.sleep(30)
