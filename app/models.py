# models.py
# from pydantic import BaseModel, field_validator, Field, EmailStr
from pydantic import BaseModel

#class User(BaseModel):
    #name: str
    #age: int

#class Contact(BaseModel):
    #email: EmailStr
    #phone: str = Field(default=None, pattern=r"^0*\d{7,15}$", description="только цифры от 7 до 15 символов")

#class Feedback(BaseModel):
    #name: str = Field(min_length=2, max_length=50, description="Длина имени должна быть от 2 до 50 символов")
    #message: str = Field(min_length=10, max_length=500, escription="Длина текста отзыва должна быть от 10 до 500 символов")
    #contact: Contact

    #@field_validator('message', mode='before')
    #def chek_dirt(cls, message):
        #dirt_list = ["редиск", "бяк", "козявк"]
        #for word in dirt_list:
            #if word in message.lower():
                #raise ValueError("не ругайся")
        #return message

# модель для входных данных
class InputData(BaseModel):
    hotel: str
    stays_in_weekend_nights: int
    stays_in_week_nights: int 
    adults: int 
    children: int 
    babies: int 
    meal: str
    market_segment: str 
    distribution_channel: str 
    is_repeated_guest: int
    previous_cancellations: int 
    previous_bookings_not_canceled: int
    booking_changes: int 
    deposit_type: str ##Optional[str] = None # поле может быть пропущено
    days_in_waiting_list: int
    customer_type: str
