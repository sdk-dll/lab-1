import time
import random

# --- КОНФИГУРАЦИЯ "ВЗЛОМА" ---
TARGET_SYSTEM = "LMS_MODULE_TESTING_v4.2"
SUBJECT = "Поддержка и тестирование программных модулей (СПО)"
DB_NODE = "secure.edu.server.local"

def slow_print(text, delay=0.03):
    """Имитация печати текста"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def hack_sequence():
    print(f"--- [INITIALIZING HACK FOR {TARGET_SYSTEM}] ---")
    slow_print(f"[*] Подключение к узлу: {DB_NODE}...")
    time.sleep(1)
    print("[+] Соединение установлено. Статус: 200 OK")
    
    slow_print("[*] Обход фаервола (WAF)... [██████████] 100%")
    
    # Имитация подбора пароля
    print("[*] Перебор хэшей БД ответов...")
    for i in range(5):
        print(f"    > Hash attempt {1000+i*55}: {hex(random.getrandbits(32))}")
        time.sleep(0.3)
    
    print("[+] БД взломана. Доступ к таблице 'Module_QA_Final' получен.")
    print("-" * 40)
    slow_print(f"[>] ЗАГРУЗКА ОТВЕТОВ ПО: {SUBJECT}", 0.05)
    print("-" * 40)

    # Имитация найденных ответов
    answers = [
        "Q1: Тип тестирования, проверяющий взаимодействие модулей -> A: Интеграционное",
        "Q2: Документ, описывающий сценарии -> A: Тест-кейс (Test Case)",
        "Q3: Статический анализ кода без запуска -> A: Инспекция/Ревью",
        "Q4: Ошибка в ПО -> A: Баг/Дефект",
        "Q5: Инструмент для автоматизации UI -> A: Selenium"
    ]
    
    for ans in answers:
        time.sleep(0.5)
        print(f"[FOUND] {ans}")
    
    print("-" * 40)
    slow_print("[*] Очистка логов сервера... [██████████] 100%")
    slow_print("[+] Операция завершена. Выход.")

# --- ЗАПУСК ---
if __name__ == "__main__":
    hack_sequence()
