import sys
import os
from PyQt6.QtWidgets import QApplication, QMainWindow, QSystemTrayIcon, QMenu, QMessageBox
from editor import BoopEditor, resource_path
from PyQt6.QtGui import QIcon, QAction
from PyQt6.QtCore import QTimer
import theme

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        # Setting title to instructional text
        self.setWindowTitle("Press ⌘+B to get started")
        
        # Starting size 480x400 as requested
        self.setGeometry(50, 50, 480, 400)
        
        # Setup system tray icon
        tray_icon_path = resource_path(os.path.join("data", "tray_icon.png"))
        self.tray_icon = QSystemTrayIcon(QIcon(tray_icon_path), self)
        self.tray_icon.setToolTip("Zer Application")
        
        # Create context menu for tray icon
        tray_menu = QMenu()
        open_action = QAction("Открыть Zer")
        open_action.triggered.connect(self.show)
        tray_menu.addAction(open_action)
        
        generate_action = QAction("Сгенерировать билет")
        generate_action.triggered.connect(self.generate_ticket)
        tray_menu.addAction(generate_action)
        
        settings_action = QAction("Настройки напоминаний")
        settings_action.triggered.connect(self.open_settings)
        tray_menu.addAction(settings_action)
        
        tray_menu.addSeparator()
        quit_action = QAction("Выйти")
        quit_action.triggered.connect(QApplication.quit)
        tray_menu.addAction(quit_action)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
        
        # Connect notification click
        self.tray_icon.messageClicked.connect(self.show)
        
        # Setup periodic reminder timer (default 2 hours)
        self.reminder_timer = QTimer(self)
        self.reminder_timer.setInterval(2 * 60 * 60 * 1000)  # 2 hours in ms
        self.reminder_timer.timeout.connect(self.show_notification)
        self.reminder_timer.start()
        
        self.editor_widget = BoopEditor(self)
        self.setCentralWidget(self.editor_widget)
        
        colors = theme.get_current_theme()
        self.setStyleSheet(f"""
            QMainWindow {{
                background-color: {colors['window_bg']};
            }}
        """)

    def generate_ticket(self):
        """Generate a new ticket (placeholder implementation)."""
        QMessageBox.information(self, "Билет", "Сгенерирован новый билет.")

    def open_settings(self):
        """Open reminder settings (placeholder implementation)."""
        QMessageBox.information(self, "Настройки", "Настройки напоминаний пока не реализованы.")

    def show_notification(self):
        """Show a motivational notification."""
        self.tray_icon.showMessage(
            "Zer: Время алгоритмов! 💻",
            "Пора разобрать свежий билет. Нажми, чтобы открыть задачу."
        )

    def closeEvent(self, event):
        """Override close to hide window and keep app in tray."""
        event.ignore()
        self.hide()
        self.tray_icon.showMessage("Zer скрыт", "Приложение свернуто в трей.")

def main():
    app = QApplication(sys.argv)
    
    # Enable quit on last window close to keep tray alive
    app.setQuitOnLastWindowClosed(False)

    # Fusion style often works best with custom dark stylesheets cross-platform
    app.setStyle("Fusion")
    
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
