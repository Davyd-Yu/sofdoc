from src.dal.data_access import DataAccessORM
from src.bll.business_logic import BusinessLogic

if __name__ == "__main__":
    # Налаштування інверсії управління (IoC) / Контейнер залежностей
    # Ми передаємо реалізацію DAL в BLL
    dal_instance = DataAccessORM()
    bll_instance = BusinessLogic(dal=dal_instance)

    print("Починаємо зчитування файлу та міграцію даних у БД...")

    # Виклик процесу
    saved_count = bll_instance.process_and_save_data("insurance_data.csv")

    print(f"Успішно збережено {saved_count} валідних записів у базу даних 'insurance.db'.")