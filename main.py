import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel

class TravelPlannerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # настройки вікна
        self.setWindowTitle("Сервіс для планування подорожей")
        self.setGeometry(100, 100, 800, 600) 
        
        # перевірка
        self.label = QLabel("Жизнь одна - а дота 2.", self)
        self.label.move(300, 250)
        self.label.resize(200, 50)

if __name__ == '__main__':
    # Ініціалізація
    app = QApplication(sys.argv)
    
    # Створення та відображення вікна
    window = TravelPlannerApp()
    window.show()
    
    # Запуск головного циклу обробки подій
    sys.exit(app.exec())