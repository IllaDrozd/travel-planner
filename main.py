import sys
import json
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, QListWidget, QMessageBox)

class TravelPlannerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Сервіс для планування подорожей")
        self.setGeometry(100, 100, 600, 550)

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)

        # Елементи введення
        self.city_label = QLabel("Назва міста:")
        self.city_input = QLineEdit()
        self.cost_label = QLabel("Витрати (грн):")
        self.cost_input = QLineEdit()

        # Кнопки
        self.add_button = QPushButton("Додати до маршруту")
        self.add_button.clicked.connect(self.add_destination)
        
        self.save_button = QPushButton("Зберегти маршрут (JSON)")
        self.save_button.clicked.connect(self.save_data)
        
        self.load_button = QPushButton("Завантажити маршрут (JSON)")
        self.load_button.clicked.connect(self.load_data)

        # ліст
        self.route_list = QListWidget()
        self.total_budget = 0
        self.budget_label = QLabel("Загальний бюджет поїздки: 0 грн")
        
        # Вн список
        self.route_data = []

        # ура  віджет
        self.main_layout.addWidget(self.city_label)
        self.main_layout.addWidget(self.city_input)
        self.main_layout.addWidget(self.cost_label)
        self.main_layout.addWidget(self.cost_input)
        self.main_layout.addWidget(self.add_button)
        self.main_layout.addWidget(QLabel("Ваш маршрут:"))
        self.main_layout.addWidget(self.route_list)
        self.main_layout.addWidget(self.budget_label)
        self.main_layout.addWidget(self.save_button)
        self.main_layout.addWidget(self.load_button)

    def add_destination(self):
        city = self.city_input.text().strip()
        cost_text = self.cost_input.text().strip()

        if not city or not cost_text:
            QMessageBox.warning(self, "Помилка", "Заповніть всі поля!")
            return

        try:
            cost = float(cost_text)
            self.route_list.addItem(f"{city} — {cost} грн")
            self.total_budget += cost
            self.budget_label.setText(f"Загальний бюджет поїздки: {self.total_budget} грн")
            
            # сейвимся
            self.route_data.append({"city": city, "cost": cost})
            
            self.city_input.clear()
            self.cost_input.clear()
        except ValueError:
            QMessageBox.warning(self, "Помилка", "Витрати мають бути числовим значенням!")

    def save_data(self):
        with open("route_data.json", "w", encoding="utf-8") as file:
            json.dump(self.route_data, file, ensure_ascii=False, indent=4)
        QMessageBox.information(self, "Успіх", "Дані успішно збережено у файл route_data.json!")

    def load_data(self):
        try:
            with open("route_data.json", "r", encoding="utf-8") as file:
                self.route_data = json.load(file)
            
            self.route_list.clear()
            self.total_budget = 0
            
            for item in self.route_data:
                self.route_list.addItem(f"{item['city']} — {item['cost']} грн")
                self.total_budget += item['cost']
                
            self.budget_label.setText(f"Загальний бюджет поїздки: {self.total_budget} грн")
            QMessageBox.information(self, "Успіх", "Дані завантажено!")
        except FileNotFoundError:
            QMessageBox.warning(self, "Помилка", "Файл збереження не знайдено. Спочатку збережіть маршрут.")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TravelPlannerApp()
    window.show()
    sys.exit(app.exec())