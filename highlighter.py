import re
from PyQt6.QtGui import QSyntaxHighlighter, QTextCharFormat, QColor, QFont
from PyQt6.QtCore import Qt
import theme

class BaseHighlighter(QSyntaxHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self.rules = []

    def highlightBlock(self, text):
        for pattern, format in self.rules:
            for match in re.finditer(pattern, text):
                self.setFormat(match.start(), match.end() - match.start(), format)

class UniversalHighlighter(BaseHighlighter):
    def __init__(self, document):
        super().__init__(document)
        self.apply_theme()

    def apply_theme(self):
        colors = theme.get_current_theme()
        
        # Formats
        keyword_format = QTextCharFormat()
        keyword_format.setForeground(QColor(colors['hl_keyword']))

        string_format = QTextCharFormat()
        string_format.setForeground(QColor(colors['hl_string']))

        comment_format = QTextCharFormat()
        comment_format.setForeground(QColor(colors['hl_comment']))
        comment_format.setFontItalic(True)

        number_format = QTextCharFormat()
        number_format.setForeground(QColor(colors['hl_number']))

        function_format = QTextCharFormat()
        function_format.setForeground(QColor(colors['hl_function']))

        builtin_format = QTextCharFormat()
        builtin_format.setForeground(QColor(colors['hl_builtin']))

        class_format = QTextCharFormat()
        class_format.setForeground(QColor(colors['hl_class']))

        decorator_format = QTextCharFormat()
        decorator_format.setForeground(QColor(colors['hl_decorator']))

        self_format = QTextCharFormat()
        self_format.setForeground(QColor(colors['hl_self']))
        self_format.setFontItalic(True)

        type_format = QTextCharFormat()
        type_format.setForeground(QColor(colors['hl_type']))
        
        # Keywords
        py_keywords = [
            "and", "as", "assert", "break", "class", "continue", "def", "del", "elif",
            "else", "except", "False", "finally", "for", "from", "global", "if", "import",
            "in", "is", "lambda", "None", "nonlocal", "not", "or", "pass", "raise",
            "return", "True", "try", "while", "with", "yield"
        ]
        
        cpp_keywords = [
            "alignas", "alignof", "and", "and_eq", "asm", "atomic_cancel", "atomic_commit",
            "atomic_noexcept", "auto", "bitand", "bitor", "bool", "break", "case", "catch",
            "char", "char8_t", "char16_t", "char32_t", "class", "compl", "concept", "const",
            "consteval", "constexpr", "constinit", "const_cast", "continue", "co_await",
            "co_return", "co_yield", "decltype", "default", "delete", "do", "double",
            "dynamic_cast", "else", "enum", "explicit", "export", "extern", "false",
            "float", "for", "friend", "goto", "if", "inline", "int", "long", "mutable",
            "namespace", "new", "noexcept", "not", "not_eq", "nullptr", "operator", "or",
            "or_eq", "private", "protected", "public", "reflexpr", "register", "reinterpret_cast",
            "requires", "return", "short", "signed", "sizeof", "static", "static_assert",
            "static_cast", "struct", "switch", "synchronized", "template", "this", "thread_local",
            "throw", "true", "try", "typedef", "typeid", "typename", "union", "unsigned",
            "using", "virtual", "void", "volatile", "wchar_t", "while", "xor", "xor_eq"
        ]
        
        py_builtins = [
            "abs", "all", "any", "ascii", "bin", "bool", "breakpoint", "bytearray",
            "bytes", "callable", "chr", "classmethod", "compile", "complex", "delattr",
            "dict", "dir", "divmod", "enumerate", "eval", "exec", "filter", "float",
            "format", "frozenset", "getattr", "globals", "hasattr", "hash", "help",
            "hex", "id", "input", "int", "isinstance", "issubclass", "iter", "len",
            "list", "locals", "map", "max", "memoryview", "min", "next", "object",
            "oct", "open", "ord", "pow", "print", "property", "range", "repr",
            "reversed", "round", "set", "setattr", "slice", "sorted", "staticmethod",
            "str", "sum", "super", "tuple", "type", "vars", "zip"
        ]
        
        all_keywords = set(py_keywords + cpp_keywords)
        
        # Order is critical: function calls run first, then builtins/self/types/classes override it
        self.rules = [
            # Function calls (general matched first, e.g. print('hello') colors 'print' as function)
            (r'\b[A-Za-z0-9_]+(?=\()', function_format),

            # Keywords
            (r'\b(' + '|'.join(all_keywords) + r')\b', keyword_format),
            
            # Python Builtins (overrides function calls, e.g. print() becomes blue builtin)
            (r'\b(' + '|'.join(py_builtins) + r')\b', builtin_format),
            
            # self / cls variables
            (r'\b(self|cls)\b', self_format),
            
            # Decorators (@property, @decorator)
            (r'@[A-Za-z_][A-Za-z0-9_]*', decorator_format),
            
            # Class name declarations (?<=class )MyClass
            (r'(?<=class\s)[A-Za-z0-9_]+', class_format),
            
            # General Capitalized Words (Types and Classes)
            (r'\b[A-Z][A-Za-z0-9_]*\b', class_format),
            
            # C++ Standard Types and Library terms
            (r'\b(std::vector|std::string|std::map|std::set|std::list|vector|string|map|set|list|std::cout|std::cin|std::endl)\b', type_format),
            
            # Numbers
            (r'\b[0-9]+(\.[0-9]+)?\b', number_format),
            
            # Strings (single, double, multiline) - basic regex
            (r'".*?"', string_format),
            (r"'.*?'", string_format),

            # Comments
            (r'#.*', comment_format),
            (r'//.*', comment_format),
        ]
        self.rehighlight()
