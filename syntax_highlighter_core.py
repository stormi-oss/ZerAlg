import re
import time
from typing import List, Tuple, Dict, Any

# ==========================================
# 1. СТРУКТУРА ТЕМЫ (Theming)
# ==========================================
# Словарь, описывающий привязку HEX-цветов и стилей шрифта к типам токенов.
DARK_THEME = {
    "name": "GitHub Dark Clone",
    "styles": {
        "KEYWORD": {"color": "#FF7B72", "bold": True, "italic": False},
        "BUILTIN": {"color": "#79C0FF", "bold": False, "italic": False},
        "STRING": {"color": "#A5D6FF", "bold": False, "italic": False},
        "NUMBER": {"color": "#79C0FF", "bold": False, "italic": False},
        "BOOLEAN": {"color": "#FF7B72", "bold": True, "italic": False},
        "COMMENT": {"color": "#8B949E", "bold": False, "italic": True},
        "DECORATOR": {"color": "#D2A8FF", "bold": False, "italic": False},
        "TYPE": {"color": "#FFA657", "bold": True, "italic": False},
        "TEXT": {"color": "#E6E6E6", "bold": False, "italic": False}
    }
}

# ==========================================
# 2. ТОКЕНИЗАЦИЯ И ЛЕКСЕР (Lexing)
# ==========================================
class Token:
    """Представляет отдельный токен в коде."""
    def __init__(self, type_: str, value: str, start: int, end: int):
        self.type = type_      # Категория токена (например, KEYWORD)
        self.value = value    # Текстовое значение
        self.start = start    # Начальный индекс символа в строке
        self.end = end        # Конечный индекс символа в строке

    def __repr__(self):
        return f"Token({self.type}, {repr(self.value)}, {self.start}:{self.end})"


class PythonLexer:
    """Лексер для лексического анализа Python-кода с использованием объединенного Regex."""
    def __init__(self):
        # Определяем списки ключевых слов
        keywords = [
            "and", "as", "assert", "break", "class", "continue", "def", "del", "elif",
            "else", "except", "finally", "for", "from", "global", "if", "import",
            "in", "is", "lambda", "nonlocal", "not", "or", "pass", "raise",
            "return", "try", "while", "with", "yield"
        ]
        builtins = [
            "print", "len", "range", "str", "int", "float", "list", "dict", "set", 
            "tuple", "open", "isinstance", "type", "sum", "max", "min", "abs"
        ]
        booleans = ["True", "False", "None"]

        # Набор правил парсинга (Regex). Порядок имеет значение.
        rules = [
            ("COMMENT", r"#.*"),
            # Строки, включая f-строки и многострочные кавычки
            ("STRING", r'f?".*?"|f?\'*?\'|"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\''),
            ("DECORATOR", r"@[A-Za-z_][A-Za-z0-9_]*"),
            ("KEYWORD", r"\b(" + "|".join(keywords) + r")\b"),
            ("BUILTIN", r"\b(" + "|".join(builtins) + r")\b"),
            ("BOOLEAN", r"\b(" + "|".join(booleans) + r")\b"),
            ("NUMBER", r"\b\d+(\.\d+)?\b"),
            ("TYPE", r"\b[A-Z][A-Za-z0-9_]*\b"), # Классы/типы с заглавной буквы
            ("TEXT", r"[A-Za-z_][A-Za-z0-9_]*|."), # Любой оставшийся текст или символ
        ]
        
        # Компилируем мастер-регулярное выражение с именованными группами
        self.master_regex = re.compile(
            "|".join(f"(?P<{name}>{pattern})" for name, pattern in rules)
        )

    def tokenize(self, code: str) -> List[Token]:
        """Разбивает исходный код на список токенов."""
        tokens = []
        for match in self.master_regex.finditer(code):
            token_type = match.lastgroup
            token_value = match.group(token_type)
            start = match.start()
            end = match.end()
            
            # Игнорируем обычный неважный текст (пробелы и т.д.) для оптимизации
            if token_type == "TEXT" and token_value.isspace():
                continue
                
            tokens.append(Token(token_type, token_value, start, end))
        return tokens

# ==========================================
# 3. ОПТИМИЗАЦИЯ И ДЕБАУНС (Debounce & Viewport)
# ==========================================
class Debouncer:
    """
    Класс для задержки вызова парсера. 
    Помогает избежать фризов UI при активном вводе текста.
    """
    def __init__(self, delay_ms: float = 150):
        self.delay = delay_ms / 1000.0
        self.last_type_time = 0.0

    def update_activity(self):
        """Вызывать при каждом нажатии клавиши."""
        self.last_type_time = time.time()

    def should_trigger(self) -> bool:
        """Проверяет, прошло ли достаточно времени для выполнения парсинга."""
        return (time.time() - self.last_type_time) >= self.delay


class ViewportHighlighter:
    """
    Управляет подсветкой только видимых на экране строк кода (Virtualization).
    """
    def __init__(self, lexer: PythonLexer, theme: Dict[str, Any]):
        self.lexer = lexer
        self.theme = theme

    def highlight_visible_lines(self, code: str, first_visible_line: int, last_visible_line: int) -> List[Tuple[int, List[Token]]]:
        """
        Принимает весь код, разбивает на строки, но токенизирует только видимые строки во Viewport.
        Снижает нагрузку на CPU с O(N) до O(visible_lines).
        """
        lines = code.split("\n")
        highlighted_viewport = []

        start_line = max(0, first_visible_line)
        end_line = min(len(lines), last_visible_line + 1)

        for line_idx in range(start_line, end_line):
            line_text = lines[line_idx]
            # Токенизируем только выбранную строку
            line_tokens = self.lexer.tokenize(line_text)
            highlighted_viewport.append((line_idx, line_tokens))
            
        return highlighted_viewport

# ==========================================
# ДЕМОНСТРАЦИЯ ИНТЕГРАЦИИ (Integration Example)
# ==========================================
if __name__ == "__main__":
    # Пример исходного кода
    source_code = """# Это демонстрационный скрипт
@decorator
class MathHelper:
    def add(self, a, b):
        result = a + b
        print("Result is:", result)
        return True
"""
    
    # Инициализация
    lexer = PythonLexer()
    highlighter = ViewportHighlighter(lexer, DARK_THEME)
    debouncer = Debouncer(delay_ms=150)
    
    # 1. Симулируем быстрый ввод текста
    print("--- 1. Тестирование Debouncer ---")
    print("Пользователь быстро пишет...")
    for _ in range(5):
        debouncer.update_activity()
        time.sleep(0.05) # задержка 50мс
    
    print("Нужно ли запускать парсер сейчас?", debouncer.should_trigger()) # False
    
    print("Пользователь остановился и ждет...")
    time.sleep(0.2) # ждем 200мс
    print("Нужно ли запускать парсер сейчас?", debouncer.should_trigger()) # True
    
    # 2. Симулируем рендеринг видимой области (Virtualization)
    print("\n--- 2. Тестирование Viewport Virtualization ---")
    # Допустим, на 13-дюймовом экране видны только строки с индексами 2 по 5 (с 3-й по 6-ю строки кода)
    visible_data = highlighter.highlight_visible_lines(
        source_code, 
        first_visible_line=2, 
        last_visible_line=5
    )
    
    for line_idx, tokens in visible_data:
        print(f"\n[Строка {line_idx}]:")
        for token in tokens:
            # Получаем стиль для типа токена из темы
            style = DARK_THEME["styles"].get(token.type, DARK_THEME["styles"]["TEXT"])
            print(f"  Токен: {token.value:<15} -> Тип: {token.type:<10} -> Цвет: {style['color']}")
