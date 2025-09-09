import tkinter as tk
from tkinter import ttk
from table_viewer import TableViewer
from procedures import ProceduresWindow
from visualization import VisualizationsWindow

class MainWindow:
    def __init__(self, root, db, role, username):
        self.root = root
        self.db = db
        self.role = role
        self.username = username
        self.root.title(f"Железнодорожная станция - {role}")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        # Центрирование окна
        self.center_window()
        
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

    def create_widgets(self):
        """Создание элементов интерфейса"""
        # Заголовок
        header_frame = tk.Frame(self.root, bg="#2E86AB", height=80)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Система управления железнодорожной станцией", 
                              font=("Arial", 16, "bold"), fg="white", bg="#2E86AB")
        title_label.pack(pady=20)
        
        # Информация о пользователе
        user_info = tk.Label(header_frame, text=f"Пользователь: {self.username} | Роль: {self.role}", 
                           font=("Arial", 10), fg="white", bg="#2E86AB")
        user_info.pack()
        
        # Основная область
        main_frame = tk.Frame(self.root, bg="#F0F0F0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Кнопки функций
        buttons_frame = tk.Frame(main_frame, bg="#F0F0F0")
        buttons_frame.pack(pady=20)
        
        # Кнопка просмотра таблиц
        tables_btn = tk.Button(buttons_frame, text="Просмотр таблиц", 
                              command=self.open_tables,
                              font=("Arial", 12), bg="#4CAF50", fg="white",
                              width=20, height=2)
        tables_btn.pack(side="left", padx=10)
        
        # Кнопка выполнения процедур
        procedures_btn = tk.Button(buttons_frame, text="Выполнить процедуру", 
                                 command=self.open_procedures,
                                 font=("Arial", 12), bg="#2196F3", fg="white",
                                 width=20, height=2)
        procedures_btn.pack(side="left", padx=10)
        
        # Кнопка визуализации
        viz_btn = tk.Button(buttons_frame, text="Визуализация данных", 
                           command=self.open_visualizations,
                           font=("Arial", 12), bg="#FF9800", fg="white",
                           width=20, height=2)
        viz_btn.pack(side="left", padx=10)
        
        # Кнопка выхода
        exit_btn = tk.Button(buttons_frame, text="Выход", 
                           command=self.root.quit,
                           font=("Arial", 12), bg="#F44336", fg="white",
                           width=20, height=2)
        exit_btn.pack(side="left", padx=10)
        
        # Область информации
        info_frame = tk.LabelFrame(main_frame, text="Информация о системе", 
                                 font=("Arial", 12, "bold"), bg="#F0F0F0")
        info_frame.pack(fill="both", expand=True, pady=20)
        
        info_text = tk.Text(info_frame, height=10, font=("Arial", 10), 
                           wrap="word", state="disabled", bg="white")
        info_text.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Заполнение информации
        info_content = f"""
Добро пожаловать в систему управления железнодорожной станцией!

Ваша роль: {self.role}

Доступные функции:
• Просмотр таблиц - просмотр всех данных в базе данных
• Выполнение процедур - выполнение аналитических запросов
• Визуализация данных - построение графиков и диаграмм

Система включает в себя следующие основные модули:
• Управление персоналом (работники, отделы, бригады)
• Управление подвижным составом (локомотивы, техосмотр)
• Управление маршрутами и расписанием
• Продажа билетов и работа с пассажирами
• Финансовая отчетность

Для начала работы выберите нужную функцию из меню выше.
        """
        
        info_text.config(state="normal")
        info_text.insert("1.0", info_content)
        info_text.config(state="disabled")

    def open_tables(self):
        """Открыть окно просмотра таблиц"""
        table_window = tk.Toplevel(self.root)
        TableViewer(table_window, self.db)

    def open_procedures(self):
        """Открыть окно выполнения процедур"""
        proc_window = tk.Toplevel(self.root)
        ProceduresWindow(proc_window, self.db, self.role, self.username)

    def open_visualizations(self):
        """Открыть окно визуализации"""
        viz_window = tk.Toplevel(self.root)
        VisualizationsWindow(viz_window, self.db, self.role)
