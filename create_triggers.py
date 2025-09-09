import pymysql
import pymysql.cursors
from config import DB_CONFIG

def create_triggers():
    """Создание триггеров для проверки данных"""
    
    # Параметры подключения из конфигурации
    host = DB_CONFIG['host']
    user = DB_CONFIG['user']
    password = DB_CONFIG['password']
    
    try:
        conn = pymysql.connect(
            host=host,
            user=user,
            password=password,
            db=DB_CONFIG['database'],
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
        
        with conn.cursor() as cursor:
            print("Создание триггеров...")
            
            # 1. Триггер проверки возраста локомотива
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_locomotive_age
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_locomotive_age
            BEFORE INSERT ON Locomotives
            FOR EACH ROW
            BEGIN
                IF NEW.yearManufactured > YEAR(CURDATE()) THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Год производства не может быть больше текущего года';
                END IF;
            END
            """)
            print("Триггер check_locomotive_age создан")
            
            # 2. Триггер проверки цены билета
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_ticket_price
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_ticket_price
            BEFORE INSERT ON Tickets
            FOR EACH ROW
            BEGIN
                IF NEW.price <= 0 THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Цена билета должна быть больше 0';
                END IF;
            END
            """)
            print("Триггер check_ticket_price создан")
            
            # 3. Триггер проверки даты покупки билета
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_ticket_purchase_date
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_ticket_purchase_date
            BEFORE INSERT ON Tickets
            FOR EACH ROW
            BEGIN
                IF NEW.purchaseDate > NOW() THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Дата покупки не может быть в будущем';
                END IF;
            END
            """)
            print("Триггер check_ticket_purchase_date создан")
            
            # 4. Триггер проверки веса багажа
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_baggage_weight
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_baggage_weight
            BEFORE INSERT ON Baggage
            FOR EACH ROW
            BEGIN
                IF NEW.weight <= 0 OR NEW.weight > 100 THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Вес багажа должен быть от 1 до 100 кг';
                END IF;
            END
            """)
            print("Триггер check_baggage_weight создан")
            
            # 5. Триггер проверки даты поездки
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_trip_date
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_trip_date
            BEFORE INSERT ON Trips
            FOR EACH ROW
            BEGIN
                IF NEW.tripDate < CURDATE() THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Дата поездки не может быть в прошлом';
                END IF;
            END
            """)
            print("Триггер check_trip_date создан")
            
            # 6. Триггер проверки стоимости обслуживания
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_maintenance_cost
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_maintenance_cost
            BEFORE INSERT ON MaintenanceRecords
            FOR EACH ROW
            BEGIN
                IF NEW.cost <= 0 THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Стоимость обслуживания должна быть больше 0';
                END IF;
            END
            """)
            print("Триггер check_maintenance_cost создан")
            
            # 7. Триггер проверки номера телефона
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_phone_number
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_phone_number
            BEFORE INSERT ON Passengers
            FOR EACH ROW
            BEGIN
                IF NEW.phoneNumber IS NOT NULL AND NEW.phoneNumber NOT REGEXP '^\\+7[0-9]{10}$' THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Номер телефона должен быть в формате +7XXXXXXXXXX';
                END IF;
            END
            """)
            print("Триггер check_phone_number создан")
            
            # 8. Триггер проверки даты обслуживания
            cursor.execute("""
            DROP TRIGGER IF EXISTS check_maintenance_date
            """)
            
            cursor.execute("""
            CREATE TRIGGER check_maintenance_date
            BEFORE INSERT ON MaintenanceRecords
            FOR EACH ROW
            BEGIN
                IF NEW.maintenanceDate > CURDATE() THEN
                    SIGNAL SQLSTATE '45000' 
                    SET MESSAGE_TEXT = 'Дата обслуживания не может быть в будущем';
                END IF;
            END
            """)
            print("Триггер check_maintenance_date создан")
            
            conn.commit()
            print("Все триггеры созданы успешно!")
            
    except Exception as e:
        print(f"Ошибка при создании триггеров: {e}")
    finally:
        if 'conn' in locals() and conn.open:
            conn.close()

if __name__ == "__main__":
    create_triggers()