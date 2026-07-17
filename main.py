import sys
import json
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, QListWidget, QMessageBox)
from PyQt6.QtCore import Qt

class TravelPlannerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Планувальник маршрутів")
        self.setGeometry(100, 100, 700, 700)

        # ДОДАЄМО ДИЗАЙН (QSS) ІЗ ГРАДІЄНТОМ
        self.setStyleSheet("""
            QMainWindow {
                /* М'який небесно-блакитний градієнт */
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #a1c4fd, stop:1 #c2e9fb);
            }
            QWidget#centralWidget {
                background: transparent;
            }
            QLabel {
                font-size: 14px;
                color: #2c3e50;
                font-family: 'Segoe UI', Arial, sans-serif;
                background: transparent;
            }
            QLabel b {
                color: #1a5276;
                font-size: 16px;
            }
            QLineEdit {
                padding: 8px;
                font-size: 14px;
                border: 2px solid #ffffff;
                border-radius: 6px;
                background-color: rgba(255, 255, 255, 0.85); /* Напівпрозорий білий */
                color: #34495e;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
                background-color: #ffffff;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                font-weight: bold;
                font-size: 14px;
                padding: 10px;
                border-radius: 6px;
                border: none;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #1c6ea4;
            }
            QPushButton#saveButton {
                background-color: #27ae60;
            }
            QPushButton#saveButton:hover {
                background-color: #2ecc71;
            }
            QPushButton#loadButton {
                background-color: #e67e22;
            }
            QPushButton#loadButton:hover {
                background-color: #f39c12;
            }
            QListWidget {
                font-size: 14px;
                padding: 8px;
                border: 2px solid #ffffff;
                border-radius: 6px;
                background-color: rgba(255, 255, 255, 0.85); /* Напівпрозорий білий */
                color: #2c3e50;
            }
            QListWidget::item {
                padding: 6px;
                border-bottom: 1px solid rgba(0, 0, 0, 0.05);
            }
            QListWidget::item:selected {
                background-color: #3498db;
                color: white;
                border-radius: 4px;
            }
        """)

        self.central_widget = QWidget()
        self.central_widget.setObjectName("centralWidget") # Важливо для прозорості
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setSpacing(15)

        # 1. Блок маршруту
        route_layout = QHBoxLayout()
        self.start_label = QLabel("Звідки:")
        self.start_input = QLineEdit()
        self.end_label = QLabel("Куди:")
        self.end_input = QLineEdit()
        
        route_layout.addWidget(self.start_label)
        route_layout.addWidget(self.start_input)
        route_layout.addWidget(self.end_label)
        route_layout.addWidget(self.end_input)

        # 2. Блок транспорту та тривалості
        transport_layout = QHBoxLayout()
        self.travel_cost_label = QLabel("Вартість доїзду (грн):")
        self.travel_cost_input = QLineEdit()
        self.days_label = QLabel("Кількість днів проживання:")
        self.days_input = QLineEdit("1")

        transport_layout.addWidget(self.travel_cost_label)
        transport_layout.addWidget(self.travel_cost_input)
        transport_layout.addWidget(self.days_label)
        transport_layout.addWidget(self.days_input)

        # 3. Блок щоденних витрат
        daily_layout = QHBoxLayout()
        self.hotel_label = QLabel("Житло (/день):")
        self.hotel_input = QLineEdit()
        self.food_label = QLabel("Їжа (/день):")
        self.food_input = QLineEdit()
        self.fun_label = QLabel("Розваги (/день):")
        self.fun_input = QLineEdit()

        daily_layout.addWidget(self.hotel_label)
        daily_layout.addWidget(self.hotel_input)
        daily_layout.addWidget(self.food_label)
        daily_layout.addWidget(self.food_input)
        daily_layout.addWidget(self.fun_label)
        daily_layout.addWidget(self.fun_input)

        # 4. Кнопки керування
        self.add_button = QPushButton("Розрахувати та додати маршрут")
        self.add_button.clicked.connect(self.calculate_and_add)
        
        self.save_button = QPushButton("Зберегти всі маршрути (JSON)")
        self.save_button.setObjectName("saveButton")
        self.save_button.clicked.connect(self.save_data)
        
        self.load_button = QPushButton("Завантажити збережені маршрути (JSON)")
        self.load_button.setObjectName("loadButton")
        self.load_button.clicked.connect(self.load_data)

        # 5. Списки та підсумки
        self.route_list = QListWidget()
        self.total_budget = 0
        self.budget_label = QLabel("<b>Загальний бюджет усіх поїздок: 0 грн</b>")
        self.budget_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.budget_label.setStyleSheet("font-size: 18px; color: #c0392b; padding: 10px; background: rgba(255,255,255,0.6); border-radius: 8px;")
        
        self.route_data = []

        # Додаємо все на головний екран
        self.main_layout.addWidget(QLabel("<b>📍 Параметри маршруту:</b>"))
        self.main_layout.addLayout(route_layout)
        self.main_layout.addLayout(transport_layout)
        
        self.main_layout.addWidget(QLabel("<b>☕ Витрати на день у місті призначення (грн):</b>"))
        self.main_layout.addLayout(daily_layout)
        
        self.main_layout.addWidget(self.add_button)
        self.main_layout.addWidget(QLabel("<b>✈️ Збережені варіанти подорожей:</b>"))
        self.main_layout.addWidget(self.route_list)
        self.main_layout.addWidget(self.budget_label)
        
        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.save_button)
        buttons_layout.addWidget(self.load_button)
        self.main_layout.addLayout(buttons_layout)

    def calculate_and_add(self):
        start_city = self.start_input.text().strip()
        end_city = self.end_input.text().strip()
        
        if not start_city or not end_city:
            QMessageBox.warning(self, "Помилка", "Введіть початкове та кінцеве місто!")
            return

        try:
            travel_cost = float(self.travel_cost_input.text().strip() or 0)
            days = int(self.days_input.text().strip() or 1)
            hotel = float(self.hotel_input.text().strip() or 0)
            food = float(self.food_input.text().strip() or 0)
            fun = float(self.fun_input.text().strip() or 0)

            stay_cost = days * (hotel + food + fun)
            total_trip_cost = travel_cost + stay_cost

            display_text = f"🛣️ {start_city} ➔ {end_city} ({days} дн.) | Доїзд: {travel_cost} грн | Проживання: {stay_cost} грн | Разом: {total_trip_cost} грн"
            self.route_list.addItem(display_text)

            self.total_budget += total_trip_cost
            self.budget_label.setText(f"<b>Загальний бюджет усіх поїздок: {self.total_budget} грн</b>")

            self.route_data.append({
                "start_city": start_city,
                "end_city": end_city,
                "days": days,
                "travel_cost": travel_cost,
                "daily_expenses": {"hotel": hotel, "food": food, "fun": fun},
                "total_trip_cost": total_trip_cost
            })

            self.start_input.clear()
            self.end_input.clear()
            self.travel_cost_input.clear()
            self.days_input.setText("1")
            self.hotel_input.clear()
            self.food_input.clear()
            self.fun_input.clear()

        except ValueError:
            QMessageBox.warning(self, "Помилка", "Перевірте правильність введених чисел!")

    def save_data(self):
        with open("route_data.json", "w", encoding="utf-8") as file:
            json.dump(self.route_data, file, ensure_ascii=False, indent=4)
        QMessageBox.information(self, "Успіх", "Маршрути збережено в файл route_data.json!")

    def load_data(self):
        try:
            with open("route_data.json", "r", encoding="utf-8") as file:
                self.route_data = json.load(file)
            
            self.route_list.clear()
            self.total_budget = 0
            
            for item in self.route_data:
                display_text = f"🛣️ {item['start_city']} ➔ {item['end_city']} ({item['days']} дн.) | Доїзд: {item['travel_cost']} грн | Разом: {item['total_trip_cost']} грн"
                self.route_list.addItem(display_text)
                self.total_budget += item['total_trip_cost']
                
            self.budget_label.setText(f"<b>Загальний бюджет усіх поїздок: {self.total_budget} грн</b>")
            QMessageBox.information(self, "Успіх", "Дані завантажено з файлу!")
        except FileNotFoundError:
            QMessageBox.warning(self, "Помилка", "Файл збереження не знайдено.")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = TravelPlannerApp()
    window.show()
    sys.exit(app.exec())