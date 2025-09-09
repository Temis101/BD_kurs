import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def delete_all():
    """Удаление всех пользователей и ролей системы"""
    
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
        
        # Список пользователей для удаления
        users_to_delete = [
            "director",
            "department_head", 
            "brigade_leader",
            "cashier",
            "traveler",
            "admin"
        ]
        
        # Список ролей для удаления
        roles_to_delete = [
            "director_role",
            "department_head_role",
            "brigade_leader_role", 
            "cashier_role",
            "traveler_role",
            "admin_role"
        ]
        
        print("Начинаем удаление пользователей и ролей...")
        
        # Удаление пользователей
        print("\n=== Удаление пользователей ===")
        for username in users_to_delete:
            try:
                # Проверяем существование пользователя
                cursor.execute(f"SELECT User FROM mysql.user WHERE User = '{username}' AND Host = 'localhost'")
                existing_user = cursor.fetchone()
                
                if existing_user:
                    # Удаляем пользователя
                    cursor.execute(f"DROP USER '{username}'@'localhost'")
                    print(f"✓ Пользователь {username} удален")
                else:
                    print(f"- Пользователь {username} не найден")
                    
            except Error as e:
                print(f"✗ Ошибка при удалении пользователя {username}: {e}")
        
        # Удаление ролей
        print("\n=== Удаление ролей ===")
        for role_name in roles_to_delete:
            try:
                # Проверяем существование роли
                cursor.execute(f"SELECT User FROM mysql.user WHERE User = '{role_name}' AND Host = 'localhost'")
                existing_role = cursor.fetchone()
                
                if existing_role:
                    # Удаляем роль
                    cursor.execute(f"DROP ROLE '{role_name}'@'localhost'")
                    print(f"✓ Роль {role_name} удалена")
                else:
                    print(f"- Роль {role_name} не найдена")
                    
            except Error as e:
                print(f"✗ Ошибка при удалении роли {role_name}: {e}")
        
        # Применяем изменения
        cursor.execute("FLUSH PRIVILEGES")
        connection.commit()
        print("\n✅ Все пользователи и роли удалены успешно!")
        
    except Error as e:
        print(f"❌ Ошибка при удалении: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Соединение с MySQL закрыто")

if __name__ == "__main__":
    delete_all()
