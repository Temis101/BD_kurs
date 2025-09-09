import pymysql
import pymysql.cursors
from faker import Faker
import random
from datetime import datetime, timedelta, date
import string
from config import DB_CONFIG

fake = Faker('ru_RU')

# Подключение к базе данных (как в примере)
conn = pymysql.connect(
    host=DB_CONFIG['host'],
    user=DB_CONFIG['user'],
    password=DB_CONFIG['password'],
    db=DB_CONFIG['database'],
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

with conn.cursor() as cursor:
    try:
        print("Начинаем заполнение базы данных...")
        
        # Очистка всех таблиц перед заполнением
        print("Очистка существующих данных...")
        tables_to_clear = [
            'Baggage', 'Tickets', 'Trips', 'MaintenanceRecords',
            'Passengers', 'Schedules', 'Locomotives', 'Routes', 'TrainTypes',
            'Brigades', 'Employees', 'Positions', 'Departments'
        ]
        
        for table in tables_to_clear:
            try:
                cursor.execute(f"DELETE FROM {table}")
                print(f"Очищена таблица: {table}")
            except Exception as e:
                print(f"Предупреждение: не удалось очистить таблицу {table}: {e}")
        
        # Сброс автоинкремента
        for table in tables_to_clear:
            try:
                cursor.execute(f"ALTER TABLE {table} AUTO_INCREMENT = 1")
            except Exception as e:
                print(f"Предупреждение: не удалось сбросить автоинкремент для {table}: {e}")
        
        conn.commit()
        print("Очистка завершена!")
        
        # 1. Заполнение отделов
        departments = [
            "Управление движением",
            "Локомотивное депо", 
            "Пассажирская служба",
            "Техническая служба",
            "Касса",
            "Багажная служба",
            "Служба безопасности"
        ]
        
        for dept_name in departments:
            cursor.execute("""
            INSERT INTO Departments (departmentName)
            VALUES (%s)
            """, (dept_name,))
        
        conn.commit()
        print("Отделы заполнены!")
        
        # 2. Заполнение должностей
        positions = [
            ("Директор", 1, 150000),
            ("Начальник отдела", 2, 120000),
            ("Начальник бригады", 3, 100000),
            ("Кассир", 4, 60000),
            ("Машинист", 3, 80000),
            ("Проводник", 3, 50000),
            ("Техник", 5, 70000),
            ("Охранник", 6, 45000)
        ]
        
        for pos_name, dept_id, salary in positions:
            cursor.execute("""
            INSERT INTO Positions (positionName, idDepartment, salary)
            VALUES (%s, %s, %s)
            """, (pos_name, dept_id, salary))
        
        conn.commit()
        print("Должности заполнены!")
        
        # 3. Заполнение бригад
        for i in range(20):
            brigade_name = f"Бригада {i+1}"
            cursor.execute("""
            INSERT INTO Brigades (brigadeName)
            VALUES (%s)
            """, (brigade_name,))
        
        conn.commit()
        print("Бригады заполнены!")
        
        # Получаем ID бригад для использования в сотрудниках
        cursor.execute("SELECT idBrigade FROM Brigades")
        brigade_ids = [row['idBrigade'] for row in cursor.fetchall()]
        
        # 4. Заполнение работников
        for _ in range(100):
            first_name = fake.first_name()
            last_name = fake.last_name()
            phone = f"+7{fake.msisdn()[:10]}"
            position_id = random.randint(1, 8)
            hire_date = fake.date_between(start_date='-10y', end_date='today')
            
            # Выбираем бригаду для сотрудника
            brigade_id = random.choice(brigade_ids) if random.random() < 0.7 else None
            
            cursor.execute("""
            INSERT INTO Employees (firstName, lastName, phoneNumber, idPosition, idBrigade, hireDate)
            VALUES (%s, %s, %s, %s, %s, %s)
            """, (first_name, last_name, phone, position_id, brigade_id, hire_date))
        
        conn.commit()
        print("Работники заполнены!")
        
        # 5. Заполнение типов поездов
        cursor.execute("SELECT idEmployee FROM Employees")
        employee_ids = [row['idEmployee'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT idBrigade FROM Brigades")
        brigade_ids = [row['idBrigade'] for row in cursor.fetchall()]
        
        # 5. Заполнение типов поездов
        train_types = [
            ("Скорый", 200, 12),
            ("Пассажирский", 120, 15),
            ("Пригородный", 80, 8),
            ("Специальный", 300, 10)
        ]
        
        for type_name, max_speed, max_cars in train_types:
            cursor.execute("""
            INSERT INTO TrainTypes (typeName, maxSpeed, maxCars)
            VALUES (%s, %s, %s)
            """, (type_name, max_speed, max_cars))
        
        conn.commit()
        print("Типы поездов заполнены!")
        
        # 6. Заполнение маршрутов
        routes = [
            ("Москва - Санкт-Петербург", "Москва", "Санкт-Петербург", "междугородние", 650, 480),
            ("Москва - Казань", "Москва", "Казань", "междугородние", 820, 720),
            ("Москва - Нижний Новгород", "Москва", "Нижний Новгород", "междугородние", 420, 360),
            ("Санкт-Петербург - Выборг", "Санкт-Петербург", "Выборг", "пригородные", 120, 90),
            ("Москва - Владивосток", "Москва", "Владивосток", "специальные", 9200, 8640)
        ]
        
        for i, (route_name, start, end, category, distance, duration) in enumerate(routes):
            # Выбираем тип поезда в зависимости от категории маршрута
            train_type_id = (i % 3) + 1  # Циклически выбираем из 3 типов
            cursor.execute("""
            INSERT INTO Routes (routeName, startStation, endStation, routeCategory, distance, duration, idTrainType)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (route_name, start, end, category, distance, duration, train_type_id))
        
        conn.commit()
        print("Маршруты заполнены!")
        
        # 7. Заполнение расписания
        cursor.execute("SELECT idRoute FROM Routes")
        route_ids = [row['idRoute'] for row in cursor.fetchall()]
        
        for _ in range(50):
            route_id = random.choice(route_ids)
            departure_time = fake.time()
            arrival_time = fake.time()
            frequency = random.choice(['ежедневно', 'по будням', 'по выходным', 'раз в неделю'])
            
            cursor.execute("""
            INSERT INTO Schedules (idRoute, departureTime, arrivalTime, frequency)
            VALUES (%s, %s, %s, %s)
            """, (route_id, departure_time, arrival_time, frequency))
        
        conn.commit()
        print("Расписание заполнено!")
        
        # 8. Заполнение локомотивов
        locomotive_models = ["ЭП1", "ЭП2", "ЧС2", "ЧС4", "ВЛ10", "ВЛ11", "2ТЭ116", "ТЭП70"]
        
        cursor.execute("SELECT idBrigade FROM Brigades")
        brigade_ids = [row['idBrigade'] for row in cursor.fetchall()]
        
        for i in range(50):
            locomotive_number = f"ЛОК-{i+1:03d}"
            model = random.choice(locomotive_models)
            year = random.randint(1990, 2020)
            max_speed = random.randint(120, 200)
            power = random.randint(3000, 8000)
            last_maintenance = fake.date_between(start_date='-6m', end_date='today')
            next_maintenance = last_maintenance + timedelta(days=random.randint(30, 90))
            brigade_id = random.choice(brigade_ids) if random.random() < 0.8 else None
            
            # Выбираем тип поезда для локомотива
            train_type_id = random.randint(1, 3)
            cursor.execute("""
            INSERT INTO Locomotives (locomotiveNumber, model, yearManufactured, maxSpeed, power,
                                  lastMaintenanceDate, nextMaintenanceDate, idBrigade, idTrainType)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (locomotive_number, model, year, max_speed, power, last_maintenance, next_maintenance, brigade_id, train_type_id))
        
        conn.commit()
        print("Локомотивы заполнены!")
        
        # 9. Заполнение записей обслуживания
        cursor.execute("SELECT idLocomotive FROM Locomotives")
        locomotive_ids = [row['idLocomotive'] for row in cursor.fetchall()]
        
        for _ in range(200):
            locomotive_id = random.choice(locomotive_ids)
            maintenance_type = random.choice(['плановый', 'аварийный', 'капитальный'])
            cost = random.randint(50000, 500000)
            maintenance_date = fake.date_between(start_date='-2y', end_date='today')
            
            cursor.execute("""
            INSERT INTO MaintenanceRecords (idLocomotive, maintenanceType, cost, maintenanceDate)
            VALUES (%s, %s, %s, %s)
            """, (locomotive_id, maintenance_type, cost, maintenance_date))
        
        conn.commit()
        print("Записи обслуживания заполнены!")
        
        # 10. Заполнение поездок
        cursor.execute("SELECT idSchedule FROM Schedules")
        schedule_ids = [row['idSchedule'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT idLocomotive FROM Locomotives")
        locomotive_ids = [row['idLocomotive'] for row in cursor.fetchall()]
        
        for _ in range(100):
            schedule_id = random.choice(schedule_ids)
            locomotive_id = random.choice(locomotive_ids)
            trip_date = fake.date_between(start_date='-1y', end_date='+1m')
            status = random.choice(['запланирован', 'в пути', 'завершен', 'отменен'])
            
            cursor.execute("""
            INSERT INTO Trips (idSchedule, idLocomotive, tripDate, status)
            VALUES (%s, %s, %s, %s)
            """, (schedule_id, locomotive_id, trip_date, status))
        
        conn.commit()
        print("Поездки заполнены!")
        
        # 11. Заполнение пассажиров
        for _ in range(500):
            first_name = fake.first_name()
            last_name = fake.last_name()
            phone = f"+7{fake.msisdn()[:10]}"
            
            cursor.execute("""
            INSERT INTO Passengers (firstName, lastName, phoneNumber)
            VALUES (%s, %s, %s)
            """, (first_name, last_name, phone))
        
        conn.commit()
        print("Пассажиры заполнены!")
        
        # 12. Заполнение билетов
        cursor.execute("SELECT idPassenger FROM Passengers")
        passenger_ids = [row['idPassenger'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT idSchedule FROM Schedules")
        schedule_ids = [row['idSchedule'] for row in cursor.fetchall()]
        
        cursor.execute("SELECT idEmployee FROM Employees WHERE idPosition IN (SELECT idPosition FROM Positions WHERE positionName = 'Кассир')")
        cashier_ids = [row['idEmployee'] for row in cursor.fetchall()]
        
        # Создаем множество для отслеживания использованных номеров билетов
        used_ticket_numbers = set()
        
        for _ in range(500):
            # Генерируем уникальный номер билета
            while True:
                ticket_number = f"ТК-{random.randint(100000, 999999)}"
                if ticket_number not in used_ticket_numbers:
                    used_ticket_numbers.add(ticket_number)
                    break
            
            passenger_id = random.choice(passenger_ids)
            schedule_id = random.choice(schedule_ids)
            cashier_id = random.choice(cashier_ids) if cashier_ids else None
            price = random.randint(500, 5000)
            purchase_date = fake.date_time_between(start_date='-1y', end_date='now')
            departure_date = fake.date_between(start_date='today', end_date='+3m')
            is_returned = random.random() < 0.05  # 5% возвратов
            
            cursor.execute("""
            INSERT INTO Tickets (ticketNumber, idPassenger, idSchedule, idEmployee, price, purchaseDate, departureDate, isReturned)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (ticket_number, passenger_id, schedule_id, cashier_id, price, purchase_date, departure_date, is_returned))
        
        conn.commit()
        print("Билеты заполнены!")
        
        # 13. Заполнение багажа
        cursor.execute("SELECT idTicket FROM Tickets")
        ticket_ids = [row['idTicket'] for row in cursor.fetchall()]
        
        # Создаем багаж для 30% билетов
        baggage_tickets = random.sample(ticket_ids, int(len(ticket_ids) * 0.3))
        
        for ticket_id in baggage_tickets:
            weight = random.randint(5, 50)
            status = random.choice(['сдан', 'выдан', 'утрачен'])
            
            cursor.execute("""
            INSERT INTO Baggage (idTicket, weight, status)
            VALUES (%s, %s, %s)
            """, (ticket_id, weight, status))
        
        conn.commit()
        print("Багаж заполнен!")
        
        print("База данных успешно заполнена!")
        
    except Exception as e:
        print(f"Ошибка при заполнении базы данных: {e}")
    finally:
        cursor.close()
        conn.close()