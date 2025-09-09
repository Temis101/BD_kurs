import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def create_users():
    """Создание пользователей системы с прямыми правами доступа"""
    
    # Параметры подключения к MySQL из конфигурации
    host = DB_CONFIG['host']
    user = DB_CONFIG['user']
    password = DB_CONFIG['password']
    
    try:
        # Подключение к MySQL серверу
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password
        )
        
        cursor = connection.cursor()
        
        # Переключаемся на нашу базу данных
        cursor.execute("USE railway_station")
        
        print("Создание пользователей системы...")
        
        # Определение пользователей с их правами доступа
        users = {
            "director": {
                "password": "director123",
                "description": "Директор ЖД - полный доступ ко всем данным",
                "permissions": [
                    "SELECT", "INSERT", "UPDATE", "DELETE", "CREATE", "DROP", 
                    "ALTER", "INDEX", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            },
            "department_head": {
                "password": "dept123",
                "description": "Начальник отдела - доступ к данным своего отдела",
                "permissions": [
                    "SELECT", "INSERT", "UPDATE", "DELETE", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            },
            "brigade_leader": {
                "password": "brigade123",
                "description": "Начальник бригады - доступ к данным бригады",
                "permissions": [
                    "SELECT", "INSERT", "UPDATE", "DELETE", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            },
            "cashier": {
                "password": "cashier123",
                "description": "Кассир - работа с билетами и пассажирами",
                "permissions": [
                    "SELECT", "INSERT", "UPDATE", "DELETE", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            },
            "traveler": {
                "password": "traveler123",
                "description": "Путешественник - только просмотр расписания и покупка билетов",
                "permissions": [
                    "SELECT", "INSERT", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            },
            "admin": {
                "password": "admin123",
                "description": "Администратор БД - полный доступ к управлению БД",
                "permissions": [
                    "SELECT", "INSERT", "UPDATE", "DELETE", "CREATE", "DROP", 
                    "ALTER", "INDEX", "EXECUTE", "CREATE VIEW", "SHOW VIEW"
                ]
            }
        }
        
        # Создание пользователей
        print("\n=== Создание пользователей ===")
        for username, user_info in users.items():
            try:
                # Удаляем пользователя если существует
                cursor.execute(f"DROP USER IF EXISTS '{username}'@'localhost'")
                
                # Создаем пользователя
                cursor.execute(f"CREATE USER '{username}'@'localhost' IDENTIFIED BY '{user_info['password']}'")
                
                # Предоставляем права на базу данных
                permissions = ", ".join(user_info['permissions'])
                cursor.execute(f"GRANT {permissions} ON railway_station.* TO '{username}'@'localhost'")
                
                # Для admin пользователя даем дополнительные глобальные права
                if username == "admin":
                    try:
                        cursor.execute(f"GRANT CREATE USER, GRANT OPTION ON *.* TO '{username}'@'localhost'")
                        print(f"✓ Глобальные права предоставлены пользователю {username}")
                    except Error as e:
                        print(f"⚠ Предупреждение: не удалось предоставить глобальные права {username}: {e}")
                
                print(f"✓ Пользователь {username} создан: {user_info['description']}")
                print(f"  Права: {permissions}")
                
            except Error as e:
                print(f"✗ Ошибка при создании пользователя {username}: {e}")
        
        # Применяем изменения
        cursor.execute("FLUSH PRIVILEGES")
        connection.commit()
        print("\n✅ Все пользователи созданы успешно!")
        
        # Выводим информацию о созданных пользователях
        print("\n=== Созданные пользователи ===")
        for username, user_info in users.items():
            print(f"• {username} ({user_info['password']}): {user_info['description']}")
            print(f"  Права: {', '.join(user_info['permissions'])}")
        
    except Error as e:
        print(f"❌ Ошибка при создании пользователей: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Соединение с MySQL закрыто")

if __name__ == "__main__":
    create_users()
