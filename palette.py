from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLineEdit, QListWidget, QListWidgetItem
from PyQt6.QtCore import Qt, pyqtSignal, QEvent
import theme

class CommandPalette(QDialog):
    action_selected = pyqtSignal(str)

    def __init__(self, parent=None, actions=None):
        super().__init__(parent)
        self.actions_list = actions if actions else []
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.Popup)
        
        # Size is set dynamically in showEvent based on parent window size
        colors = theme.get_current_theme()
        self.setStyleSheet(f"""
            QDialog {{
                background-color: {colors['palette_bg']};
                border: 1px solid {colors['palette_border']};
                border-radius: 12px;
            }}
            QLineEdit {{
                background-color: {colors['palette_input_bg']};
                color: {colors['palette_input_fg']};
                border: none;
                padding: 10px;
                font-size: 16px;
                border-radius: 6px;
            }}
            QListWidget {{
                background-color: {colors['palette_bg']};
                color: {colors['palette_list_fg']};
                border: none;
                font-size: 14px;
                outline: none;
            }}
            QListWidget::item {{
                padding: 10px;
                border-radius: 6px;
                color: {colors['palette_list_fg']};
            }}
            QListWidget::item:selected {{
                background-color: {colors['palette_selected']};
                color: {colors['palette_selected_fg']};
            }}
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        
        self.search_box = QLineEdit(self)
        self.search_box.setPlaceholderText("Search actions...")
        self.search_box.textChanged.connect(self.filter_actions)
        self.search_box.installEventFilter(self)
        layout.addWidget(self.search_box)

        self.list_widget = QListWidget(self)
        self.list_widget.itemActivated.connect(self.on_item_activated)
        layout.addWidget(self.list_widget)
        
        self.populate_list(self.actions_list)

    def eventFilter(self, obj, event):
        if obj == self.search_box and event.type() == QEvent.Type.KeyPress:
            key = event.key()
            if key == Qt.Key.Key_Down:
                current = self.list_widget.currentRow()
                if current < self.list_widget.count() - 1:
                    self.list_widget.setCurrentRow(current + 1)
                return True
            elif key == Qt.Key.Key_Up:
                current = self.list_widget.currentRow()
                if current > 0:
                    self.list_widget.setCurrentRow(current - 1)
                return True
            elif key in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                self.on_item_activated(self.list_widget.currentItem())
                return True
            elif key == Qt.Key.Key_Escape:
                self.close()
                return True
        return super().eventFilter(obj, event)

    def populate_list(self, items):
        self.list_widget.clear()
        for item in items:
            list_item = QListWidgetItem(item)
            self.list_widget.addItem(list_item)
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)

    def filter_actions(self, text):
        filtered = [a for a in self.actions_list if text.lower() in a.lower()]
        self.populate_list(filtered)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()
        elif event.key() == Qt.Key.Key_Down:
            current = self.list_widget.currentRow()
            if current < self.list_widget.count() - 1:
                self.list_widget.setCurrentRow(current + 1)
        elif event.key() == Qt.Key.Key_Up:
            current = self.list_widget.currentRow()
            if current > 0:
                self.list_widget.setCurrentRow(current - 1)
        elif event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            self.on_item_activated(self.list_widget.currentItem())
        else:
            super().keyPressEvent(event)

    def on_item_activated(self, item):
        if item:
            self.action_selected.emit(item.text())
            self.close()

    def showEvent(self, event):
        self.search_box.clear()
        self.populate_list(self.actions_list)
        self.search_box.setFocus()
        if self.parent():
            parent_rect = self.parent().geometry()
            # Calculate dynamic size based on parent size
            w = int(parent_rect.width() * 0.85)
            h = int(parent_rect.height() * 0.5)
            # Clamp size to standard range
            w = max(280, min(500, w))
            h = max(180, min(300, h))
            # Ensure palette is never larger than the parent window itself
            w = min(w, parent_rect.width() - 20)
            h = min(h, parent_rect.height() - 20)
            self.setFixedSize(w, h)

            x = parent_rect.x() + (parent_rect.width() - self.width()) // 2
            y = parent_rect.y() + 100
            self.move(x, y)
        super().showEvent(event)
