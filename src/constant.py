from enum import Enum
from faker import Faker

fake = Faker()

BASE_URL = "https://restful-booker.herokuapp.com"


class BookingData(Enum):
    FIRSTNAME = fake.first_name()
    LASTNAME = fake.last_name()
