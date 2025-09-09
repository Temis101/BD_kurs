import tkinter as tk
from tkinter import ttk, messagebox
from config import ROLE_PROCEDURES

class ProceduresWindow:
    def __init__(self, root, db, role, username):
        self.root = root
        self.db = db
        self.role = role
        self.username = username
        self.root.title("Выполнение процедур")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)
        
        # Центрирование окна
        self.center_window()
        
        # Получение доступных процедур для роли
        self.available_procedures = self.get_available_procedures()
        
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

    def get_available_procedures(self):
        """Получение доступных процедур для роли"""
        procedure_descriptions = {
            "GetTrainsByRoute": "Получить информацию о поездах по маршруту",
            "GetTicketStatistics": "Статистика продаж билетов за период",
            "GetPassengersByTrip": "Информация о пассажирах рейса",
            "GetLocomotivesForMaintenance": "Локомотивы, требующие обслуживания",
            "GetRevenueByRoute": "Доходы по маршрутам за период",
            "GetDelayedTrips": "Задержанные поездки за период",
            "GetEmployeeStatistics": "Статистика сотрудников отдела",
            "GetBaggageInfo": "Информация о багаже по номеру билета",
            "GetPopularRoutes": "Популярные маршруты",
            "GetMaintenanceCosts": "Затраты на обслуживание за период"
        }
        
        # Получаем процедуры для роли
        role_procedures = ROLE_PROCEDURES.get(self.username, [])
        
        # Возвращаем словарь с описаниями
        return {proc: procedure_descriptions.get(proc, proc) for proc in role_procedures}

    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Заголовок
        header_frame = tk.Frame(self.root, bg="#2E86AB", height=60)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Выполнение аналитических процедур", 
                              font=("Arial", 14, "bold"), fg="white", bg="#2E86AB")
        title_label.pack(pady=15)
        
        # Основная область
        main_frame = tk.Frame(self.root, bg="#F0F0F0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Левая панель - выбор процедуры и параметры
        left_frame = tk.LabelFrame(main_frame, text="Параметры процедуры", 
                                 font=("Arial", 12, "bold"), bg="#F0F0F0")
        left_frame.pack(side="left", fill="y", padx=(0, 10))
        
        # Выбор процедуры
        tk.Label(left_frame, text="Выберите процедуру:", 
                font=("Arial", 11), bg="#F0F0F0").pack(anchor="w", padx=10, pady=5)
        
        self.proc_var = tk.StringVar()
        if self.available_procedures:
            self.proc_var.set(list(self.available_procedures.keys())[0])
        
        self.proc_combo = ttk.Combobox(left_frame, textvariable=self.proc_var, 
                                      values=list(self.available_procedures.keys()), 
                                      state="readonly", width=30)
        self.proc_combo.pack(fill="x", padx=10, pady=5)
        self.proc_combo.bind("<<ComboboxSelected>>", self.on_procedure_selected)
        
        # Описание процедуры
        self.desc_label = tk.Label(left_frame, text="", 
                                  font=("Arial", 10), bg="#F0F0F0", 
                                  wraplength=300, justify="left")
        self.desc_label.pack(anchor="w", padx=10, pady=5)
        
        # Область параметров
        self.params_frame = tk.Frame(left_frame, bg="#F0F0F0")
        self.params_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Кнопка выполнения
        execute_btn = tk.Button(left_frame, text="Выполнить процедуру", 
                               command=self.execute_procedure,
                               font=("Arial", 12), bg="#4CAF50", fg="white",
                               width=25, height=2)
        execute_btn.pack(pady=10)
        
        # Правая панель - результаты
        right_frame = tk.LabelFrame(main_frame, text="Результаты выполнения", 
                                  font=("Arial", 12, "bold"), bg="#F0F0F0")
        right_frame.pack(side="right", fill="both", expand=True)
        
        # Область результатов
        self.result_frame = tk.Frame(right_frame)
        self.result_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Создание Treeview для результатов
        self.result_tree = ttk.Treeview(self.result_frame)
        
        # Прокрутка
        v_scrollbar = ttk.Scrollbar(self.result_frame, orient="vertical", command=self.result_tree.yview)
        self.result_tree.configure(yscrollcommand=v_scrollbar.set)
        
        h_scrollbar = ttk.Scrollbar(self.result_frame, orient="horizontal", command=self.result_tree.xview)
        self.result_tree.configure(xscrollcommand=h_scrollbar.set)
        
        # Размещение
        self.result_tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        self.result_frame.grid_rowconfigure(0, weight=1)
        self.result_frame.grid_columnconfigure(0, weight=1)
        
        # Информационная панель
        info_frame = tk.Frame(right_frame, bg="#E0E0E0", height=40)
        info_frame.pack(fill="x", padx=10, pady=5)
        info_frame.pack_propagate(False)
        
        self.info_label = tk.Label(info_frame, text="Выберите процедуру для выполнения", 
                                 font=("Arial", 10), bg="#E0E0E0")
        self.info_label.pack(pady=10)
        
        # Инициализация
        if self.available_procedures:
            self.on_procedure_selected(None)

    def on_procedure_selected(self, event):
        """Обработка выбора процедуры"""
        selected_proc = self.proc_var.get()
        if selected_proc in self.available_procedures:
            # Обновление описания
            self.desc_label.config(text=self.available_procedures[selected_proc])
            
            # Очистка предыдущих параметров
            for widget in self.params_frame.winfo_children():
                widget.destroy()
            
            # Создание полей параметров
            self.param_entries = {}
            self.create_parameter_fields(selected_proc)

    def create_parameter_fields(self, proc_name):
        """Создание полей для параметров процедуры"""
        row = 0
        
        if proc_name == "GetTrainsByRoute":
            self.create_param_field("Название маршрута:", "route_name", row, "text")
            
        elif proc_name == "GetTicketStatistics":
            self.create_param_field("Дата начала (YYYY-MM-DD):", "start_date", row, "date")
            row += 1
            self.create_param_field("Дата окончания (YYYY-MM-DD):", "end_date", row, "date")
            
        elif proc_name == "GetPassengersByTrip":
            self.create_param_field("ID рейса:", "trip_id", row, "int")
            
        elif proc_name == "GetLocomotivesForMaintenance":
            # Без параметров
            pass
            
        elif proc_name == "GetRevenueByRoute":
            self.create_param_field("Дата начала (YYYY-MM-DD):", "start_date", row, "date")
            row += 1
            self.create_param_field("Дата окончания (YYYY-MM-DD):", "end_date", row, "date")
            
        elif proc_name == "GetDelayedTrips":
            self.create_param_field("Дата начала (YYYY-MM-DD):", "start_date", row, "date")
            row += 1
            self.create_param_field("Дата окончания (YYYY-MM-DD):", "end_date", row, "date")
            
        elif proc_name == "GetEmployeeStatistics":
            self.create_param_field("ID отдела:", "dept_id", row, "int")
            
        elif proc_name == "GetBaggageInfo":
            self.create_param_field("Номер билета:", "ticket_number", row, "text")
            
        elif proc_name == "GetPopularRoutes":
            self.create_param_field("Количество маршрутов:", "limit_count", row, "int")
            
        elif proc_name == "GetMaintenanceCosts":
            self.create_param_field("Дата начала (YYYY-MM-DD):", "start_date", row, "date")
            row += 1
            self.create_param_field("Дата окончания (YYYY-MM-DD):", "end_date", row, "date")

    def create_param_field(self, label_text, param_name, row, field_type, options=None):
        """Создание поля параметра"""
        tk.Label(self.params_frame, text=label_text, 
                font=("Arial", 10), bg="#F0F0F0").grid(row=row, column=0, sticky="w", pady=2)
        
        if field_type == "combo" and options:
            entry = ttk.Combobox(self.params_frame, values=options, state="readonly", width=25)
        else:
            entry = tk.Entry(self.params_frame, width=28)
        
        entry.grid(row=row, column=1, sticky="w", pady=2, padx=(10, 0))
        self.param_entries[param_name] = entry

    def execute_procedure(self):
        """Выполнение выбранной процедуры"""
        proc_name = self.proc_var.get()
        if not proc_name:
            messagebox.showerror("Ошибка", "Выберите процедуру")
            return
        
        try:
            # Сбор параметров
            params = {}
            for param_name, entry in self.param_entries.items():
                value = entry.get().strip()
                if value:
                    # Преобразование типов
                    if param_name in ["trip_id", "dept_id", "limit_count"]:
                        params[param_name] = int(value) if value else None
                    elif param_name in ["start_date", "end_date"]:
                        params[param_name] = value if value else None
                    else:
                        params[param_name] = value if value else None
                else:
                    params[param_name] = None
            
            print(f"DEBUG: Выполняем процедуру {proc_name} с параметрами: {params}")
            
            # Выполнение процедуры
            data, columns = self.db.call_procedure(proc_name, params)
            
            print(f"DEBUG: Получены данные: {len(data)} записей, колонки: {columns}")
            
            # Очистка предыдущих результатов
            for item in self.result_tree.get_children():
                self.result_tree.delete(item)
            
            if not data:
                self.info_label.config(text="Нет данных для отображения")
                return
            
            # Проверка на ошибку
            if len(columns) == 1 and columns[0] == "Сообщение":
                self.info_label.config(text=f"Ошибка: {data[0][0]}")
                return
            
            # Настройка колонок
            self.result_tree["columns"] = columns
            self.result_tree["show"] = "headings"
            
            for col in columns:
                self.result_tree.heading(col, text=col)
                self.result_tree.column(col, width=120, minwidth=100)
            
            # Заполнение данными
            for row in data:
                self.result_tree.insert("", "end", values=row)
            
            self.info_label.config(text=f"Выполнено успешно. Найдено записей: {len(data)}")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при выполнении процедуры: {e}")
            self.info_label.config(text="Ошибка выполнения процедуры")
