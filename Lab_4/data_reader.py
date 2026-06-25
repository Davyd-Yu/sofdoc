import csv

class DatasetReader:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def read_data(self, limit: int = 5) -> list:
        data = []
        try:
            with open(self.filepath, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for i, row in enumerate(reader):
                    if i >= limit:
                        break
                    data.append(row)
        except FileNotFoundError:
            print(f"Помилка: Файл {self.filepath} не знайдено.")
        return data