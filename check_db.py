from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.dal.models import InsurancePolicyModel

# Підключаємося до нашої бази даних
engine = create_engine("sqlite:///insurance.db")
Session = sessionmaker(bind=engine)
session = Session()

# Отримуємо загальну кількість рядків
count = session.query(InsurancePolicyModel).count()
print(f"Загальна кількість записів у базі даних: {count}")

# Виводимо перші 10 записів для перевірки
print("\nПерші 10 записів у таблиці:")
policies = session.query(InsurancePolicyModel).limit(10).all()

for p in policies:
    print(f"ID: {p.id} | Клієнт: {p.client_name} | Вік: {p.age} | Країна: {p.country} | Здоров'я: {p.health_status} | Ціна: {p.base_price}")

session.close()
