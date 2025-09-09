import tkinter as tk
from tkinter import ttk, messagebox

class TableViewer:
    def __init__(self, root, db):
        self.root = root
        self.db = db
        self.root.title("Просмотр таблиц")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Центрирование окна
        self.center_window()
        
        # Получение списка таблиц
        try:
            self.tables = db.get_tables()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось получить список таблиц: {e}")
            self.tables = []
        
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
        header_frame = tk.Frame(self.root, bg="#2E86AB", height=60)
        header_frame.pack(fill="x")
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, text="Просмотр таблиц базы данных", 
                              font=("Arial", 14, "bold"), fg="white", bg="#2E86AB")
        title_label.pack(pady=15)
        
        # Область выбора таблицы
        selection_frame = tk.Frame(self.root, bg="#F0F0F0")
        selection_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(selection_frame, text="Выберите таблицу:", 
                font=("Arial", 12), bg="#F0F0F0").pack(side="left", padx=5)
        
        self.table_var = tk.StringVar()
        if self.tables:
            self.table_var.set(self.tables[0])
        
        self.table_combo = ttk.Combobox(selection_frame, textvariable=self.table_var, 
                                       values=self.tables, state="readonly", width=30)
        self.table_combo.pack(side="left", padx=10)
        self.table_combo.bind("<<ComboboxSelected>>", self.on_table_selected)
        
        # Кнопка обновления
        refresh_btn = tk.Button(selection_frame, text="Обновить", 
                              command=self.refresh_table,
                              font=("Arial", 10), bg="#4CAF50", fg="white")
        refresh_btn.pack(side="left", padx=10)
        
        # Область отображения данных
        data_frame = tk.Frame(self.root)
        data_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Создание Treeview с прокруткой
        self.tree_frame = tk.Frame(data_frame)
        self.tree_frame.pack(fill="both", expand=True)
        
        self.tree = ttk.Treeview(self.tree_frame)
        
        # Вертикальная прокрутка
        v_scrollbar = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=v_scrollbar.set)
        
        # Горизонтальная прокрутка
        h_scrollbar = ttk.Scrollbar(self.tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(xscrollcommand=h_scrollbar.set)
        
        # Размещение элементов
        self.tree.grid(row=0, column=0, sticky="nsew")
        v_scrollbar.grid(row=0, column=1, sticky="ns")
        h_scrollbar.grid(row=1, column=0, sticky="ew")
        
        self.tree_frame.grid_rowconfigure(0, weight=1)
        self.tree_frame.grid_columnconfigure(0, weight=1)
        
        # Информационная панель
        info_frame = tk.Frame(self.root, bg="#E0E0E0", height=40)
        info_frame.pack(fill="x", padx=20, pady=5)
        info_frame.pack_propagate(False)
        
        self.info_label = tk.Label(info_frame, text="", font=("Arial", 10), bg="#E0E0E0")
        self.info_label.pack(pady=10)
        
        # Загрузка первой таблицы
        if self.tables:
            self.load_table(self.tables[0])

    def on_table_selected(self, event):
        """Обработка выбора таблицы"""
        selected_table = self.table_var.get()
        if selected_table:
            self.load_table(selected_table)

    def load_table(self, table_name):
        """Загрузка данных таблицы"""
        try:
            data, columns = self.db.get_table_data(table_name)
            
            # Очистка предыдущих данных
            for item in self.tree.get_children():
                self.tree.delete(item)
            
            # Настройка колонок
            self.tree["columns"] = columns
            self.tree["show"] = "headings"
            
            # Настройка заголовков колонок
            for col in columns:
                self.tree.heading(col, text=col)
                self.tree.column(col, width=120, minwidth=100)
            
            # Заполнение данными
            for row in data:
                self.tree.insert("", "end", values=row)
            
            # Обновление информации
            self.info_label.config(text=f"Таблица: {table_name} | Записей: {len(data)} | Колонок: {len(columns)}")
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить таблицу {table_name}: {e}")
            self.info_label.config(text=f"Ошибка загрузки таблицы {table_name}")

    def refresh_table(self):
        """Обновление текущей таблицы"""
        selected_table = self.table_var.get()
        if selected_table:
            self.load_table(selected_table)
