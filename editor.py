from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPlainTextEdit, QSplitter, QTextEdit, QPushButton, QFrame, QLabel, QHBoxLayout, QTextBrowser
from PyQt6.QtGui import QFont, QKeySequence, QShortcut, QPainter, QColor, QTextFormat, QTextCursor, QFontDatabase, QPalette, QPixmap
from PyQt6.QtCore import Qt, QProcess, QRect, QSize, pyqtSignal, QEvent, QPropertyAnimation, QEasingCurve, QParallelAnimationGroup
from highlighter import UniversalHighlighter
from palette import CommandPalette
import actions
import theme
import os
import sys

_fonts_loaded = False

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

def load_custom_fonts():
    global _fonts_loaded
    if _fonts_loaded:
        return
    reg_path = resource_path(os.path.join('fonts', 'JetBrainsMono-Regular.ttf'))
    ital_path = resource_path(os.path.join('fonts', 'JetBrainsMono-Italic.ttf'))
    if os.path.exists(reg_path):
        QFontDatabase.addApplicationFont(reg_path)
    if os.path.exists(ital_path):
        QFontDatabase.addApplicationFont(ital_path)
    _fonts_loaded = True

def get_best_font():
    load_custom_fonts()
    # Priority list of beautiful, clean programming fonts
    candidates = ["JetBrains Mono", "SF Mono", "Fira Code", "Menlo", "Monaco", "Courier New"]
    available = QFontDatabase.families()
    for font in candidates:
        if font in available:
            return font
    return "monospace"

def get_scrollbar_qss(colors):
    return f"""
        QScrollBar {{
            border: none;
            background: transparent;
        }}
        QScrollBar:vertical {{
            width: 6px;
        }}
        QScrollBar:horizontal {{
            height: 6px;
        }}
        QScrollBar::handle {{
            background: {colors['sb_handle']};
            border-radius: 3px;
        }}
        QScrollBar::handle:vertical {{
            min-height: 20px;
        }}
        QScrollBar::handle:horizontal {{
            min-width: 20px;
        }}
        QScrollBar::handle:hover {{
            background: {colors['sb_handle_hover']};
        }}
        QScrollBar::add-line, QScrollBar::sub-line {{
            border: none;
            background: none;
            width: 0px;
            height: 0px;
        }}
        QScrollBar::up-arrow, QScrollBar::down-arrow, QScrollBar::left-arrow, QScrollBar::right-arrow {{
            border: none;
            background: none;
        }}
        QScrollBar::add-page, QScrollBar::sub-page {{
            background: none;
        }}
    """

class TaskSidebar(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.editor_widget = parent
        self.setObjectName("TaskSidebar")
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.theme_colors = theme.get_current_theme()
        self.setMaximumWidth(0)
        self.setMinimumWidth(0)
        self.hide() # Initially hidden
        
        # Stylesheet
        colors = self.theme_colors
        self.setStyleSheet(f"""
            QWidget#TaskSidebar {{
                background-color: {colors['palette_bg']};
                border-left: 1px solid {colors['output_border']};
            }}
            QLabel {{
                color: {colors['palette_input_fg']};
            }}
        """)
        
        # Main layout
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(15, 15, 15, 15)
        self.layout.setSpacing(10)
        
        # Header layout (Title + Refresh + Close Button)
        header_layout = QHBoxLayout()
        self.title_label = QLabel("Exam Ticket Details")
        self.title_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        
        self.refresh_btn = QPushButton("↻")
        self.refresh_btn.setFixedSize(24, 24)
        self.refresh_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.refresh_btn.setToolTip("Обновить билет и задания")
        self.refresh_btn.clicked.connect(self.on_refresh_clicked)
        
        self.refresh_btn.setStyleSheet(f"""
            QPushButton {{
                border: none;
                border-radius: 12px;
                background-color: {colors['palette_input_bg']};
                color: {colors['palette_input_fg']};
                font-weight: bold;
                font-size: 11px;
            }}
            QPushButton:hover {{
                background-color: {colors['palette_selected']};
                color: {colors['palette_selected_fg']};
            }}
        """)
        
        self.close_btn = QPushButton("✕")
        self.close_btn.setFixedSize(24, 24)
        self.close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.close_btn.setToolTip("Скрыть задание")
        self.close_btn.clicked.connect(self.slide_in)
        
        self.close_btn.setStyleSheet(f"""
            QPushButton {{
                border: none;
                border-radius: 12px;
                background-color: {colors['palette_input_bg']};
                color: {colors['palette_input_fg']};
                font-weight: bold;
                font-size: 11px;
            }}
            QPushButton:hover {{
                background-color: {colors['palette_selected']};
                color: {colors['palette_selected_fg']};
            }}
        """)
        
        header_layout.addWidget(self.title_label)
        header_layout.addStretch()
        header_layout.addWidget(self.refresh_btn)
        header_layout.addWidget(self.close_btn)
        self.layout.addLayout(header_layout)
        
        # Segmented Control Layout
        self.tabs_layout = QHBoxLayout()
        self.tabs_layout.setSpacing(2)
        self.tabs_layout.setContentsMargins(0, 0, 0, 0)
        
        self.tab_buttons = {}
        for tab_id, tab_label in [("theory", "Теория"), ("task1", "Задача 1"), ("task2", "Задача 2")]:
            btn = QPushButton(tab_label)
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.setFixedHeight(26)
            btn.clicked.connect(lambda checked, t=tab_id: self.on_tab_clicked(t))
            self.tabs_layout.addWidget(btn)
            self.tab_buttons[tab_id] = btn
            
        self.layout.addLayout(self.tabs_layout)
        self.update_tab_buttons("theory")
        
        # QTextBrowser for HTML content
        self.text_browser = QTextBrowser(self)
        self.text_browser.setFrameShape(QFrame.Shape.NoFrame)
        self.text_browser.setStyleSheet(f"""
            QTextBrowser {{
                background: transparent;
                border: none;
            }}
        """)
        
        # Apply standard scrollbar stylesheet
        scrollbar_qss = get_scrollbar_qss(colors)
        self.text_browser.verticalScrollBar().setStyleSheet(scrollbar_qss)
        self.text_browser.horizontalScrollBar().setStyleSheet(scrollbar_qss)
        
        self.layout.addWidget(self.text_browser)
        
        # Animation state
        self.is_open = False
        self.anim_group = None
        
    def set_content(self, html_content):
        self.text_browser.setHtml(html_content)
        
    def on_tab_clicked(self, tab_id):
        if self.editor_widget:
            self.editor_widget.switch_tab(tab_id)
            
    def on_refresh_clicked(self):
        if self.editor_widget and self.editor_widget.editor:
            actions.action_generate_ticket(self.editor_widget.editor)
            self.editor_widget.hide_output()
            
    def update_tab_buttons(self, active_tab):
        colors = self.theme_colors
        for tab_id, btn in self.tab_buttons.items():
            if tab_id == active_tab:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: #333333;
                        color: #FFFFFF;
                        border: 1px solid {colors['palette_border']};
                        border-radius: 4px;
                        font-family: -apple-system, sans-serif;
                        font-size: 11px;
                        font-weight: 500;
                        padding: 2px 8px;
                    }}
                """)
            else:
                btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: transparent;
                        color: {colors['line_num_fg']};
                        border: 1px solid transparent;
                        border-radius: 4px;
                        font-family: -apple-system, sans-serif;
                        font-size: 11px;
                        font-weight: 500;
                        padding: 2px 8px;
                    }}
                    QPushButton:hover {{
                        color: #FFFFFF;
                        background-color: {colors['palette_input_bg']};
                    }}
                """)
            
    def slide_out(self):
        if self.is_open:
            return
        self.is_open = True
        self.show()
        
        if hasattr(self.editor_widget, 'hide_drawer_btn'):
            self.editor_widget.hide_drawer_btn()
            
        if self.anim_group:
            self.anim_group.stop()
            
        self.anim_group = QParallelAnimationGroup(self)
        
        # 1. Sidebar width animation
        self.sidebar_anim = QPropertyAnimation(self, b"maximumWidth")
        self.sidebar_anim.setDuration(250)
        self.sidebar_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.sidebar_anim.setStartValue(self.width())
        self.sidebar_anim.setEndValue(280)
        self.anim_group.addAnimation(self.sidebar_anim)
        
        # 2. Top-level window geometry animation (increase width)
        window = self.window()
        if window:
            self.win_anim = QPropertyAnimation(window, b"geometry")
            self.win_anim.setDuration(250)
            self.win_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
            
            geom = window.geometry()
            self.win_anim.setStartValue(geom)
            self.win_anim.setEndValue(QRect(geom.x(), geom.y(), geom.width() + 280, geom.height()))
            self.anim_group.addAnimation(self.win_anim)
            
        self.anim_group.finished.connect(self.on_animation_finished)
        self.anim_group.start()
        
    def slide_in(self):
        if not self.is_open:
            return
        self.is_open = False
        
        if self.anim_group:
            self.anim_group.stop()
            
        self.anim_group = QParallelAnimationGroup(self)
        
        # 1. Sidebar width animation
        self.sidebar_anim = QPropertyAnimation(self, b"maximumWidth")
        self.sidebar_anim.setDuration(250)
        self.sidebar_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
        self.sidebar_anim.setStartValue(self.width())
        self.sidebar_anim.setEndValue(0)
        self.anim_group.addAnimation(self.sidebar_anim)
        
        # 2. Top-level window geometry animation (decrease width)
        window = self.window()
        if window:
            self.win_anim = QPropertyAnimation(window, b"geometry")
            self.win_anim.setDuration(250)
            self.win_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
            
            geom = window.geometry()
            self.win_anim.setStartValue(geom)
            target_width = max(480, geom.width() - 280)
            self.win_anim.setEndValue(QRect(geom.x(), geom.y(), target_width, geom.height()))
            self.anim_group.addAnimation(self.win_anim)
            
        self.anim_group.finished.connect(self.on_animation_finished)
        self.anim_group.start()
        
    def on_animation_finished(self):
        if self.maximumWidth() == 0:
            self.hide()
            if hasattr(self.editor_widget, 'show_drawer_btn'):
                self.editor_widget.show_drawer_btn()

class LineNumberArea(QWidget):
    def __init__(self, editor):
        super().__init__(editor)
        self.codeEditor = editor

    def sizeHint(self):
        return QSize(self.codeEditor.lineNumberAreaWidth(), 0)

    def paintEvent(self, event):
        self.codeEditor.lineNumberAreaPaintEvent(event)

class CodeEditor(QPlainTextEdit):
    run_clicked = pyqtSignal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.theme_colors = theme.get_current_theme()
        self.lineNumberArea = LineNumberArea(self)

        # Set font
        self.setFont(QFont(get_best_font(), 14))

        # Remove border natively (avoids QSS stylesheet conflict with syntax highlighting)
        self.setFrameShape(QFrame.Shape.NoFrame)

        # Apply styles directly to the scrollbars instead of the main text area
        scrollbar_qss = get_scrollbar_qss(self.theme_colors)
        self.verticalScrollBar().setStyleSheet(scrollbar_qss)
        self.horizontalScrollBar().setStyleSheet(scrollbar_qss)

        # Use native QPalette for base and text color (safest way to highlight text in Qt)
        pal = self.palette()
        pal.setColor(QPalette.ColorRole.Base, QColor(self.theme_colors['editor_bg']))
        pal.setColor(QPalette.ColorRole.Text, QColor(self.theme_colors['editor_fg']))
        self.setPalette(pal)
        self.viewport().setPalette(pal)

        # Enable syntax highlighting
        self.highlighter = UniversalHighlighter(self.document())

        # Floating Run Button
        self.run_button = QPushButton("▶ Run", self)
        self.run_button.clicked.connect(self.run_clicked.emit)
        self.run_button.setCursor(Qt.CursorShape.PointingHandCursor)
        
        self.run_button.setStyleSheet(f"""
            QPushButton {{
                background-color: {self.theme_colors['palette_input_bg']};
                color: {self.theme_colors['palette_input_fg']};
                border: 1px solid {self.theme_colors['palette_border']};
                border-radius: 6px;
                font-family: '{get_best_font()}', monospace;
                font-size: 11px;
                font-weight: bold;
                padding: 4px 8px;
            }}
            QPushButton:hover {{
                background-color: {self.theme_colors['palette_selected']};
                color: {self.theme_colors['palette_selected_fg']};
                border-color: {self.theme_colors['palette_selected']};
            }}
        """)

        self.blockCountChanged.connect(self.updateLineNumberAreaWidth)
        self.updateRequest.connect(self.updateLineNumberArea)

        self.updateLineNumberAreaWidth(0)

    def lineNumberAreaWidth(self):
        digits = 1
        max_value = max(1, self.blockCount())
        while max_value >= 10:
            max_value /= 10
            digits += 1
        space = 20 + self.fontMetrics().horizontalAdvance('9') * digits
        return space

    def updateLineNumberAreaWidth(self, _):
        self.setViewportMargins(self.lineNumberAreaWidth(), 0, 80, 0)

    def updateLineNumberArea(self, rect, dy):
        if dy:
            self.lineNumberArea.scroll(0, dy)
        else:
            self.lineNumberArea.update(0, rect.y(), self.lineNumberArea.width(), rect.height())
        if rect.contains(self.viewport().rect()):
            self.updateLineNumberAreaWidth(0)

    def resizeEvent(self, event):
        super().resizeEvent(event)
        cr = self.contentsRect()
        self.lineNumberArea.setGeometry(QRect(cr.left(), cr.top(), self.lineNumberAreaWidth(), cr.height()))
        
        # Position the Run button in the top right corner
        btn_w = 65
        btn_h = 26
        margin = 10
        self.run_button.setGeometry(QRect(cr.right() - btn_w - margin, cr.top() + margin, btn_w, btn_h))

    def highlightCurrentLine(self):
        pass

    def lineNumberAreaPaintEvent(self, event):
        painter = QPainter(self.lineNumberArea)
        painter.fillRect(event.rect(), QColor(self.theme_colors['line_num_bg']))

        block = self.firstVisibleBlock()
        blockNumber = block.blockNumber()
        top = round(self.blockBoundingGeometry(block).translated(self.contentOffset()).top())
        bottom = top + round(self.blockBoundingRect(block).height())

        while block.isValid() and top <= event.rect().bottom():
            if block.isVisible() and bottom >= event.rect().top():
                number = str(blockNumber + 1)
                painter.setPen(QColor(self.theme_colors['line_num_fg']))
                painter.setFont(self.font())
                painter.drawText(0, top, self.lineNumberArea.width() - 10, self.fontMetrics().height(),
                                 Qt.AlignmentFlag.AlignRight, number)

            block = block.next()
            top = bottom
            bottom = top + round(self.blockBoundingRect(block).height())
            blockNumber += 1

    def keyPressEvent(self, event):
        cursor = self.textCursor()
        pairs = {'(': ')', '[': ']', '{': '}', '"': '"', "'": "'"}
        
        # Handle Enter for Smart Indentation
        if event.key() in (Qt.Key.Key_Return, Qt.Key.Key_Enter):
            block = cursor.block()
            line_text = block.text()
            
            # Calculate current indentation
            indent = ""
            for c in line_text:
                if c in (' ', '\t'):
                    indent += c
                else:
                    break
            
            pos = cursor.positionInBlock()
            prev_char = line_text[pos - 1] if pos > 0 else ''
            next_char = self.document().characterAt(cursor.position())
            
            # C++ brackets {}
            if prev_char == '{' and next_char == '}':
                super().keyPressEvent(event)
                cursor = self.textCursor()
                extra_indent = indent + "    "
                cursor.insertText(extra_indent + "\n" + indent)
                cursor.movePosition(QTextCursor.MoveOperation.Up)
                cursor.movePosition(QTextCursor.MoveOperation.EndOfLine)
                self.setTextCursor(cursor)
                return
            
            # Python indent
            if line_text[:pos].rstrip().endswith(':'):
                indent += "    "
            
            super().keyPressEvent(event)
            if indent:
                self.textCursor().insertText(indent)
            return

        # Handle Backspace for Smart Backspace
        if event.key() == Qt.Key.Key_Backspace:
            if not cursor.hasSelection():
                pos = cursor.position()
                if pos > 0:
                    prev_char = self.document().characterAt(pos - 1)
                    next_char = self.document().characterAt(pos)
                    if prev_char in pairs and pairs[prev_char] == next_char:
                        cursor.deleteChar()
                        cursor.deletePreviousChar()
                        return
            super().keyPressEvent(event)
            return

        # Handle characters for Auto-pairing and Overtyping
        char = event.text()
        if not cursor.hasSelection() and char:
            next_char = self.document().characterAt(cursor.position())
            
            # Overtype closing characters
            if char in pairs.values() and next_char == char:
                cursor.movePosition(QTextCursor.MoveOperation.Right)
                self.setTextCursor(cursor)
                return
            
            # Insert paired characters
            if char in pairs:
                super().keyPressEvent(event)
                closing_char = pairs[char]
                cursor = self.textCursor()
                cursor.insertText(closing_char)
                cursor.movePosition(QTextCursor.MoveOperation.Left)
                self.setTextCursor(cursor)
                return

        super().keyPressEvent(event)

class OutputPane(QTextEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setReadOnly(True)
        self.setFont(QFont(get_best_font(), 13))
        
        colors = theme.get_current_theme()
        
        # Remove border natively
        self.setFrameShape(QFrame.Shape.NoFrame)

        # Style scrollbars
        scrollbar_qss = get_scrollbar_qss(colors)
        self.verticalScrollBar().setStyleSheet(scrollbar_qss)
        self.horizontalScrollBar().setStyleSheet(scrollbar_qss)

        # Apply palette for base/text to prevent stylesheet overrides
        pal = self.palette()
        pal.setColor(QPalette.ColorRole.Base, QColor(colors['output_bg']))
        pal.setColor(QPalette.ColorRole.Text, QColor(colors['output_fg']))
        self.setPalette(pal)
        self.viewport().setPalette(pal)
        self.hide()

class BoopEditor(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.layout = QHBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        self.layout.setSpacing(0)

        self.splitter = QSplitter(Qt.Orientation.Vertical)
        self.layout.addWidget(self.splitter)

        self.editor = CodeEditor()
        self.editor.setFont(QFont(get_best_font(), 14))
        self.editor.run_clicked.connect(self.on_run_clicked)

        self.output_pane = OutputPane()

        self.splitter.addWidget(self.editor)
        self.splitter.addWidget(self.output_pane)
        self.splitter.setSizes([800, 0]) # Initially hide output

        # Task Sidebar (hidden by default, slides out horizontally)
        self.sidebar = TaskSidebar(self)
        self.layout.addWidget(self.sidebar)

        # Ticket State Management
        self.ticket_state = {"theory": "", "task1": "", "task2": ""}
        self.ticket_html = {"theory": "<h3>Exam Ticket</h3><p>Press Generate Exam Ticket to start.</p>", "task1": "", "task2": ""}
        self.active_tasks = {"task1": None, "task2": None}
        self.current_tab = "theory"

        # Style the splitter handle instead of using widget stylesheets
        colors = theme.get_current_theme()
        self.splitter.setStyleSheet(f"""
            QSplitter::handle {{
                background-color: {colors['output_border']};
            }}
        """)

        # Drawer toggle button (initially hidden)
        self.drawer_btn = QPushButton("◀", self)
        self.drawer_btn.setFixedSize(20, 50)
        self.drawer_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.drawer_btn.clicked.connect(self.on_drawer_clicked)
        self.drawer_btn.setToolTip("Развернуть задание")
        self.drawer_btn.hide()
        self.update_drawer_theme()

        self.setup_shortcuts()
        self.current_process = None

    def setup_shortcuts(self):
        # Note: on macOS, Qt's "Ctrl" actually maps to the Command (Cmd) key.
        shortcut_b = QShortcut(QKeySequence("Ctrl+B"), self)
        shortcut_b.activated.connect(self.show_palette)
        
        shortcut_p = QShortcut(QKeySequence("Ctrl+Shift+P"), self)
        shortcut_p.activated.connect(self.show_palette)
        
        shortcut_esc = QShortcut(QKeySequence("Esc"), self)
        shortcut_esc.activated.connect(self.hide_output)

        shortcut_1 = QShortcut(QKeySequence("Ctrl+1"), self)
        shortcut_1.activated.connect(lambda: self.switch_tab("theory"))

        shortcut_2 = QShortcut(QKeySequence("Ctrl+2"), self)
        shortcut_2.activated.connect(lambda: self.switch_tab("task1"))

        shortcut_3 = QShortcut(QKeySequence("Ctrl+3"), self)
        shortcut_3.activated.connect(lambda: self.switch_tab("task2"))

    def switch_tab(self, tab_name):
        # Save current editor text to ticket_state for the active tab
        if self.current_tab in self.ticket_state:
            self.ticket_state[self.current_tab] = self.editor.toPlainText()
            
        # Update active tab
        self.current_tab = tab_name
        
        # Load tab code into the editor
        self.editor.clear()
        self.editor.insertPlainText(self.ticket_state.get(tab_name, ""))
        
        # Update right panel text browser with the corresponding html content
        if hasattr(self, 'sidebar'):
            self.sidebar.set_content(self.ticket_html.get(tab_name, ""))
            self.sidebar.update_tab_buttons(tab_name)

    def show_palette(self):
        actions_list = [
            "Generate Exam Ticket",
            "Run as Python",
            "Run as C++",
            "Clear Editor"
        ]
        self.palette = CommandPalette(self.window(), actions_list)
        self.palette.action_selected.connect(self.execute_action)
        self.palette.show()

    def execute_action(self, action_name):
        if action_name == "Generate Exam Ticket":
            actions.action_generate_ticket(self.editor)
            self.hide_output()
        elif action_name == "Clear Editor":
            self.editor.clear()
            self.hide_output()
        elif action_name == "Run as Python":
            self.run_code(actions.action_run_python)
        elif action_name == "Run as C++":
            self.run_code(actions.action_run_cpp)

    def show_output(self):
        self.output_pane.show()
        self.output_pane.clear()
        self.splitter.setSizes([800, 200])

    def hide_output(self):
        self.output_pane.hide()
        self.splitter.setSizes([800, 0])

    def on_run_clicked(self):
        text = self.editor.toPlainText()
        # Auto-detect language
        if '#include' in text or 'int main(' in text or 'std::' in text:
            self.run_code(actions.action_run_cpp)
        else:
            self.run_code(actions.action_run_python)

    def update_drawer_theme(self):
        colors = theme.get_current_theme()
        self.drawer_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {colors['palette_input_bg']};
                color: {colors['line_num_fg']};
                border: 1px solid {colors['output_border']};
                border-right: none;
                border-top-left-radius: 6px;
                border-bottom-left-radius: 6px;
                font-family: -apple-system, sans-serif;
                font-size: 11px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {colors['palette_selected']};
                color: {colors['palette_selected_fg']};
                border-color: {colors['palette_selected']};
            }}
        """)

    def is_ticket_active(self):
        return bool(self.ticket_html.get("task1"))

    def show_drawer_btn(self):
        if self.is_ticket_active():
            self.drawer_btn.show()
            self.drawer_btn.raise_()
            self.position_drawer_btn()

    def hide_drawer_btn(self):
        self.drawer_btn.hide()

    def position_drawer_btn(self):
        btn_w = 20
        btn_h = 50
        x = self.width() - btn_w
        y = (self.height() - btn_h) // 2
        self.drawer_btn.setGeometry(x, y, btn_w, btn_h)

    def on_drawer_clicked(self):
        self.hide_drawer_btn()
        self.sidebar.slide_out()

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, 'drawer_btn') and self.drawer_btn.isVisible():
            self.position_drawer_btn()
            
        # Adaptive font sizing based on visible editor area width
        width = self.editor.width()
        if width < 260:
            editor_font_size = 8
            output_font_size = 7
        elif width < 320:
            editor_font_size = 9
            output_font_size = 8
        elif width < 400:
            editor_font_size = 11
            output_font_size = 9
        elif width < 480:
            editor_font_size = 12
            output_font_size = 11
        else:
            editor_font_size = 14
            output_font_size = 13
            
        # Update fonts if they changed
        font_editor = self.editor.font()
        font_editor.setFamily(get_best_font())
        if font_editor.pointSize() != editor_font_size:
            font_editor.setPointSize(editor_font_size)
            self.editor.setFont(font_editor)
            self.editor.updateLineNumberAreaWidth(0) # Recalculate margins
            
        font_output = self.output_pane.font()
        font_output.setFamily(get_best_font())
        if font_output.pointSize() != output_font_size:
            font_output.setPointSize(output_font_size)
            self.output_pane.setFont(font_output)

    def append_output_html(self, text):
        lines = text.split('\n')
        formatted_lines = []
        for line in lines:
            if not line.strip() and len(lines) == 1:
                continue
            
            # Escape HTML tags so they display literally
            escaped = line.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            
            # Match compiler issues (fallback if ANSI color is not present)
            if 'error:' in escaped and '\x1b[' not in line:
                escaped = escaped.replace('error:', '<span style="color: #F85149; font-weight: bold;">error:</span>')
            elif 'warning:' in escaped and '\x1b[' not in line:
                escaped = escaped.replace('warning:', '<span style="color: #D29922; font-weight: bold;">warning:</span>')
            elif 'note:' in escaped and '\x1b[' not in line:
                escaped = escaped.replace('note:', '<span style="color: #58A6FF; font-weight: bold;">note:</span>')
            
            # Convert ANSI escapes to HTML span tags
            escaped = escaped.replace('\x1b[31m', '<span style="color: #F85149; font-weight: bold;">')
            escaped = escaped.replace('\x1b[32m', '<span style="color: #56D364; font-weight: bold;">')
            escaped = escaped.replace('\x1b[33m', '<span style="color: #D29922; font-weight: bold;">')
            escaped = escaped.replace('\x1b[34m', '<span style="color: #58A6FF; font-weight: bold;">')
            escaped = escaped.replace('\x1b[35m', '<span style="color: #D2A8FF; font-weight: bold;">')
            escaped = escaped.replace('\x1b[36m', '<span style="color: #39C5BB; font-weight: bold;">')
            escaped = escaped.replace('\x1b[39m', '</span>')
            escaped = escaped.replace('\x1b[0m', '</span>')
            escaped = escaped.replace('\x1b[1m', '<b>')
            escaped = escaped.replace('\x1b[22m', '</b>')
            
            formatted_lines.append(f'<span style="font-family: {get_best_font()}, monospace;">{escaped}</span>')
            
        self.output_pane.append('<br/>'.join(formatted_lines))
        
        scrollbar = self.output_pane.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def process_finished(self, exit_code):
        if exit_code == 0:
            status = '<span style="color: #56D364; font-weight: bold;">[Success]</span> Program finished successfully.'
        else:
            status = f'<span style="color: #F85149; font-weight: bold;">[Failed]</span> Program exited with code {exit_code}.'
            
        self.output_pane.append(f'<br/><hr style="border: none; border-top: 1px solid #333;"/><span style="font-family: {get_best_font()}, monospace;">{status}</span>')

    def run_code(self, runner_func):
        if self.current_process and self.current_process.state() != QProcess.ProcessState.NotRunning:
            self.current_process.kill()
        
        self.show_output()
        text = self.editor.toPlainText()
        
        is_cpp = runner_func == actions.action_run_cpp
        if is_cpp:
            header = '<span style="color: #58A6FF; font-weight: bold;">[Compiler]</span> Compiling and executing C++ code...<br/>'
        else:
            header = '<span style="color: #58A6FF; font-weight: bold;">[Interpreter]</span> Executing Python 3 script...<br/>'
            
        self.output_pane.append(header)
        
        self.current_process = runner_func(self, text, self.append_output_html, self.process_finished)
