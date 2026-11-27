"""
Создаёт демо-пользователей с историей решений.
Запуск: python create_demo_users.py
"""
from models import init_db, register_user, save_solution, add_xp, add_coins

def create_demo_users():
    """Создаёт демо-пользователей с предзаполненной историей."""
    init_db()
    
    # Демо-пользователи
    users = [
        {'username': 'alex', 'email': 'alex@example.com', 'password': '123'},
        {'username': 'maria', 'email': 'maria@example.com', 'password': '123'},
        {'username': 'ivan', 'email': 'ivan@example.com', 'password': '123'},
        {'username': 'anna', 'email': 'anna@example.com', 'password': '123'},
    ]
    
    # Создаём пользователей
    user_ids = {}
    for user_data in users:
        success, error = register_user(
            user_data['username'],
            user_data['email'],
            user_data['password']
        )
        if success:
            print(f"✅ Создан пользователь: {user_data['username']}")
        else:
            print(f"⚠️  {user_data['username']} уже существует")
    
    # Получаем user_id
    from models import login_user
    for user_data in users:
        user = login_user(user_data['username'], user_data['password'])
        if user:
            user_ids[user_data['username']] = user['id']
    
    # Задачи для каждого пользователя
    tasks = {
        'alex': [
            {'task_id': 'kinematics', 'task_name': 'Равноускоренное движение', 'inputs': 'v0=10, a=2, t=5 | найти: v', 'results': 'v=20.000 м/с'},
            {'task_id': 'ohm', 'task_name': 'Закон Ома', 'inputs': 'U=12, R=6 | найти: I', 'results': 'I=2.000 А'},
            {'task_id': 'newton', 'task_name': 'Второй закон Ньютона', 'inputs': 'm=10, a=5 | найти: F', 'results': 'F=50.000 Н'},
            {'task_id': 'lens', 'task_name': 'Формула тонкой линзы', 'inputs': 'd=20, f=15 | найти: F', 'results': 'F=8.57 см'},
            {'task_id': 'energy', 'task_name': 'Кинетическая энергия', 'inputs': 'm=5, v=10 | найти: E', 'results': 'E=250.000 Дж'},
        ],
        'maria': [
            {'task_id': 'heat', 'task_name': 'Нагревание вещества', 'inputs': 'c=4200, m=2, dt=50', 'results': 'Q=420000.00 Дж'},
            {'task_id': 'pressure', 'task_name': 'Давление', 'inputs': 'F=100, S=2', 'results': 'p=50.00 Па'},
            {'task_id': 'mixing_two_liquids', 'task_name': 'Смешивание двух жидкостей', 'inputs': 'c1=4200, m1=1, t1=80, c2=4200, m2=2, t2=20', 'results': 't_eq=40.00 °C'},
            {'task_id': 'freefall', 'task_name': 'Свободное падение', 'inputs': 't=3', 'results': 'h=44.10 м'},
        ],
        'ivan': [
            {'task_id': 'ballistics', 'task_name': 'Баллистика', 'inputs': 'v0=20, alpha=45', 'results': 'L=40.82 м'},
            {'task_id': 'series', 'task_name': 'Последовательное соединение', 'inputs': 'R1=10, R2=15', 'results': 'R=25.00 Ом'},
            {'task_id': 'density', 'task_name': 'Плотность вещества', 'inputs': 'm=500, V=0.5', 'results': 'rho=1000.000 кг/м³'},
        ],
        'anna': [
            {'task_id': 'reflection', 'task_name': 'Закон отражения света', 'inputs': 'alpha=30', 'results': 'beta=30°'},
            {'task_id': 'optical_power', 'task_name': 'Оптическая сила линзы', 'inputs': 'F=50', 'results': 'D=2.00 дптр'},
            {'task_id': 'magnification', 'task_name': 'Линейное увеличение', 'inputs': 'd=30, f=15', 'results': 'Gamma=0.50'},
            {'task_id': 'power', 'task_name': 'Механическая мощность', 'inputs': 'A=500, t=10', 'results': 'N=50.00 Вт'},
        ],
    }
    
    # Добавляем историю
    for username, user_tasks in tasks.items():
        user_id = user_ids.get(username)
        if not user_id:
            continue
        
        for task_data in user_tasks:
            save_solution(
                user_id,
                task_data['task_id'],
                task_data['task_name'],
                task_data['inputs'],
                task_data['results']
            )
        
        # Добавляем XP и монеты
        add_xp(user_id, len(user_tasks) * 10)
        add_coins(user_id, len(user_tasks) * 5)
        
        print(f"📊 {username}: {len(user_tasks)} задач, XP={len(user_tasks)*10}, coins={len(user_tasks)*5}")
    
    print("\n✅ Демо-пользователи созданы!")
    print("\n🔑 Данные для входа:")
    for user_data in users:
        print(f"  Логин: {user_data['username']}, Пароль: 123")


if __name__ == "__main__":
    create_demo_users()
