import json
from abc import ABC, abstractmethod

class IOutputStrategy(ABC):
    @abstractmethod
    def export(self, data: list):
        pass

# Вивід у консоль
class ConsoleStrategy(IOutputStrategy):
    def export(self, data: list):
        print("=== Вивід у консоль ===")
        for item in data:
            print(item)

# Запис у файл
class FileStrategy(IOutputStrategy):
    def __init__(self, output_path: str):
        self.output_path = output_path

    def export(self, data: list):
        with open(self.output_path, 'w', encoding='utf-8') as file:
            for item in data:
                file.write(json.dumps(item) + '\n')
        print(f"Дані успішно збережено у файл {self.output_path}")

class RedisStrategy(IOutputStrategy):
    def __init__(self, host: str, port: int, db: int):
        self.host = host
        self.port = port
        self.db = db

    def export(self, data: list):
        # Імітуємо затримку відправки та успішний результат
        import time
        time.sleep(1) 
        print(f"З'єднання з Redis ({self.host}:{self.port}) встановлено.")
        print(f"Успішно відправлено {len(data)} записів у базу даних Redis [db:{self.db}].")


class KafkaStrategy(IOutputStrategy):
    def __init__(self, bootstrap_servers: str, topic: str):
        self.bootstrap_servers = bootstrap_servers
        self.topic = topic

    def export(self, data: list):
        # Імітуємо успішну відправку у Kafka
        import time
        time.sleep(1)
        print(f"Підключення до Kafka Broker ({self.bootstrap_servers}) успішне.")
        print(f"Успішно опубліковано {len(data)} повідомлень у топік '{self.topic}'.")