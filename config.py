# Конфигурация базы данных
DB_CONFIG = {
    'host': 'localhost',
    'database': 'railway_station',
    'port': 3306,
    'user': 'root',
    'password': '8824'
}

# Роли пользователей и их права доступа
USER_ROLES = {
    'director': {
        'name': 'Директор ЖД',
        'permissions': ['view_all', 'manage_employees', 'view_financial', 'manage_schedules']
    },
    'department_head': {
        'name': 'Начальник отдела',
        'permissions': ['view_department', 'manage_brigades', 'view_schedules']
    },
    'brigade_leader': {
        'name': 'Начальник бригады',
        'permissions': ['view_brigade', 'manage_maintenance', 'view_schedules']
    },
    'cashier': {
        'name': 'Кассир',
        'permissions': ['sell_tickets', 'view_schedules', 'view_passengers']
    },
    'traveler': {
        'name': 'Путешественник',
        'permissions': ['view_schedules', 'buy_tickets']
    },
    'admin': {
        'name': 'Администратор БД',
        'permissions': ['all']
    }
}

# Процедуры доступные для каждой роли
ROLE_PROCEDURES = {
    'director': [
        'GetTrainsByRoute', 'GetTicketStatistics', 'GetPassengersByTrip',
        'GetLocomotivesForMaintenance', 'GetRevenueByRoute', 'GetDelayedTrips',
        'GetEmployeeStatistics', 'GetBaggageInfo', 'GetPopularRoutes', 'GetMaintenanceCosts'
    ],
    'department_head': [
        'GetEmployeeStatistics', 'GetLocomotivesForMaintenance', 'GetMaintenanceCosts'
    ],
    'brigade_leader': [
        'GetEmployeeStatistics', 'GetLocomotivesForMaintenance', 'GetMaintenanceCosts'
    ],
    'cashier': [
        'GetTicketStatistics', 'GetPassengersByTrip', 'GetBaggageInfo', 'GetPopularRoutes'
    ],
    'traveler': [
        'GetTrainsByRoute', 'GetPassengersByTrip', 'GetPopularRoutes'
    ],
    'admin': [
        'GetTrainsByRoute', 'GetTicketStatistics', 'GetPassengersByTrip',
        'GetLocomotivesForMaintenance', 'GetRevenueByRoute', 'GetDelayedTrips',
        'GetEmployeeStatistics', 'GetBaggageInfo', 'GetPopularRoutes', 'GetMaintenanceCosts'
    ]
}
