import mysql.connector
from mysql.connector import Error
import pymysql
import pymysql.cursors
from config import DB_CONFIG

def create_database():
    """Создание базы данных и всех таблиц для железнодорожной станции"""
    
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
        
        # Создание базы данных
        cursor.execute("DROP DATABASE IF EXISTS railway_station")
        cursor.execute("CREATE DATABASE railway_station CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        cursor.execute("USE railway_station")
        
        print("База данных railway_station создана!")
        
        # Создание таблиц
        cursor.execute("""
        CREATE TABLE Departments (
            idDepartment INT AUTO_INCREMENT PRIMARY KEY,
            departmentName VARCHAR(100) NOT NULL
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Positions (
            idPosition INT AUTO_INCREMENT PRIMARY KEY,
            positionName VARCHAR(100) NOT NULL,
            idDepartment INT,
            salary DECIMAL(10,2),
            FOREIGN KEY (idDepartment) REFERENCES Departments(idDepartment)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Brigades (
            idBrigade INT AUTO_INCREMENT PRIMARY KEY,
            brigadeName VARCHAR(100) NOT NULL
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Employees (
            idEmployee INT AUTO_INCREMENT PRIMARY KEY,
            firstName VARCHAR(50) NOT NULL,
            lastName VARCHAR(50) NOT NULL,
            phoneNumber VARCHAR(20),
            idPosition INT,
            idBrigade INT,
            hireDate DATE,
            FOREIGN KEY (idPosition) REFERENCES Positions(idPosition),
            FOREIGN KEY (idBrigade) REFERENCES Brigades(idBrigade)
        )
        """)
        
        
        cursor.execute("""
        CREATE TABLE TrainTypes (
            idTrainType INT AUTO_INCREMENT PRIMARY KEY,
            typeName VARCHAR(50) NOT NULL,
            maxSpeed INT,
            maxCars INT
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Routes (
            idRoute INT AUTO_INCREMENT PRIMARY KEY,
            routeName VARCHAR(200) NOT NULL,
            startStation VARCHAR(100),
            endStation VARCHAR(100),
            routeCategory VARCHAR(50),
            distance INT,
            duration INT,
            idTrainType INT,
            FOREIGN KEY (idTrainType) REFERENCES TrainTypes(idTrainType)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Schedules (
            idSchedule INT AUTO_INCREMENT PRIMARY KEY,
            idRoute INT,
            departureTime TIME,
            arrivalTime TIME,
            frequency VARCHAR(50),
            FOREIGN KEY (idRoute) REFERENCES Routes(idRoute)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Locomotives (
            idLocomotive INT AUTO_INCREMENT PRIMARY KEY,
            locomotiveNumber VARCHAR(20) UNIQUE NOT NULL,
            model VARCHAR(50),
            yearManufactured INT,
            maxSpeed INT,
            power INT,
            lastMaintenanceDate DATE,
            nextMaintenanceDate DATE,
            idBrigade INT,
            idTrainType INT,
            FOREIGN KEY (idBrigade) REFERENCES Brigades(idBrigade),
            FOREIGN KEY (idTrainType) REFERENCES TrainTypes(idTrainType)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE MaintenanceRecords (
            idMaintenance INT AUTO_INCREMENT PRIMARY KEY,
            idLocomotive INT,
            maintenanceType ENUM('плановый', 'аварийный', 'капитальный') DEFAULT 'плановый',
            cost DECIMAL(10,2),
            maintenanceDate DATE,
            FOREIGN KEY (idLocomotive) REFERENCES Locomotives(idLocomotive)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Trips (
            idTrip INT AUTO_INCREMENT PRIMARY KEY,
            idSchedule INT,
            idLocomotive INT,
            tripDate DATE,
            status ENUM('запланирован', 'в пути', 'завершен', 'отменен') DEFAULT 'запланирован',
            FOREIGN KEY (idSchedule) REFERENCES Schedules(idSchedule),
            FOREIGN KEY (idLocomotive) REFERENCES Locomotives(idLocomotive)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Passengers (
            idPassenger INT AUTO_INCREMENT PRIMARY KEY,
            firstName VARCHAR(50) NOT NULL,
            lastName VARCHAR(50) NOT NULL,
            phoneNumber VARCHAR(20)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Tickets (
            idTicket INT AUTO_INCREMENT PRIMARY KEY,
            ticketNumber VARCHAR(20) UNIQUE NOT NULL,
            idPassenger INT,
            idSchedule INT,
            idEmployee INT,
            price DECIMAL(10,2),
            purchaseDate DATETIME,
            departureDate DATE,
            isReturned BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (idPassenger) REFERENCES Passengers(idPassenger),
            FOREIGN KEY (idSchedule) REFERENCES Schedules(idSchedule),
            FOREIGN KEY (idEmployee) REFERENCES Employees(idEmployee)
        )
        """)
        
        cursor.execute("""
        CREATE TABLE Baggage (
            idBaggage INT AUTO_INCREMENT PRIMARY KEY,
            idTicket INT,
            weight DECIMAL(5,2),
            status ENUM('сдан', 'выдан', 'утрачен') DEFAULT 'сдан',
            FOREIGN KEY (idTicket) REFERENCES Tickets(idTicket)
        )
        """)
        
        print("Все таблицы созданы успешно!")
        print("Для создания пользователей запустите: python create_users.py")
        
    except Error as e:
        print(f"Ошибка при создании базы данных: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            print("Соединение с MySQL закрыто")

if __name__ == "__main__":
    create_database()