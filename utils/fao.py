def get_kc(age_days):

    if age_days <= 20:
        return 0.60

    elif age_days <= 40:
        return 0.75

    elif age_days <= 80:
        return 1.05

    else:
        return 0.90

def calculate_fao_features(
    sensor_data,
    weather_data,
    plant_age_days
):

    kc = get_kc(plant_age_days)

    temp = sensor_data["temp_sensor_c"]
    humidity = sensor_data["humidity_sensor_pct"]
    lux = sensor_data["lux_bh1750"]

    et0 = (
        0.0023
        * (temp + 17.8)
        * (1 - humidity / 100)
        * (1 + lux / 50000)
    )

    etc = kc * et0

    water_need = etc * 0.007

    return {
        "kc": kc,
        "et0_mm_day": et0,
        "etc_mm_day": etc,
        "water_need_L_day": water_need
    }
