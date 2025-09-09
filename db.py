import mysql.connector
from config import DB_CONFIG

class Database:
    def __init__(self, conn):
        self.conn = conn
        # Устанавливаем autocommit для mysql.connector
        if hasattr(self.conn, 'autocommit'):
            self.conn.autocommit = True

    def get_tables(self):
        """Получить список всех таблиц в базе данных"""
        if not self.conn.is_connected():
            self.reconnect()
        cursor = self.conn.cursor()
        cursor.execute("SHOW TABLES")
        result = [row[0] for row in cursor.fetchall()]
        cursor.close()
        return result

    def get_table_data(self, table_name):
        """Получить данные из указанной таблицы"""
        if not self.conn.is_connected():
            self.reconnect()
        cursor = self.conn.cursor()
        cursor.execute(f"SELECT * FROM `{table_name}`")
        columns = [desc[0] for desc in cursor.description]
        data = cursor.fetchall()
        cursor.close()
        return data, columns

    def call_procedure(self, proc_name, params):
        """Выполнить хранимую процедуру"""
        cursor = None
        try:
            # Проверяем, что соединение активно
            if not self.conn.is_connected():
                print("Соединение с БД потеряно, переподключаемся...")
                self.reconnect()
            
            cursor = self.conn.cursor()
            print(f"Выполняем процедуру: {proc_name} с параметрами: {params}")
            
            # Формируем SQL запрос для вызова процедуры
            if proc_name == "GetTrainsByRoute":
                query = "CALL GetTrainsByRoute(%s)"
                values = (params.get('route_name'),)
            elif proc_name == "GetTicketStatistics":
                query = "CALL GetTicketStatistics(%s, %s)"
                values = (params.get('start_date'), params.get('end_date'))
            elif proc_name == "GetPassengersByTrip":
                query = "CALL GetPassengersByTrip(%s)"
                values = (params.get('trip_id'),)
            elif proc_name == "GetLocomotivesForMaintenance":
                query = "CALL GetLocomotivesForMaintenance()"
                values = ()
            elif proc_name == "GetRevenueByRoute":
                query = "CALL GetRevenueByRoute(%s, %s)"
                values = (params.get('start_date'), params.get('end_date'))
            elif proc_name == "GetDelayedTrips":
                query = "CALL GetDelayedTrips(%s, %s)"
                values = (params.get('start_date'), params.get('end_date'))
            elif proc_name == "GetEmployeeStatistics":
                query = "CALL GetEmployeeStatistics(%s)"
                values = (params.get('dept_id'),)
            elif proc_name == "GetBaggageInfo":
                query = "CALL GetBaggageInfo(%s)"
                values = (params.get('ticket_number'),)
            elif proc_name == "GetPopularRoutes":
                query = "CALL GetPopularRoutes(%s)"
                values = (params.get('limit_count'),)
            elif proc_name == "GetMaintenanceCosts":
                query = "CALL GetMaintenanceCosts(%s, %s)"
                values = (params.get('start_date'), params.get('end_date'))
            else:
                return [], []

            # Выполняем запрос
            print(f"SQL: {query}, Values: {values}")
            cursor.execute(query, values)
            data = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            
            print(f"Получено {len(data)} записей, колонки: {columns}")
            
            return data, columns
            
        except Exception as e:
            error_message = str(e)
            print(f'Ошибка с процедурой {proc_name}: {error_message}')
            return [(error_message,)], ["Сообщение"]
        finally:
            # Всегда закрываем курсор
            if cursor:
                try:
                    cursor.close()
                except:
                    pass

    def reconnect(self):
        """Переподключение к базе данных"""
        try:
            self.conn = mysql.connector.connect(
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                host=DB_CONFIG['host'],
                database=DB_CONFIG['database']
            )
            print("Переподключение к БД успешно")
        except Exception as e:
            print(f"Ошибка переподключения: {e}")
            raise e

    def close(self):
        """Закрыть соединение с базой данных"""
        self.conn.close()
