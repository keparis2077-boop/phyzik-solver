"""
Скрипт для создания тестовых аккаунтов с предзаполненной историей.
Запуск: python create_test_data.py
"""
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

DB_PATH = Path(__file__).parent / 'history.db'


def create_test_accounts():
    """Создаёт несколько аккаунтов с разными задачами."""
    
    with sqlite3.connect(DB_PATH) as conn:
        # Очищаем старую историю
        conn.execute("DELETE FROM history")
        
        # Создаём таблицу если нет
        conn.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                device_id TEXT NOT NULL,
                task_id TEXT NOT NULL,
                task_name TEXT NOT NULL,
                inputs TEXT NOT NULL,
                results TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        
        # Тестовые device_id (имитация разных устройств)
        accounts = {
            'user_alex': 'Alex (iPhone 14)',
            'user_maria': 'Maria (Samsung Galaxy)',
            'user_ivan': 'Ivan (Windows PC)',
            'user_anna': 'Anna (MacBook)',
        }
        
        # Задачи для добавления
        tasks = [
            {
                'device_id': 'user_alex',
                'task_id': 'kinematics',
                'task_name': 'Равноускоренное движение',
                'inputs': 'v0=10, a=2, t=5 | найти: v',
                'results': 'v=20.000 м/с',
                'hours_ago': 1
            },
            {
                'device_id': 'user_alex',
                'task_id': 'ohm',
                'task_name': 'Закон Ома',
                'inputs': 'U=12, R=6 | найти: I',
                'results': 'I=2.000 А',
                'hours_ago': 3
            },
            {
                'device_id': 'user_alex',
                'task_id': 'newton',
                'task_name': 'Второй закон Ньютона',
                'inputs': 'm=10, a=5 | найти: F',
                'results': 'F=50.000 Н',
                'hours_ago': 5
            },
            {
                'device_id': 'user_alex',
                'task_id': 'lens',
                'task_name': 'Формула тонкой линзы',
                'inputs': 'd=20, f=15 | найти: F',
                'results': 'F=8.57 см',
                'hours_ago': 8
            },
            {
                'device_id': 'user_alex',
                'task_id': 'energy',
                'task_name': 'Кинетическая энергия',
                'inputs': 'm=5, v=10 | найти: E',
                'results': 'E=250.000 Дж',
                'hours_ago': 12
            },
            {
                'device_id': 'user_maria',
                'task_id': 'heat',
                'task_name': 'Нагревание вещества',
                'inputs': 'c=4200, m=2, dt=50',
                'results': 'Q=420000.00 Дж',
                'hours_ago': 2
            },
            {
                'device_id': 'user_maria',
                'task_id': 'pressure',
                'task_name': 'Давление',
                'inputs': 'F=100, S=2',
                'results': 'p=50.00 Па',
                'hours_ago': 6
            },
            {
                'device_id': 'user_maria',
                'task_id': 'mixing_two_liquids',
                'task_name': 'Смешивание двух жидкостей',
                'inputs': 'c1=4200, m1=1, t1=80, c2=4200, m2=2, t2=20',
                'results': 't_eq=40.00 °C',
                'hours_ago': 10
            },
            {
                'device_id': 'user_maria',
                'task_id': 'freefall',
                'task_name': 'Свободное падение',
                'inputs': 't=3',
                'results': 'h=44.10 м',
                'hours_ago': 15
            },
            {
                'device_id': 'user_ivan',
                'task_id': 'ballistics',
                'task_name': 'Баллистика (угол к горизонту)',
                'inputs': 'v0=20, alpha=45',
                'results': 'L=40.82 м',
                'hours_ago': 1
            },
            {
                'device_id': 'user_ivan',
                'task_id': 'series',
                'task_name': 'Последовательное соединение',
                'inputs': 'R1=10, R2=15',
                'results': 'R=25.00 Ом',
                'hours_ago': 4
            },
            {
                'device_id': 'user_ivan',
                'task_id': 'density',
                'task_name': 'Плотность вещества',
                'inputs': 'm=500, V=0.5',
                'results': 'rho=1000.000 кг/м³',
                'hours_ago': 9
            },
            {
                'device_id': 'user_anna',
                'task_id': 'reflection',
                'task_name': 'Закон отражения света',
                'inputs': 'alpha=30',
                'results': 'beta=30°',
                'hours_ago': 2
            },
            {
                'device_id': 'user_anna',
                'task_id': 'optical_power',
                'task_name': 'Оптическая сила линзы',
                'inputs': 'F=50',
                'results': 'D=2.00 дптр',
                'hours_ago': 7
            },
            {
                'device_id': 'user_anna',
                'task_id': 'magnification',
                'task_name': 'Линейное увеличение линзы',
                'inputs': 'd=30, f=15',
                'results': 'Gamma=0.50',
                'hours_ago': 11
            },
            {
                'device_id': 'user_anna',
                'task_id': 'power',
                'task_name': 'Механическая мощность',
                'inputs': 'A=500, t=10',
                'results': 'N=50.00 Вт',
                'hours_ago': 14
            },
        ]
        
        # Добавляем записи
        for task in tasks:
            created_at = (datetime.now() - timedelta(hours=task['hours_ago'])).strftime('%d.%m.%Y %H:%M')
            conn.execute(
                "INSERT INTO history (device_id, task_id, task_name, inputs, results, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (task['device_id'], task['task_id'], task['task_name'], 
                 task['inputs'], task['results'], created_at)
            )
        
        conn.commit()
    
    print("✅ Тестовые аккаунты созданы!")
    print("\n📋 Аккаунты:")
    for device_id, description in accounts.items():
        count = len([t for t in tasks if t['device_id'] == device_id])
        print(f"  • {description} ({device_id}) — {count} задач")


if __name__ == "__main__":
    create_test_accounts()
