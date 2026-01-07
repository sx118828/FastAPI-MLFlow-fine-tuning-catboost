# main.py
from fastapi import FastAPI
import logging
from .models import InputData #User, Feedback
import json

#from typing import Optional

import joblib
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

# загрузка обученной модели
model = joblib.load("C:\\Users\\sergey\\PythonProject\\fast_ml\\app\\model.pkl") # загрузите обученную модель

# функция для заполнения пропущенного значения deposit_type
def fill_deposit_type(data: InputData) -> InputData:
    if data.deposit_type is None:
        data.deposit_type = 'Refundable' # заполните значением `'Refundable'`
    return data

# функция для генерации нового признака total_stays_nights
def generate_total_stays_nights(data: InputData) -> dict:
    total_stays_nights = data.stays_in_weekend_nights + data.stays_in_week_nights # посчитайте значение total_stays_nights
    return total_stays_nights

# эндпоинт для получения предсказаний
@app.post('/predict')
def predict(data: InputData):

    # проверка и заполнение deposit_type
    data = fill_deposit_type(data) # примените функцию fill_deposit_type к входным данным

    # генерация нового признака total_stays_nights
    total_stays_nights = generate_total_stays_nights(data) # запишите результат применения функции generate_total_stays_nights к данным

    # подготовка данных для модели
    # преобразуем данные в формат, подходящий для модели (например, список или numpy-массив)
    # здесь предполагается, что модель ожидает на вход список значений в определённом порядке
    input_array = np.array([[
        data.hotel, data.stays_in_weekend_nights, data.stays_in_week_nights,
        data.adults, data.children, data.babies, data.meal, data.market_segment,
        data.distribution_channel, data.is_repeated_guest,
        data.previous_cancellations, data.previous_bookings_not_canceled,
        data.booking_changes, data.deposit_type, data.days_in_waiting_list,
        data.customer_type, total_stays_nights
    ]])

    # получение предсказаний от модели
    prediction = model.predict(input_array) # примените метод predict модели к массиву input_array
        
    # возврат результата
    if prediction.tolist() == 1:
        result = "the customer is canceled the booking"
    else:
        result = "the customer NOT is canceled the booking"
    return {
        "prediction": result,  # преобразуем numpy-массив в список
    }

# Фейковая база данных
#fake_db = [
    #{"name": "vasya", "message": "Хороший сервис!"},
    #{"name": "katya", "message": "Мне все понравилось"}
#]


# route 1
#@app.get("/")
#async def read_root():
    #return {"message": "Привет, Мир!"}

# route 2
#@app.get("/custom")
#async def read_custom_message():
    #logger.info("Обработка get-запроса к корневой конечной точке 'custom'")
    #return {"message": "Это новый путь!"}

# route 3
#@app.post("/user")
#async def if_age_user(user: User):
    #logger.info("Обработка post-запроса к корневой конечной точке 'user'")
    #return {
        #"name": user.name,
        #"age": user.age,
        #"is_adult": user.age >= 18}

# route 4
#@app.get('/get_feedback')
#async def get_all_feedback():
    #return fake_db
 
# route 5
#@app.post("/add_feedback")
#async def add_feedback_message(feedback: Feedback):
    #logger.info("Обработка post-запроса к корневой конечной точке 'add_feedback'")
    #fake_db.append({"name": feedback.name, "message": feedback.message})
    #logger.info("Feedback успешно добавлен в базу данных")
    #return fake_db

# route 6
#fdb=[]
#@app.post("/feedback")
#async def add_feedback(feedback: Feedback, is_premium: bool = False):
    #fdb.append({"name": feedback.name, "message": feedback.message,"email": feedback.contact.email, "phone": feedback.contact.phone, "is_premium": is_premium})
    #if is_premium:
        #return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён. Ваш отзыв будет рассмотрен в пририотетном порядке"}

    #return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
