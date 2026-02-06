import tkinter as tk
from tkinter import messagebox
import numpy as np
import json
import random 
import matplotlib
from matplotlib import pyplot as plt
import os

from main_func import *

matplotlib.use('TkAgg')

class Frontend:    
    def __init__(self, master):
        self.master = master
        master.title("Скользящее резервирование")
        master.geometry("800x500")  # Устанавливаем фиксированный размер окна
        self.master.configure(bg="#333333")  # темно-серый цвет фона

        self.title_label = tk.Label(master, text="Оценка эффективности\nскользящего резервирования\nрадиоэлектронных средств", font=("Helvetica", 24), bg="#333333", fg="#FFFFFF") 
        self.title_label.pack(pady=20)

        self.start_button = tk.Button(master, text="Начать тестирование", command=self.start_test, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")  # зеленый цвет кнопки и белый цвет текста
        self.start_button.pack(pady=20)

        self.questions = self.load_questions() # Загружаем вопросы
        self.current_question = 0
        self.user_answers = []
        
        self.time_entry = None

    def load_questions(self):
        with open(os.path.join(os.path.dirname(__file__), 'test_data.json'), 'r', encoding='utf-8') as file:
            data = json.load(file)
            return random.sample(data['questions'], 5)

    def start_test(self):
        self.title_label.pack_forget()
        self.start_button.pack_forget()
        self.show_question()

    def show_question(self):
        if self.current_question < len(self.questions): # Если есть ещё вопросы 
            self.question = self.questions[self.current_question]

            self.question_label = tk.Label(self.master, text=self.question["question"], font=("Helvetica", 16), bg="#333333", fg="#FFFFFF")
            self.question_label.pack(pady=15)

            self.options = random.sample(self.question["options"], len(self.question["options"]))
            self.var = tk.StringVar()

            self.option_buttons = []
            # Создаем кнопки
            for option in self.options:
                button = tk.Radiobutton(self.master, text=option, variable=self.var, value=option, font=("Helvetica", 14), bg="#333333", fg="#FFFFFF", selectcolor="#696969")
                button.pack(anchor='w')
                self.option_buttons.append(button)

            self.next_button = tk.Button(self.master, text="Следующий вопрос", command=self.next_question, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")
            self.next_button.pack(pady=20)
        else:
            self.show_result()

    def next_question(self):
        # Сохраняем ответ пользователя
        selected_answer = self.var.get()
        if selected_answer:
            self.user_answers.append(selected_answer)
            self.current_question += 1
            self.clear_question()
            self.show_question()

    def clear_question(self):
        # Удаляем все виджеты из окна теста
        self.question_label.pack_forget()
        for button in self.option_buttons: 
            button.pack_forget()
        self.next_button.pack_forget()


    def show_result(self):
        self.clear_question()
        correct_count = sum(1 for i in range(5) if self.user_answers[i] == self.questions[i]["correct"])
    
        self.result_label = tk.Label(self.master, text=f"Тест пройден: {correct_count}/5", font=("Helvetica", 24), bg="#333333", fg="#FFFFFF")
        self.result_label.pack(pady=20)
    
        # Создаем кнопку "Начать заново"
        if correct_count == 5:
            self.result_button = tk.Button(self.master, text="Перейти к расчетам", command=self.calculate_window, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")
            self.result_button.pack(pady=20)
        else:
            self.result_button = tk.Button(self.master, text="Начать заново", command=self.restart_test, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")
            self.result_button.pack(pady=20)
    
    def restart_test(self):
        # Удаляем все виджеты из окна теста
        self.result_label.pack_forget()
        self.result_button.pack_forget()
        self.user_answers = []
        self.current_question = 0
        self.questions = self.load_questions() # Обновляем вопросы
        self.show_question()

    def calculate_window(self):
        # Удаляем все виджеты из окна теста
        for widget in self.master.winfo_children():
            widget.destroy()
    
        # Создаем фрейм для кнопок
        self.button_frame = tk.Frame(self.master, bg="#333333")
        self.button_frame.pack()
    
        # Первая пара кнопок
        self.loaded_button = tk.Button(self.button_frame, text="Нагруженный", command=lambda: self.button_click("loaded"), font=("Helvetica", 15), bg="#008000", fg="#FFFFFF")
        self.loaded_button.pack(side=tk.LEFT, pady=10)

        self.not_loaded_button = tk.Button(self.button_frame, text="Ненагруженный", command=lambda: self.button_click("not_loaded"), font=("Helvetica", 15), bg="#008000", fg="#FFFFFF")
        self.not_loaded_button.pack(side=tk.LEFT, pady=10)

        # Вторая пара кнопок
        self.second_button_frame = tk.Frame(self.master, bg="#333333")
        self.second_button_frame.pack()

        self.one_nth_button = tk.Button(self.second_button_frame, text="1/n", command=lambda: self.button_click("one_nth"), font=("Helvetica", 15), bg="#008000", fg="#FFFFFF")
        self.one_nth_button.pack(side=tk.LEFT)

        self.two_third_button = tk.Button(self.second_button_frame, text="2/3", command=lambda: self.button_click("two_third"), font=("Helvetica", 15), bg="#008000", fg="#FFFFFF")
        self.two_third_button.pack(side=tk.LEFT)

        # Создаем фрейм для ввода данных
        self.input_frame = tk.Frame(self.master, bg="#333333")
        self.input_frame.pack()
    
        # Кнопки расчета и построения графика
        self.calculate_button = tk.Button(self.master, text="Рассчитать", command=self.calculate, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")
        self.calculate_button.pack(side=tk.BOTTOM, pady=10)
    
        self.graph_button = tk.Button(self.master, text="Построить график", command=self.make_graph, font=("Helvetica", 16), bg="#008000", fg="#FFFFFF")
        self.graph_button.pack(side=tk.BOTTOM)
    
        self.button_state = {"loaded": False, "not_loaded": False, "one_nth": False, "two_third": False}
    
        # Создаем меню
        self.menubar = tk.Menu(self.master)
        self.master.config(menu=self.menubar)
    
        # Создаем пункт меню "Справка"
        self.help_menu = tk.Menu(self.menubar, tearoff=0)
        self.menubar.add_cascade(label="Справка", menu=self.help_menu)
        self.help_menu.add_command(label="О расчете надежности", command=self.show_help)
    
    # Метод для отображения справки
    def show_help(self):
        help_text = "Данное окно предназначено для расчета надежности системы.\n" \
                    "Выберите тип резервирования (Нагруженный\\Ненагруженный) и кратность (1/n \\ 2/3).\n" \
                    "В качестве разделителя целой и десятичной частей числа используйте точку (пример: 0.256).\n"\
                    "Все входные параметры должны быть положительными числами (ноль вписать нельзя).\n"\
                    "Число элементов системы и количество проводимых экспериментов должны быть целыми числами.\n"\
                    "После этого введите необходимые данные и нажмите кнопку 'Рассчитать'.\n" \
                    "Выполнил: Кириленко Дмитрий" \
                    
        tk.messagebox.showinfo("О расчете надежности", help_text)

    def button_click(self, button):
        if button == "loaded":
            self.loaded_button.config(bg="#00FF00") 
            self.not_loaded_button.config(bg="#008000") 
            self.button_state["loaded"] = True
            self.button_state["not_loaded"] = False
        elif button == "not_loaded":
            self.not_loaded_button.config(bg="#00FF00")
            self.loaded_button.config(bg="#008000")
            self.button_state["loaded"] = False
            self.button_state["not_loaded"] = True
        elif button == "one_nth":
            self.one_nth_button.config(bg="#00FF00")
            self.two_third_button.config(bg="#008000")
            self.button_state["one_nth"] = True
            self.button_state["two_third"] = False
        elif button == "two_third":
            self.two_third_button.config(bg="#00FF00")
            self.one_nth_button.config(bg="#008000")
            self.button_state["one_nth"] = False
            self.button_state["two_third"] = True
    
        self.input_frame.pack_forget()
        self.input_frame = tk.Frame(self.master, bg="#333333")
        self.input_frame.pack(pady=10)
    
        if self.button_state["loaded"] and self.button_state["one_nth"]: # Нагруженный резерв с кратносьтью 1/n
            self.label = tk.Label(self.input_frame, text="Нагруженный резерв с кратносьтью 1/n", font=("Helvetica", 16), bg="#333333", fg="#FFFFFF")
            self.label.pack(pady=10)
            self.time_label = tk.Label(self.input_frame, text="Время", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.time_label.pack()
            self.time_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.time_entry.pack(pady=5)
            self.elements_failuare_rate_label = tk.Label(self.input_frame, text="Интенсивность отказа элемента", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.elements_failuare_rate_label.pack()
            self.elements_failuare_rate_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.elements_failuare_rate_entry.pack(pady=5)
            self.n_label = tk.Label(self.input_frame, text="Количество осовных элементов", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.n_label.pack()
            self.n_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.n_entry.pack(pady=5)
        elif self.button_state["loaded"] and self.button_state["two_third"]: # Нагруженный резерв с кратносьтью 2/3
            self.label = tk.Label(self.input_frame, text="Нагруженный резерв с кратносьтью 2/3", font=("Helvetica", 16), bg="#333333", fg="#FFFFFF")
            self.label.pack(pady=10)
            self.time_label = tk.Label(self.input_frame, text="Время", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.time_label.pack()
            self.time_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.time_entry.pack(pady=5)
            self.elements_failuare_rate_label = tk.Label(self.input_frame, text="Интенсивность отказа элемента", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.elements_failuare_rate_label.pack()
            self.elements_failuare_rate_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.elements_failuare_rate_entry.pack(pady=5)
        elif self.button_state["not_loaded"] and self.button_state["one_nth"]: # Ненагруженный резерв с кратносьтью 1/n
            self.label = tk.Label(self.input_frame, text="Ненагруженный резерв с кратносьтью 1/n", font=("Helvetica", 16), bg="#333333", fg="#FFFFFF")
            self.label.pack(pady=10)
            self.time_label = tk.Label(self.input_frame, text="Время", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.time_label.pack()
            self.time_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.time_entry.pack(pady=5)
            self.elements_failuare_rate_label = tk.Label(self.input_frame, text="Интенсивность отказа элемента", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.elements_failuare_rate_label.pack()
            self.elements_failuare_rate_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.elements_failuare_rate_entry.pack(pady=5)
            self.n_label = tk.Label(self.input_frame, text="Количество осовных элементов", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.n_label.pack()
            self.n_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.n_entry.pack(pady=5)
        elif self.button_state["not_loaded"] and self.button_state["two_third"]: # Ненагруженный резерв с кратносьтью 2/3
            self.label = tk.Label(self.input_frame, text="Ненагруженный резерв с кратностью 2/3", font=("Helvetica", 16), bg="#333333", fg="#FFFFFF")
            self.label.pack(pady=10)
            self.time_label = tk.Label(self.input_frame, text="Время", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.time_label.pack()
            self.time_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.time_entry.pack(pady=5)
            self.elements_failuare_rate_label = tk.Label(self.input_frame, text="Интенсивность отказа элемента", font=("Helvetica", 12), bg="#333333", fg="#FFFFFF")
            self.elements_failuare_rate_label.pack()
            self.elements_failuare_rate_entry = tk.Entry(self.input_frame, font=("Helvetica", 12))
            self.elements_failuare_rate_entry.pack(pady=5)
   
    def calculate(self):
         # Удаляем старый результат
        try:
            self.result_label.pack_forget()
            self.error_label.pack_forget()
        except AttributeError:
            pass
        self.error_label = tk.Label(self.input_frame, text="Введите корректные значения", font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")
        if self.button_state["loaded"] and self.button_state["one_nth"]:
            try:
                time = float(self.time_entry.get())
                elements_failuare_rate = float(self.elements_failuare_rate_entry.get())
                n = float(self.n_entry.get())
                result = round(fr_one_nth_loaded(elements_failuare_rate, time,  n), 8)
                self.result_label = tk.Label(self.input_frame, text="Результат: " + str(result), font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")
                self.result_label.pack()
            except:
                self.error_label.pack()
        elif self.button_state["loaded"] and self.button_state["two_third"]:
            try:
                time = float(self.time_entry.get())
                elements_failuare_rate = float(self.elements_failuare_rate_entry.get())
                result = round(fr_two_third_loaded(elements_failuare_rate, time), 8)
                self.result_label = tk.Label(self.input_frame, text="Результат: " + str(result), font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")
                self.result_label.pack()
            except:
                self.error_label.pack()
        elif self.button_state["not_loaded"] and self.button_state["one_nth"]:
            try:
                time = float(self.time_entry.get())
                elements_failuare_rate = float(self.elements_failuare_rate_entry.get())
                n = float(self.n_entry.get())
                result = round(fr_one_nth_not_loaded(elements_failuare_rate, time, n), 8)
                self.result_label = tk.Label(self.input_frame, text="Результат: " + str(result), font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")
                self.result_label.pack()
            except:
                self.error_label.pack()
        elif self.button_state["not_loaded"] and self.button_state["two_third"]:
            try:
                time = float(self.time_entry.get())
                elements_failuare_rate = float(self.elements_failuare_rate_entry.get())
                result = round(fr_two_third_not_loaded(elements_failuare_rate, time), 8)
                self.result_label = tk.Label(self.input_frame, text="Результат: " + str(result), font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")
                self.result_label.pack()
            except:
                self.error_label.pack()
    
    def make_graph(self):
        self.error_flag = 0

        # Удаляем старый результат
        try:
            self.error_label.pack_forget()
        except AttributeError:
            pass
        
        self.error_label = tk.Label(self.input_frame, text="Введите корректные значения", font=("Helvetica", 14), bg="#333333", fg="#FFFFFF")

        try:
            time_max = float(self.time_entry.get())
            time = np.linspace(0, time_max, 1000)
            elements_failuare_rate = float(self.elements_failuare_rate_entry.get())
            n = None
        except:
            self.error_label.pack()
            self.error_flag = 1

        if self.button_state["loaded"] and self.button_state["one_nth"]:
            try:
                n = int(self.n_entry.get())
                fr = [fr_one_nth_loaded(elements_failuare_rate, t, n) for t in time]
                plt.close()
                plt.plot(time, fr)
                plt.title(f'Зависимость интенсивности отказа от времени (нагруженный 1/{n})')
            except:
                self.error_label.pack()
                self.error_flag = 1

        elif self.button_state["loaded"] and self.button_state["two_third"]:
            try:
                fr = [fr_two_third_loaded(elements_failuare_rate, t) for t in time]
                plt.close()
                plt.plot(time, fr)
                plt.title('Зависимость интенсивности отказа от времени (нагруженный 2/3)')
            except:
                self.error_label.pack()
                self.error_flag = 1
        elif self.button_state["not_loaded"] and self.button_state["one_nth"]:
            try:
                n = int(self.n_entry.get())
                fr = [fr_one_nth_not_loaded(elements_failuare_rate, t, n) for t in time]
                plt.close()
                plt.plot(time, fr)
                plt.title(f'Зависимость интенсивности отказа от времени (ненагруженный 1/{n})')
            except:
                self.error_label.pack()
                self.error_flag = 1
        elif self.button_state["not_loaded"] and self.button_state["two_third"]:
            try:
                fr = [fr_two_third_not_loaded(elements_failuare_rate, t) for t in time]
                plt.close()
                plt.plot(time, fr)
                plt.title('Зависимость интенсивности отказа от времени (ненагруженный 2/3)')
            except:
                self.error_label.pack()
                self.error_flag = 1
        
        if self.error_flag == 0:
            plt.grid(True)
            plt.xlabel('Время (часы)')
            plt.ylabel('Интенсивность отказа (1/час)')
            plt.show()
        elif self.error_flag == 1:
            pass

# Запускаем приложение
if __name__ == "__main__":
    root = tk.Tk()
    test_app = Frontend(root)
    root.mainloop()