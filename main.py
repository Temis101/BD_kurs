#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Главный файл запуска системы управления железнодорожной станцией
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# Добавление текущей директории в путь для импорта модулей
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from login import LoginWindow
from main_window import MainWindow

def main():
    """Главная функция приложения"""
    try:
        # Создание главного окна
        root = tk.Tk()
        root.withdraw()  # Скрываем главное окно
        
        def on_login(role, db, username):
            """Обработка успешного входа"""
            try:
                print(f"DEBUG: Успешный вход пользователя {username} с ролью {role}")
                print(f"DEBUG: Соединение с БД активно: {db.conn.is_connected()}")
                
                # Закрываем окно входа
                root.destroy()
                
                # Создаем главное окно приложения
                main_root = tk.Tk()
                MainWindow(main_root, db, role, username)
                
                # Обработка закрытия главного окна
                def on_closing():
                    try:
                        db.close()
                    except:
                        pass
                    main_root.destroy()
                    sys.exit(0)
                
                main_root.protocol("WM_DELETE_WINDOW", on_closing)
                main_root.mainloop()
                
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка при запуске приложения: {e}")
                sys.exit(1)
        
        # Создание окна входа
        login_window = tk.Toplevel(root)
        LoginWindow(login_window, on_login)
        
        # Центрирование окна входа
        login_window.update_idletasks()
        width = login_window.winfo_width()
        height = login_window.winfo_height()
        x = (login_window.winfo_screenwidth() // 2) - (width // 2)
        y = (login_window.winfo_screenheight() // 2) - (height // 2)
        login_window.geometry(f'{width}x{height}+{x}+{y}')
        
        # Обработка закрытия окна входа
        def on_login_closing():
            root.destroy()
            sys.exit(0)
        
        login_window.protocol("WM_DELETE_WINDOW", on_login_closing)
        
        # Запуск главного цикла
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("Критическая ошибка", f"Не удалось запустить приложение: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
