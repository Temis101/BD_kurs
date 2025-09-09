import tkinter as tk
from tkinter import messagebox
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG, USER_ROLES

class LoginWindow:
    def __init__(self, root, on_login):
        self.root = root
        self.on_login = on_login
        self.root.title("Вход в систему")
        self.root.geometry("300x200")
        
        # Центрирование окна
        self.center_window()
        
        # Создание элементов интерфейса
        tk.Label(root, text="Логин:", font=("Arial", 12)).pack(pady=10)
        self.login_entry = tk.Entry(root, font=("Arial", 12), width=20)
        self.login_entry.pack(pady=5)
        
        tk.Label(root, text="Пароль:", font=("Arial", 12)).pack(pady=10)
        self.password_entry = tk.Entry(root, show="*", font=("Arial", 12), width=20)
        self.password_entry.pack(pady=5)
        
        tk.Button(root, text="Войти", command=self.try_login, 
                 font=("Arial", 12), bg="#4CAF50", fg="white", 
                 width=15, height=2).pack(pady=20)
        
        # Привязка Enter к кнопке входа
        self.root.bind('<Return>', lambda event: self.try_login())

    def center_window(self):
        """Центрирование окна на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def try_login(self):
        login = self.login_entry.get()
        password = self.password_entry.get()

        if not login or not password:
            messagebox.showerror("Ошибка", "Введите логин и пароль")
            return
        
        # Проверка учетных данных
        try:
            # Проверяем, существует ли пользователь в конфигурации
            if login not in USER_ROLES:
                messagebox.showerror("Ошибка", "Пользователь не найден в системе")
                return
            
            # Подключаемся к БД с учетными данными root
            conn = mysql.connector.connect(
                user=DB_CONFIG['user'],
                password=DB_CONFIG['password'],
                host=DB_CONFIG['host'],
                database=DB_CONFIG['database']
            )
            
            # Определение роли пользователя
            role_info = USER_ROLES.get(login, {"name": "Неизвестный пользователь", "permissions": []})
            role = role_info["name"]
            
            # Создаем объект базы данных и передаем его
            from db import Database
            db = Database(conn)
            
            self.on_login(role, db, login)
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка подключения: {e}")