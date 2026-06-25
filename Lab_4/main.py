import json
from data_reader import DatasetReader
from strategies import ConsoleStrategy, FileStrategy, RedisStrategy, KafkaStrategy, IOutputStrategy

class DataProcessor:
    def __init__(self, strategy: IOutputStrategy):
        self._strategy = strategy

    def process(self, data: list):
        if not data:
            print("Немає даних для обробки.")
            return
        self._strategy.export(data)

def load_config(config_file: str = "config.json") -> dict:
    with open(config_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def get_strategy(choice: str, config: dict) -> IOutputStrategy:
    """Вибір стратегії на основі вводу користувача"""
    if choice == "1":
        return ConsoleStrategy()
    elif choice == "2":
        return FileStrategy(config.get("file_output_path", "output_data.txt"))
    elif choice == "3":
        rc = config["redis_config"]
        return RedisStrategy(rc["host"], rc["port"], rc["db"])
    elif choice == "4":
        kc = config["kafka_config"]
        return KafkaStrategy(kc["bootstrap_servers"], kc["topic"])
    else:
        print("Невідомий вибір! Використовуємо стратегію за замовчуванням (Консоль).")
        return ConsoleStrategy()

if __name__ == "__main__":
    config = load_config()
    
    print("\nОберіть, куди відправити дані датасету Police Incidents:")
    print("1 - Вивести в консоль")
    print("2 - Зберегти у файл (.txt)")
    print("3 - Відправити у Redis")
    print("4 - Відправити у Kafka")
    
    user_choice = input("Ваш вибір (1-4): ").strip()
    
    print("\nЗчитування даних...")
    reader = DatasetReader(config["dataset_path"])
    raw_data = reader.read_data(limit=10) # Читаємо перші 10 рядків
    
    strategy = get_strategy(user_choice, config)
    processor = DataProcessor(strategy)
    
    processor.process(raw_data)