import pymysql
import pymysql.cursors
from config import DB_CONFIG

def create_procedures():
    """Создание всех хранимых процедур для железнодорожной станции"""
    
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
            print("Создание хранимых процедур...")
            
            # 1. Процедура получения информации о поездах по маршруту
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetTrainsByRoute
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetTrainsByRoute(IN route_name VARCHAR(200))
            BEGIN
                SELECT 
                    s.idSchedule,
                    r.routeName,
                    s.departureTime,
                    s.arrivalTime,
                    s.frequency
                FROM Schedules s
                JOIN Routes r ON s.idRoute = r.idRoute
                WHERE r.routeName LIKE CONCAT('%', route_name, '%')
                ORDER BY s.departureTime;
            END
            """)
            print("Процедура GetTrainsByRoute создана")
            
            # 2. Процедура получения статистики по билетам
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetTicketStatistics
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetTicketStatistics(IN start_date DATE, IN end_date DATE)
            BEGIN
                SELECT 
                    COUNT(*) as total_tickets,
                    SUM(price) as total_revenue,
                    AVG(price) as average_price,
                    COUNT(CASE WHEN isReturned = 1 THEN 1 END) as returned_tickets
                FROM Tickets
                WHERE DATE(purchaseDate) BETWEEN start_date AND end_date;
            END
            """)
            print("Процедура GetTicketStatistics создана")
            
            # 3. Процедура получения информации о пассажирах поезда
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetPassengersByTrip
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetPassengersByTrip(IN trip_id INT)
            BEGIN
                SELECT 
                    p.firstName,
                    p.lastName,
                    p.phoneNumber,
                    t.price
                FROM Tickets t
                JOIN Passengers p ON t.idPassenger = p.idPassenger
                JOIN Trips tr ON t.idSchedule = tr.idSchedule
                WHERE tr.idTrip = trip_id;
            END
            """)
            print("Процедура GetPassengersByTrip создана")
            
            # 4. Процедура получения информации о локомотивах на обслуживании
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetLocomotivesForMaintenance
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetLocomotivesForMaintenance()
            BEGIN
                SELECT 
                    l.locomotiveNumber,
                    l.model,
                    l.lastMaintenanceDate,
                    l.nextMaintenanceDate,
                    DATEDIFF(l.nextMaintenanceDate, CURDATE()) as days_until_maintenance
                FROM Locomotives l
                WHERE l.nextMaintenanceDate <= DATE_ADD(CURDATE(), INTERVAL 30 DAY)
                ORDER BY l.nextMaintenanceDate;
            END
            """)
            print("Процедура GetLocomotivesForMaintenance создана")
            
            # 5. Процедура получения доходов по маршрутам
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetRevenueByRoute
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetRevenueByRoute(IN start_date DATE, IN end_date DATE)
            BEGIN
                SELECT 
                    r.routeName,
                    COUNT(t.idTicket) as tickets_sold,
                    SUM(t.price) as total_revenue,
                    AVG(t.price) as average_ticket_price
                FROM Routes r
                JOIN Schedules s ON r.idRoute = s.idRoute
                JOIN Tickets t ON s.idSchedule = t.idSchedule
                WHERE DATE(t.purchaseDate) BETWEEN start_date AND end_date
                GROUP BY r.idRoute, r.routeName
                ORDER BY total_revenue DESC;
            END
            """)
            print("Процедура GetRevenueByRoute создана")
            
            # 6. Процедура получения информации о задержках
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetDelayedTrips
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetDelayedTrips(IN start_date DATE, IN end_date DATE)
            BEGIN
                SELECT 
                    tr.idTrip,
                    r.routeName,
                    tr.tripDate,
                    s.departureTime,
                    tr.status,
                    l.locomotiveNumber
                FROM Trips tr
                JOIN Schedules s ON tr.idSchedule = s.idSchedule
                JOIN Routes r ON s.idRoute = r.idRoute
                JOIN Locomotives l ON tr.idLocomotive = l.idLocomotive
                WHERE tr.status IN ('отменен', 'задержан')
                AND tr.tripDate BETWEEN start_date AND end_date
                ORDER BY tr.tripDate DESC;
            END
            """)
            print("Процедура GetDelayedTrips создана")
            
            # 7. Процедура получения статистики по сотрудникам
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetEmployeeStatistics
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetEmployeeStatistics(IN dept_id INT)
            BEGIN
                SELECT 
                    d.departmentName,
                    p.positionName,
                    COUNT(e.idEmployee) as employee_count,
                    AVG(p.salary) as average_salary,
                    MIN(p.salary) as min_salary,
                    MAX(p.salary) as max_salary
                FROM Departments d
                LEFT JOIN Positions p ON d.idDepartment = p.idDepartment
                LEFT JOIN Employees e ON p.idPosition = e.idPosition
                WHERE (d.idDepartment = dept_id OR dept_id IS NULL)
                AND e.idEmployee IS NOT NULL
                GROUP BY d.idDepartment, d.departmentName, p.idPosition, p.positionName
                ORDER BY d.departmentName, p.positionName;
            END
            """)
            print("Процедура GetEmployeeStatistics создана")
            
            # 8. Процедура получения информации о багаже
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetBaggageInfo
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetBaggageInfo(IN ticket_number VARCHAR(20))
            BEGIN
                SELECT 
                    t.ticketNumber,
                    p.firstName,
                    p.lastName,
                    b.weight,
                    b.status,
                    r.routeName,
                    t.departureDate
                FROM Tickets t
                JOIN Passengers p ON t.idPassenger = p.idPassenger
                LEFT JOIN Baggage b ON t.idTicket = b.idTicket
                LEFT JOIN Schedules s ON t.idSchedule = s.idSchedule
                LEFT JOIN Routes r ON s.idRoute = r.idRoute
                WHERE t.ticketNumber = ticket_number;
            END
            """)
            print("Процедура GetBaggageInfo создана")
            
            # 9. Процедура получения популярных маршрутов
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetPopularRoutes
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetPopularRoutes(IN limit_count INT)
            BEGIN
                SELECT 
                    r.routeName,
                    COUNT(t.idTicket) as ticket_count,
                    SUM(t.price) as total_revenue
                FROM Routes r
                JOIN Schedules s ON r.idRoute = s.idRoute
                JOIN Tickets t ON s.idSchedule = t.idSchedule
                GROUP BY r.idRoute, r.routeName
                ORDER BY ticket_count DESC
                LIMIT limit_count;
            END
            """)
            print("Процедура GetPopularRoutes создана")
            
            # 10. Процедура получения информации о техническом обслуживании
            cursor.execute("""
            DROP PROCEDURE IF EXISTS GetMaintenanceCosts
            """)
            
            cursor.execute("""
            CREATE PROCEDURE GetMaintenanceCosts(IN start_date DATE, IN end_date DATE)
            BEGIN
                SELECT 
                    l.locomotiveNumber,
                    l.model,
                    COUNT(m.idMaintenance) as maintenance_count,
                    SUM(m.cost) as total_cost,
                    AVG(m.cost) as average_cost
                FROM Locomotives l
                JOIN MaintenanceRecords m ON l.idLocomotive = m.idLocomotive
                WHERE m.maintenanceDate BETWEEN start_date AND end_date
                GROUP BY l.idLocomotive, l.locomotiveNumber, l.model
                ORDER BY total_cost DESC;
            END
            """)
            print("Процедура GetMaintenanceCosts создана")
            
            conn.commit()
            print("Все процедуры созданы успешно!")
            
    except Exception as e:
        print(f"Ошибка при создании процедур: {e}")
    finally:
        if 'conn' in locals() and conn.open:
            conn.close()

if __name__ == "__main__":
    create_procedures()