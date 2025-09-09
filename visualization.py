import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
import seaborn as sns
from datetime import datetime, timedelta
import numpy as np

# Настройка matplotlib для русского языка
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['axes.unicode_minus'] = False

class VisualizationsWindow:
    def __init__(self, root, db, role):
        self.root = root
        self.db = db
        self.role = role
        self.current_canvas = None
        self.root.title("Визуализация данных")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        # Центрирование окна
        self.center_window()
        
        # Определение доступных визуализаций для роли
        self.available_visualizations = self.get_available_visualizations()
        
        # Создание интерфейса
        self.create_widgets()

    def center_window(self):
        """Центрирование окна на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def get_available_visualizations(self):
        """Получение доступных визуализаций для роли"""
        all_viz = {
            "employee_salary_distribution": "Распределение зарплат сотрудников",
            "department_employee_count": "Количество сотрудников по отделам",
            "maintenance_costs": "Затраты на техобслуживание по месяцам",
            "ticket_sales_trend": "Динамика продаж билетов",
            "route_popularity": "Популярность маршрутов",
            "passenger_age_distribution": "Анализ пассажиров по маршрутам",
            "financial_overview": "Финансовый обзор",
            "locomotive_utilization": "Использование локомотивов"
        }
        
        # Определяем доступные визуализации в зависимости от роли
        if self.role == "Директор ЖД" or self.role == "Администратор БД":
            return all_viz
        elif self.role == "Начальник отдела":
            return {k: v for k, v in all_viz.items() if k in ["employee_salary_distribution", "department_employee_count"]}
        elif self.role == "Начальник бригады":
            return {k: v for k, v in all_viz.items() if k in ["maintenance_costs", "locomotive_utilization"]}
        elif self.role == "Кассир":
            return {k: v for k, v in all_viz.items() if k in ["ticket_sales_trend", "route_popularity", "passenger_age_distribution"]}
        else:
            return {k: v for k, v in all_viz.items() if k in ["route_popularity", "passenger_age_distribution"]}

    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Заголовок
        header_frame = tk.Frame(self.root, bg="#2E86AB", height=60)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Визуализация данных железнодорожной станции", 
                              font=("Arial", 14, "bold"), fg="white", bg="#2E86AB")
        title_label.pack(pady=15)
        
        # Основная область
        main_frame = tk.Frame(self.root, bg="#F0F0F0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Левая панель - выбор визуализации
        left_frame = tk.LabelFrame(main_frame, text="Доступные визуализации", 
                                 font=("Arial", 12, "bold"), bg="#F0F0F0")
        left_frame.pack(side="left", fill="y", padx=(0, 10))
        
        # Список визуализаций
        self.viz_listbox = tk.Listbox(left_frame, font=("Arial", 10), width=35, height=15)
        self.viz_listbox.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Заполнение списка
        for viz_key, viz_name in self.available_visualizations.items():
            self.viz_listbox.insert(tk.END, viz_name)
        
        # Кнопка построения графика
        build_btn = tk.Button(left_frame, text="Построить график", 
                             command=self.build_visualization,
                             font=("Arial", 12), bg="#4CAF50", fg="white",
                             width=25, height=2)
        build_btn.pack(pady=10)
        
        # Правая панель - область графика
        right_frame = tk.LabelFrame(main_frame, text="График", 
                                  font=("Arial", 12, "bold"), bg="#F0F0F0")
        right_frame.pack(side="right", fill="both", expand=True)
        
        # Область для matplotlib
        self.plot_frame = tk.Frame(right_frame, bg="white")
        self.plot_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Информационная панель
        info_frame = tk.Frame(self.root, bg="#E0E0E0", height=40)
        info_frame.pack(fill="x", padx=20, pady=5)
        info_frame.pack_propagate(False)
        
        self.info_label = tk.Label(info_frame, text="Выберите визуализацию для построения", 
                                 font=("Arial", 10), bg="#E0E0E0")
        self.info_label.pack(pady=10)

    def build_visualization(self):
        """Построение выбранной визуализации"""
        selection = self.viz_listbox.curselection()
        if not selection:
            messagebox.showwarning("Предупреждение", "Выберите визуализацию из списка")
            return
        
        viz_index = selection[0]
        viz_key = list(self.available_visualizations.keys())[viz_index]
        
        try:
            # Очистка предыдущего графика
            for widget in self.plot_frame.winfo_children():
                widget.destroy()
            
            # Построение графика
            if viz_key == "employee_salary_distribution":
                self.plot_employee_salary_distribution()
            elif viz_key == "department_employee_count":
                self.plot_department_employee_count()
            elif viz_key == "maintenance_costs":
                self.plot_maintenance_costs()
            elif viz_key == "ticket_sales_trend":
                self.plot_ticket_sales_trend()
            elif viz_key == "route_popularity":
                self.plot_route_popularity()
            elif viz_key == "passenger_age_distribution":
                self.plot_passenger_age_distribution()
            elif viz_key == "financial_overview":
                self.plot_financial_overview()
            elif viz_key == "locomotive_utilization":
                self.plot_locomotive_utilization()
            
            self.info_label.config(text=f"График '{self.available_visualizations[viz_key]}' построен успешно")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при построении графика: {e}")
            self.info_label.config(text="Ошибка построения графика")

    def plot_employee_salary_distribution(self):
        """Распределение зарплат сотрудников"""
        cursor = None
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT p.salary, p.positionName, d.departmentName
                FROM Employees e
                JOIN Positions p ON e.idPosition = p.idPosition
                JOIN Departments d ON p.idDepartment = d.idDepartment
                WHERE e.idEmployee IS NOT NULL
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data, columns=['salary', 'position', 'department'])
            
            # Преобразуем зарплату в числовой формат
            df['salary'] = pd.to_numeric(df['salary'], errors='coerce')
            
            # Удаляем строки с NaN значениями
            df = df.dropna()
            
            if df.empty:
                self.show_no_data_message()
                return
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
            
            # Гистограмма зарплат
            ax1.hist(df['salary'], bins=20, alpha=0.7, color='skyblue', edgecolor='black')
            ax1.set_title('Распределение зарплат сотрудников', fontsize=14)
            ax1.set_xlabel('Зарплата (руб.)', fontsize=12)
            ax1.set_ylabel('Количество сотрудников', fontsize=12)
            ax1.grid(True, alpha=0.3)
            
            # Box plot по должностям
            df.boxplot(column='salary', by='position', ax=ax2)
            ax2.set_title('Зарплаты по должностям', fontsize=14)
            ax2.set_xlabel('Должность', fontsize=12)
            ax2.set_ylabel('Зарплата (руб.)', fontsize=12)
            plt.setp(ax2.get_xticklabels(), rotation=45, ha='right')
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e
        finally:
            # Закрываем курсор
            if cursor:
                try:
                    cursor.close()
                except:
                    pass

    def plot_department_employee_count(self):
        """Количество сотрудников по отделам"""
        cursor = None
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT d.departmentName, COUNT(e.idEmployee) as employee_count
                FROM Departments d
                LEFT JOIN Positions p ON d.idDepartment = p.idDepartment
                LEFT JOIN Employees e ON p.idPosition = e.idPosition
                GROUP BY d.idDepartment, d.departmentName
                ORDER BY employee_count DESC
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data, columns=['department', 'employee_count'])
            
            # Преобразуем количество сотрудников в числовой формат
            df['employee_count'] = pd.to_numeric(df['employee_count'], errors='coerce')
            
            # Удаляем строки с NaN значениями
            df = df.dropna()
            
            if df.empty:
                self.show_no_data_message()
                return
            
            fig, ax = plt.subplots(figsize=(10, 6))
            
            bars = ax.bar(df['department'], df['employee_count'], color='lightcoral', alpha=0.7, edgecolor='black')
            ax.set_title('Количество сотрудников по отделам', fontsize=14)
            ax.set_xlabel('Отдел', fontsize=12)
            ax.set_ylabel('Количество сотрудников', fontsize=12)
            ax.grid(True, alpha=0.3, axis='y')
            
            # Добавление значений на столбцы
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                       f'{int(height)}', ha='center', va='bottom')
            
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_maintenance_costs(self):
        """Затраты на техобслуживание по месяцам"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT DATE_FORMAT(maintenanceDate, '%Y-%m') as month, 
                       SUM(cost) as total_cost,
                       COUNT(*) as maintenance_count
                FROM MaintenanceRecords 
                WHERE maintenanceDate >= DATE_SUB(CURDATE(), INTERVAL 12 MONTH)
                GROUP BY DATE_FORMAT(maintenanceDate, '%Y-%m')
                ORDER BY month
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data, columns=['month', 'total_cost', 'maintenance_count'])
            df['month'] = pd.to_datetime(df['month'])
            df['total_cost'] = pd.to_numeric(df['total_cost'], errors='coerce')
            df['maintenance_count'] = pd.to_numeric(df['maintenance_count'], errors='coerce')
            
            # Удаляем строки с NaN значениями
            df = df.dropna()
            
            if df.empty:
                self.show_no_data_message()
                return
            
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
            
            # График затрат
            ax1.plot(df['month'], df['total_cost'], marker='o', linewidth=2, markersize=6, color='red')
            ax1.set_title('Затраты на техобслуживание по месяцам', fontsize=14)
            ax1.set_xlabel('Месяц', fontsize=12)
            ax1.set_ylabel('Затраты (руб.)', fontsize=12)
            ax1.grid(True, alpha=0.3)
            ax1.tick_params(axis='x', rotation=45)
            
            # График количества техосмотров
            ax2.bar(df['month'], df['maintenance_count'], alpha=0.7, color='orange', edgecolor='black')
            ax2.set_title('Количество техосмотров по месяцам', fontsize=14)
            ax2.set_xlabel('Месяц', fontsize=12)
            ax2.set_ylabel('Количество техосмотров', fontsize=12)
            ax2.grid(True, alpha=0.3, axis='y')
            ax2.tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_ticket_sales_trend(self):
        """Динамика продаж билетов"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT DATE(purchaseDate) as date, 
                       COUNT(*) as tickets_sold,
                       SUM(price) as revenue
                FROM Tickets 
                WHERE purchaseDate >= DATE_SUB(CURDATE(), INTERVAL 30 DAY)
                AND isReturned = FALSE
                GROUP BY DATE(purchaseDate)
                ORDER BY date
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data)
            df[0] = pd.to_datetime(df[0])
            
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
            
            # График продаж билетов
            ax1.plot(df[0], df[1], marker='o', linewidth=2, markersize=4, color='green')
            ax1.set_title('Динамика продаж билетов (последние 30 дней)', fontsize=14)
            ax1.set_xlabel('Дата', fontsize=12)
            ax1.set_ylabel('Количество билетов', fontsize=12)
            ax1.grid(True, alpha=0.3)
            ax1.tick_params(axis='x', rotation=45)
            
            # График выручки
            ax2.plot(df[0], df[2], marker='s', linewidth=2, markersize=4, color='blue')
            ax2.set_title('Динамика выручки (последние 30 дней)', fontsize=14)
            ax2.set_xlabel('Дата', fontsize=12)
            ax2.set_ylabel('Выручка (руб.)', fontsize=12)
            ax2.grid(True, alpha=0.3)
            ax2.tick_params(axis='x', rotation=45)
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_route_popularity(self):
        """Популярность маршрутов"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT r.routeName, COUNT(t.idTicket) as ticket_count
                FROM Routes r
                LEFT JOIN Schedules s ON r.idRoute = s.idRoute
                LEFT JOIN Tickets t ON s.idSchedule = t.idSchedule AND t.isReturned = FALSE
                GROUP BY r.idRoute, r.routeName
                ORDER BY ticket_count DESC
                LIMIT 10
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data)
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Столбчатая диаграмма
            bars = ax1.bar(range(len(df)), df[1], color='lightblue', alpha=0.7, edgecolor='black')
            ax1.set_title('Популярность маршрутов', fontsize=14)
            ax1.set_xlabel('Маршрут', fontsize=12)
            ax1.set_ylabel('Количество проданных билетов', fontsize=12)
            ax1.set_xticks(range(len(df)))
            ax1.set_xticklabels([name[:20] + '...' if len(name) > 20 else name for name in df[0]], 
                               rotation=45, ha='right')
            ax1.grid(True, alpha=0.3, axis='y')
            
            # Круговая диаграмма
            ax2.pie(df[1], labels=df[0], autopct='%1.1f%%', startangle=90)
            ax2.set_title('Доля продаж по маршрутам', fontsize=14)
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_passenger_age_distribution(self):
        """Распределение пассажиров по маршрутам"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT r.routeName, 
                       COUNT(t.idTicket) as ticket_count,
                       AVG(t.price) as avg_price
                FROM Passengers p
                JOIN Tickets t ON p.idPassenger = t.idPassenger
                JOIN Schedules s ON t.idSchedule = s.idSchedule
                JOIN Routes r ON s.idRoute = r.idRoute
                WHERE t.isReturned = FALSE
                GROUP BY r.idRoute, r.routeName
                ORDER BY ticket_count DESC
                LIMIT 10
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data)
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Количество билетов по маршрутам
            bars = ax1.bar(range(len(df)), df[1], alpha=0.7, color='purple', edgecolor='black')
            ax1.set_title('Количество билетов по маршрутам', fontsize=14)
            ax1.set_xlabel('Маршрут', fontsize=12)
            ax1.set_ylabel('Количество билетов', fontsize=12)
            ax1.set_xticks(range(len(df)))
            ax1.set_xticklabels([name[:15] + '...' if len(name) > 15 else name for name in df[0]], 
                               rotation=45, ha='right')
            ax1.grid(True, alpha=0.3, axis='y')
            
            # Средняя цена билета по маршрутам
            ax2.bar(range(len(df)), df[2], alpha=0.7, color='orange', edgecolor='black')
            ax2.set_title('Средняя цена билета по маршрутам', fontsize=14)
            ax2.set_xlabel('Маршрут', fontsize=12)
            ax2.set_ylabel('Средняя цена (руб.)', fontsize=12)
            ax2.set_xticks(range(len(df)))
            ax2.set_xticklabels([name[:15] + '...' if len(name) > 15 else name for name in df[0]], 
                               rotation=45, ha='right')
            ax2.grid(True, alpha=0.3, axis='y')
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_financial_overview(self):
        """Финансовый обзор"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT 'Доходы от билетов' as category, SUM(price) as amount
                FROM Tickets 
                WHERE purchaseDate >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
                AND isReturned = FALSE
                
                UNION ALL
                
                SELECT 'Затраты на техобслуживание' as category, SUM(cost) as amount
                FROM MaintenanceRecords 
                WHERE maintenanceDate >= DATE_SUB(CURDATE(), INTERVAL 1 MONTH)
                
                UNION ALL
                
                SELECT 'Зарплаты сотрудников' as category, SUM(p.salary) as amount
                FROM Employees e
                JOIN Positions p ON e.idPosition = p.idPosition
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data)
            
            fig, ax = plt.subplots(figsize=(10, 6))
            
            colors = ['green', 'red', 'orange']
            bars = ax.bar(df[0], df[1], color=colors, alpha=0.7, edgecolor='black')
            ax.set_title('Финансовый обзор за последний месяц', fontsize=14)
            ax.set_xlabel('Категория', fontsize=12)
            ax.set_ylabel('Сумма (руб.)', fontsize=12)
            ax.grid(True, alpha=0.3, axis='y')
            
            # Добавление значений на столбцы
            for bar in bars:
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
                       f'{int(height):,}', ha='center', va='bottom')
            
            plt.setp(ax.get_xticklabels(), rotation=45, ha='right')
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def plot_locomotive_utilization(self):
        """Использование локомотивов"""
        try:
            # Проверяем соединение
            if not self.db.conn.is_connected():
                self.db.reconnect()
            cursor = self.db.conn.cursor()
            cursor.execute("""
                SELECT l.locomotiveNumber, 
                       COUNT(t.idTrip) as trip_count,
                       l.model,
                       CASE 
                           WHEN l.nextMaintenanceDate <= CURDATE() THEN 'На обслуживании'
                           ELSE 'В эксплуатации'
                       END as status
                FROM Locomotives l
                LEFT JOIN Trips t ON l.idLocomotive = t.idLocomotive
                GROUP BY l.idLocomotive, l.locomotiveNumber, l.model, l.nextMaintenanceDate
                ORDER BY trip_count DESC
            """)
            data = cursor.fetchall()
            
            if not data:
                self.show_no_data_message()
                return
            
            df = pd.DataFrame(data)
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
            
            # Использование локомотивов
            in_service = df[df[3] == 'В эксплуатации']
            out_service = df[df[3] == 'На обслуживании']
            
            ax1.bar(range(len(in_service)), in_service[1], color='green', alpha=0.7, label='В эксплуатации')
            ax1.bar(range(len(in_service), len(df)), out_service[1], color='red', alpha=0.7, label='На обслуживании')
            ax1.set_title('Использование локомотивов', fontsize=14)
            ax1.set_xlabel('Локомотив', fontsize=12)
            ax1.set_ylabel('Количество рейсов', fontsize=12)
            ax1.legend()
            ax1.grid(True, alpha=0.3, axis='y')
            
            # Статус локомотивов
            status_counts = df[3].value_counts()
            ax2.pie(status_counts.values, labels=status_counts.index, 
                   autopct='%1.1f%%', startangle=90, colors=['green', 'red'])
            ax2.set_title('Статус локомотивов', fontsize=14)
            
            plt.tight_layout()
            self.display_plot(fig)
            
        except Exception as e:
            raise e

    def display_plot(self, fig):
        """Отображение графика в интерфейсе"""
        # Очистка предыдущих графиков
        for widget in self.plot_frame.winfo_children():
            widget.destroy()
        
        # Создание нового canvas
        canvas = FigureCanvasTkAgg(fig, self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Сохранение ссылки на canvas для корректного отображения
        self.current_canvas = canvas

    def show_no_data_message(self):
        """Отображение сообщения об отсутствии данных"""
        no_data_label = tk.Label(self.plot_frame, 
                                text="Нет данных для построения графика", 
                                font=("Arial", 14), 
                                fg="red", 
                                bg="white")
        no_data_label.pack(expand=True)
