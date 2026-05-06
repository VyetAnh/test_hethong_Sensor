import firebase_admin

from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("firebase_key.json")

firebase_admin.initialize_app(cred, {
    "databaseURL": "YOUR_FIREBASE_DATABASE_URL"
})

def get_sensor_data():

    ref = db.reference("sensor_data")

    return ref.get()

def update_pump_control(result):

    ref = db.reference("pump_control")

    ref.set(result)
