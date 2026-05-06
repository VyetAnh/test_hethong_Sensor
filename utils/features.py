def build_feature_vector(
    sensor_data,
    weather_data,
    fao_data,
    plant_age_days
):

    return {

        "hour": 12,

        "plant_age_days": plant_age_days,

        "temp_sensor_c": sensor_data["temp_sensor_c"],

        "humidity_sensor_pct":
            sensor_data["humidity_sensor_pct"],

        "pressure_hpa":
            sensor_data["pressure_hpa"],

        "lux_bh1750":
            sensor_data["lux_bh1750"],

        "soil_sensor_pct":
            sensor_data["soil_sensor_pct"],

        "soil_sensor_prev_pct":
            sensor_data["soil_sensor_pct"],

        "soil_delta": 0,

        "soil_rolling_mean":
            sensor_data["soil_sensor_pct"],

        "water_deficit":
            65 - sensor_data["soil_sensor_pct"],

        "rain_1h_mm":
            weather_data["rain_1h_mm"],

        "rain_3h_mm":
            weather_data["rain_3h_mm"],

        "rain_6h_mm":
            weather_data["rain_6h_mm"],

        "rain_12h_mm":
            weather_data["rain_12h_mm"],

        "forecast_temp_1h_c":
            weather_data["forecast_temp_1h_c"],

        "forecast_temp_3h_c":
            weather_data["forecast_temp_3h_c"],

        "forecast_temp_6h_c":
            weather_data["forecast_temp_6h_c"],

        "forecast_temp_12h_c":
            weather_data["forecast_temp_12h_c"],

        "kc":
            fao_data["kc"],

        "et0_mm_day":
            fao_data["et0_mm_day"],

        "etc_mm_day":
            fao_data["etc_mm_day"],

        "water_need_L_day":
            fao_data["water_need_L_day"]
    }
