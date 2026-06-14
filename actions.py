import os
import sys
import json
import random
import tempfile
import re
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import Qt, QProcess
import theme

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, relative_path)

class ImageViewer(QDialog):
    def __init__(self, images, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Exam Task Images")
        self.setWindowFlags(Qt.WindowType.Tool | Qt.WindowType.WindowStaysOnTopHint)
        layout = QHBoxLayout(self)
        for img_path in images:
            lbl = QLabel()
            pixmap = QPixmap(img_path)
            # Scale down if needed
            lbl.setPixmap(pixmap.scaled(400, 400, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))
            layout.addWidget(lbl)

def generate_theory_html(theory_text):
    html_content = f"""
    <html>
    <head>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, ".AppleSystemUIFont", "SF Pro Text", "Segoe UI", Helvetica, Arial, sans-serif;
            color: #D4D4D4;
            background-color: transparent;
            font-size: 13px;
            line-height: 1.6;
            margin: 0;
            padding: 0px 5px 15px 5px;
        }}
        .theory-section {{
            margin-bottom: 15px;
        }}
        .theory-title {{
            font-size: 15px;
            font-weight: 600;
            color: #FFFFFF;
            margin-bottom: 8px;
        }}
        .theory-text {{
            font-size: 13px;
            color: #D4D4D4;
            line-height: 1.6;
        }}
    </style>
    </head>
    <body>
        <div class="theory-section">
            <div class="theory-title">Вопрос по теории</div>
            <div class="theory-text">{theory_text}</div>
        </div>
    </body>
    </html>
    """
    return html_content

def generate_task_html(task):
    colors = theme.get_current_theme()
    from editor import get_best_font
    font_family = get_best_font()
    
    title = task.get('title', 'Задача')
    desc = task.get('description', '')
    consts = task.get('constraints', '')
    examples = task.get('examples', [])

    html_content = f"""
    <html>
    <head>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, ".AppleSystemUIFont", "SF Pro Text", "Segoe UI", Helvetica, Arial, sans-serif;
            color: #D4D4D4;
            background-color: transparent;
            font-size: 13px;
            line-height: 1.6;
            margin: 0;
            padding: 0px 5px 15px 5px;
        }}
        .task-section {{
            margin-bottom: 15px;
        }}
        h2 {{
            font-size: 15px;
            font-weight: 600;
            color: #FFFFFF;
            margin-top: 0;
            margin-bottom: 8px;
        }}
        p {{
            margin-top: 0;
            margin-bottom: 10px;
            color: #D4D4D4;
        }}
        .section-title {{
            font-size: 11px;
            font-weight: bold;
            text-transform: uppercase;
            color: #8E8E93;
            margin-top: 12px;
            margin-bottom: 4px;
        }}
        .constraints {{
            font-family: Menlo, Monaco, "Courier New", monospace;
            font-size: 13px;
            background-color: #262626;
            padding: 8px 12px;
            border-radius: 6px;
            margin-top: 5px;
            margin-bottom: 12px;
            color: #E6E6E6;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 8px;
            margin-bottom: 15px;
        }}
        th, td {{
            border: 1px solid #333333;
            padding: 8px 10px;
            text-align: left;
            vertical-align: top;
            font-size: 12px;
        }}
        th {{
            background-color: #2D2D30;
            color: #FFFFFF;
            font-weight: bold;
        }}
        td {{
            font-family: '{font_family}', Courier, Menlo, Monaco, monospace;
            color: #E6E6E6;
        }}
    </style>
    </head>
    <body>
        <div class="task-section">
            <h2>{title}</h2>
            <p>{desc}</p>
            <div class="section-title">Ограничения</div>
            <div class="constraints">{consts}</div>
            <div class="section-title">Примеры</div>
            <table cellspacing="0">
                <thead>
                    <tr>
                        <th style="width: 50%;">Ввод</th>
                        <th style="width: 50%;">Вывод</th>
                    </tr>
                </thead>
                <tbody>
    """
    for ex in examples:
        raw_in = ex.get('input', '')
        raw_out = ex.get('output', '')
        esc_in = raw_in.replace('\n', '<br>')
        esc_out = raw_out.replace('\n', '<br>')
        html_content += f"""
                <tr>
                    <td>{esc_in}</td>
                    <td>{esc_out}</td>
                </tr>
        """
    html_content += """
                </tbody>
            </table>
        </div>
    </body>
    </html>
    """
    return html_content

def action_generate_ticket(editor):
    theory_file = resource_path(os.path.join('data', 'theory.json'))
    practice_file = resource_path(os.path.join('data', 'practice.json'))

    # 1. Load Theory
    theory_q = "Вопрос по теории не найден."
    if os.path.exists(theory_file):
        try:
            with open(theory_file, 'r', encoding='utf-8') as f:
                questions = json.load(f)
                if questions:
                    theory_q = random.choice(questions)
        except Exception as e:
            theory_q = f"Ошибка чтения theory.json: {e}"
    else:
        # Fallback
        theory_q = "1. Алгоритм: определение и свойства. Анализ сложности: память и время как ресурсы."

    # 2. Load Practice Tasks
    tasks = []
    if os.path.exists(practice_file):
        try:
            with open(practice_file, 'r', encoding='utf-8') as f:
                tasks = json.load(f)
        except Exception as e:
            print(f"Error reading practice.json: {e}")

    # Fallback tasks if practice.json is empty or missing
    if not tasks:
        tasks = [
            {
                "title": "Задача 1. Наибольший общий делитель",
                "description": "Даны два целых положительных числа <b>a</b> и <b>b</b>. Найдите их наибольший общий делитель.",
                "constraints": "1 &le; a, b &le; 10<sup>18</sup>",
                "examples": [
                    {"input": "a = 16<br>b = 24", "output": "8"},
                    {"input": "a = 16<br>b = 3", "output": "1"},
                    {"input": "a = 1<br>b = 1", "output": "1"}
                ],
                "starter_code": "def solution(a: int, b: int) -> int:\n    pass"
            },
            {
                "title": "Задача 2. Проверка числа на простоту",
                "description": "Дано целое положительное число <b>n</b>. Определите, является ли оно простым.",
                "constraints": "1 &le; n &le; 10<sup>12</sup>",
                "examples": [
                    {"input": "n = 3", "output": "True"},
                    {"input": "n = 4", "output": "False"},
                    {"input": "n = 1", "output": "False"},
                    {"input": "n = 999999937", "output": "True"}
                ],
                "starter_code": "def solution(n: int) -> bool:\n    pass"
            }
        ]

    # Select 2 random tasks (or reuse/handle cases where there is only 1 task)
    if len(tasks) >= 2:
        selected_tasks = random.sample(tasks, 2)
    elif len(tasks) == 1:
        selected_tasks = [tasks[0], tasks[0]]
    else:
        selected_tasks = []

    # 3. Get BoopEditor to manage states
    boop_editor = editor.window().editor_widget

    # Generate content for each tab
    html_theory = generate_theory_html(theory_q)
    html_task1 = generate_task_html(selected_tasks[0]) if len(selected_tasks) >= 1 else ""
    html_task2 = generate_task_html(selected_tasks[1]) if len(selected_tasks) >= 2 else ""

    # Populate state
    boop_editor.ticket_state = {
        "theory": "",
        "task1": selected_tasks[0]['starter_code'] if len(selected_tasks) >= 1 else "",
        "task2": selected_tasks[1]['starter_code'] if len(selected_tasks) >= 2 else ""
    }
    
    boop_editor.ticket_html = {
        "theory": html_theory,
        "task1": html_task1,
        "task2": html_task2
    }

    boop_editor.active_tasks = {
        "task1": selected_tasks[0] if len(selected_tasks) >= 1 else None,
        "task2": selected_tasks[1] if len(selected_tasks) >= 2 else None
    }

    # Switch to theory tab by default
    boop_editor.switch_tab("theory")

    # Trigger sidebar slide out
    if hasattr(boop_editor, 'sidebar'):
        boop_editor.sidebar.slide_out()

def create_python_wrapper(user_code, task):
    title = task.get('title', 'Task')
    examples = task.get('examples', [])
    starter_code = task.get('starter_code', '')
    
    # 1. Parse parameters
    import re
    match = re.search(r'def\s+solution\s*\((.*?)\)', starter_code, re.DOTALL)
    param_names = []
    if match:
        args_str = match.group(1)
        current = []
        depth = 0
        for char in args_str:
            if char in ('[', '('): depth += 1
            elif char in (']', ')'): depth -= 1
            if char == ',' and depth == 0:
                param_names.append("".join(current).strip())
                current = []
            else:
                current.append(char)
        if current:
            param_names.append("".join(current).strip())
        param_names = [p.split(':')[0].strip() for p in param_names if p.strip() and p.strip() != 'self']
        
    template = """# -*- coding: utf-8 -*-
import sys
import time
import re
import json
import random

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# User code:
[USER_CODE]

# Test runner:
if __name__ == '__main__':
    def __serialize(val):
        if val is None:
            return "None"
        if hasattr(val, 'val') and hasattr(val, 'next'):
            res = []
            curr = val
            visited = set()
            while curr:
                if id(curr) in visited:
                    res.append("CYCLE")
                    break
                visited.add(id(curr))
                res.append(str(curr.val))
                curr = curr.next
            return " -> ".join(res) + " -> None"
        if isinstance(val, bool):
            return str(val)
        if isinstance(val, str):
            return val
        return str(val)

    def __are_equal(got, expected_str):
        expected_str = re.sub(r'<[^>]+>', '', expected_str).strip()
        try:
            expected_val = eval(expected_str)
            if got == expected_val:
                return True
            if isinstance(got, dict) and isinstance(expected_val, dict):
                return got == expected_val
        except Exception:
            pass
        got_str = __serialize(got).strip()
        def clean(s):
            s = re.sub(r'<[^>]+>', '', s)
            s = s.replace("->", " -> ")
            s = re.sub(r'\\s+', ' ', s)
            if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
                s = s[1:-1]
            return s.strip()
        return clean(got_str) == clean(expected_str)

    if 'solution' not in globals():
        print("\\x1b[31mError: Function 'solution' not found in your code.\\x1b[0m", file=sys.stderr)
        sys.exit(1)
        
    examples = [EXAMPLES_DATA]
    param_names = PARAM_NAMES
    
    all_passed = True
    for i, ex in enumerate(examples):
        inp_str = ex['input']
        out_str = ex['output']
        
        local_vars = {
            'ListNode': globals().get('ListNode'),
            'TreeNode': globals().get('TreeNode'),
            'Stack': globals().get('Stack'),
            'Queue': globals().get('Queue'),
            'BrowserHistory': globals().get('BrowserHistory'),
        }
        
        lines = re.split(r'<br>|\\n', inp_str)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if '=' in line:
                try:
                    exec(line, globals(), local_vars)
                except Exception:
                    pass
        
        kwargs = {}
        for name in param_names:
            if name in local_vars:
                kwargs[name] = local_vars[name]
        
        start_t = time.perf_counter()
        try:
            got = solution(**kwargs)
            end_t = time.perf_counter()
            dur = end_t - start_t
            
            if __are_equal(got, out_str):
                print(f"[Test {i+1}/{len(examples)}] \\x1b[32m\\u2705 PASSED ({dur:.4f}s)\\x1b[0m")
            else:
                print(f"[Test {i+1}/{len(examples)}] \\x1b[31m\\u274C FAILED\\x1b[0m")
                print(f"   Expected: {re.sub(r'<[^>]+>', '', out_str).strip()}, Got: {__serialize(got)}")
                all_passed = False
        except Exception as e:
            print(f"[Test {i+1}/{len(examples)}] \\x1b[31m\\u274C ERROR\\x1b[0m")
            import traceback
            traceback.print_exc(file=sys.stdout)
            all_passed = False

    # Optional randomized stress tests
    if all_passed:
        task_title = [TASK_TITLE]
        stress_count = 1000
        stress_passed = 0
        run_stress = False
        
        if "Наибольший общий делитель" in task_title:
            run_stress = True
            import math
            for _ in range(stress_count):
                a = random.randint(1, 10**12)
                b = random.randint(1, 10**12)
                try:
                    if solution(a, b) == math.gcd(a, b):
                        stress_passed += 1
                except Exception:
                    pass
        elif "Проверка числа на простоту" in task_title:
            run_stress = True
            def is_prime(val):
                if val < 2: return False
                for i in range(2, int(val**0.5)+1):
                    if val % i == 0: return False
                return True
            for _ in range(stress_count):
                n = random.choice([random.randint(2, 10**9), 999999937, 1000000007])
                try:
                    if solution(n) == is_prime(n):
                        stress_passed += 1
                except Exception:
                    pass
        elif "Количество общих делителей" in task_title:
            run_stress = True
            import math
            def cd(a, b):
                g = math.gcd(a, b)
                c = 0
                for i in range(1, int(g**0.5)+1):
                    if g % i == 0:
                        c += 1
                        if i*i != g: c += 1
                return c
            for _ in range(stress_count):
                a = random.randint(1, 10**5)
                b = random.randint(1, 10**5)
                try:
                    if solution(a, b) == cd(a, b):
                        stress_passed += 1
                except Exception:
                    pass
        elif "Числа Фибоначчи" in task_title:
            run_stress = True
            def fib(n):
                if n == 0: return 0
                a, b = 0, 1
                for _ in range(2, n+1):
                    a, b = b, a+b
                return b
            for _ in range(stress_count):
                n = random.randint(0, 30)
                try:
                    if solution(n) == fib(n):
                        stress_passed += 1
                except Exception:
                    pass
        elif "Лестница" in task_title:
            run_stress = True
            def staircase(n):
                if n <= 1: return 1
                if n == 2: return 2
                if n == 3: return 4
                dp = [0]*(n+1)
                dp[1], dp[2], dp[3] = 1, 2, 4
                for i in range(4, n+1):
                    dp[i] = dp[i-1] + dp[i-2] + dp[i-3]
                return dp[n]
            for _ in range(stress_count):
                n = random.randint(1, 25)
                try:
                    if solution(n) == staircase(n):
                        stress_passed += 1
                except Exception:
                    pass
        
        if run_stress:
            if stress_passed == stress_count:
                print(f"[Stress Test] \\x1b[32m\\u2705 PASSED ({stress_passed}/{stress_count} random cases)\\x1b[0m")
            else:
                print(f"[Stress Test] \\x1b[31m\\u274C FAILED ({stress_passed}/{stress_count} passed)\\x1b[0m")
                all_passed = False

    if all_passed:
        print("\\n\\x1b[32m\\u2728 ALL TESTS PASSED! Solution is Accepted.\\x1b[0m")
        sys.exit(0)
    else:
        sys.exit(1)
"""
    return (template
            .replace("[USER_CODE]", user_code)
            .replace("[EXAMPLES_DATA]", json.dumps(examples))
            .replace("PARAM_NAMES", json.dumps(param_names))
            .replace("[TASK_TITLE]", json.dumps(title)))

def create_cpp_wrapper(user_code, task):
    title = task.get('title', 'Task')
    examples = task.get('examples', [])
    starter_code = task.get('starter_code', '')
    
    # 1. Parse parameter names
    import re
    match = re.search(r'def\s+solution\s*\((.*?)\)', starter_code, re.DOTALL)
    param_names = []
    if match:
        args_str = match.group(1)
        current = []
        depth = 0
        for char in args_str:
            if char in ('[', '('): depth += 1
            elif char in (']', ')'): depth -= 1
            if char == ',' and depth == 0:
                param_names.append("".join(current).strip())
                current = []
            else:
                current.append(char)
        if current:
            param_names.append("".join(current).strip())
        param_names = [p.split(':')[0].strip() for p in param_names if p.strip() and p.strip() != 'self']

    # 2. Check if user code defines ListNode or TreeNode
    prepended = ""
    desc = task.get('description', '')
    if 'ListNode' in desc and 'struct ListNode' not in user_code and 'class ListNode' not in user_code:
        prepended += """
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};
"""
    if 'TreeNode' in desc and 'struct TreeNode' not in user_code and 'class TreeNode' not in user_code:
        prepended += """
struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};
"""

    cpp_helpers = """
#include <iostream>
#include <vector>
#include <string>
#include <sstream>
#include <chrono>
#include <set>
#include <map>
#include <algorithm>

// Trim helper
std::string clean(std::string s) {
    std::string res = "";
    bool in_html = false;
    for (char c : s) {
        if (c == '<') in_html = true;
        else if (c == '>') in_html = false;
        else if (!in_html) {
            res += c;
        }
    }
    res.erase(std::remove_if(res.begin(), res.end(), ::isspace), res.end());
    if (res.size() >= 2 && ((res.front() == '"' && res.back() == '"') || (res.front() == '\\'' && res.back() == '\\''))) {
        res = res.substr(1, res.size() - 2);
    }
    return res;
}

std::string serialize(int val) { return std::to_string(val); }
std::string serialize(long long val) { return std::to_string(val); }
std::string serialize(double val) { return std::to_string(val); }
std::string serialize(bool val) { return val ? "True" : "False"; }
std::string serialize(const std::string& val) { return val; }

#ifdef LISTNODE_DEFINED
std::string serialize(ListNode* head) {
    if (!head) return "None";
    std::stringstream ss;
    ListNode* curr = head;
    std::set<ListNode*> visited;
    while (curr) {
        if (visited.count(curr)) {
            ss << "CYCLE";
            break;
        }
        visited.insert(curr);
        ss << curr->val << " -> ";
        curr = curr->next;
    }
    ss << "None";
    return ss.str();
}
#endif

template<typename T>
std::string serialize(const std::vector<T>& vec) {
    std::stringstream ss;
    ss << "[";
    for (size_t i = 0; i < vec.size(); ++i) {
        ss << serialize(vec[i]);
        if (i + 1 < vec.size()) ss << ", ";
    }
    ss << "]";
    return ss.str();
}

template<typename K, typename V>
std::string serialize(const std::map<K, V>& m) {
    std::stringstream ss;
    ss << "{";
    size_t i = 0;
    for (auto const& [key, val] : m) {
        ss << serialize(key) << ": " << serialize(val);
        if (++i < m.size()) ss << ", ";
    }
    ss << "}";
    return ss.str();
}
"""

    if 'ListNode' in prepended or 'struct ListNode' in user_code or 'class ListNode' in user_code:
        cpp_helpers = "#define LISTNODE_DEFINED 1\n" + cpp_helpers

    # Define constructor classes locally for Python execution
    class ListNode:
        def __init__(self, val=0, next=None):
            self.val = val
            self.next = next
    class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

    def to_cpp_val(val):
        if val is None:
            return "nullptr"
        if isinstance(val, bool):
            return str(val).lower()
        if isinstance(val, (int, float)):
            return str(val)
        if isinstance(val, str):
            escaped = val.replace('"', '\\"')
            return f'"{escaped}"'
        if isinstance(val, list):
            return "{" + ", ".join(to_cpp_val(x) for x in val) + "}"
        if isinstance(val, dict):
            return "{" + ", ".join(f"{{{to_cpp_val(k)}, {to_cpp_val(v)}}}" for k, v in val.items()) + "}"
        if hasattr(val, 'val') and hasattr(val, 'next'):
            return f"new ListNode({val.val}, {to_cpp_val(val.next)})"
        if hasattr(val, 'val') and hasattr(val, 'left') and hasattr(val, 'right'):
            return f"new TreeNode({val.val}, {to_cpp_val(val.left)}, {to_cpp_val(val.right)})"
        return str(val)

    def to_cpp_initializer(val, name):
        if hasattr(val, 'val') and hasattr(val, 'next'):
            return f"ListNode* {name} = {to_cpp_val(val)};"
        if hasattr(val, 'val') and hasattr(val, 'left') and hasattr(val, 'right'):
            return f"TreeNode* {name} = {to_cpp_val(val)};"
        if val is None:
            return f"auto {name} = nullptr;"
        if isinstance(val, bool):
            return f"bool {name} = {str(val).lower()};"
        if isinstance(val, int):
            return f"long long {name} = {val};"
        if isinstance(val, float):
            return f"double {name} = {val};"
        if isinstance(val, str):
            escaped = val.replace('"', '\\"')
            return f"std::string {name} = \"{escaped}\";"
        if isinstance(val, list):
            if len(val) > 0 and isinstance(val[0], list):
                return f"std::vector<std::vector<int>> {name} = {to_cpp_val(val)};"
            elif len(val) > 0 and isinstance(val[0], str):
                return f"std::vector<std::string> {name} = {to_cpp_val(val)};"
            else:
                return f"std::vector<int> {name} = {to_cpp_val(val)};"
        if isinstance(val, dict):
            return f"std::map<int, int> {name} = {to_cpp_val(val)};"
        return f"auto {name} = {to_cpp_val(val)};"

    cpp_tests = []
    for i, ex in enumerate(examples):
        inp_str = ex['input']
        out_str = ex['output']
        
        local_vars = {
            'ListNode': ListNode,
            'TreeNode': TreeNode,
        }
        
        lines = re.split(r'<br>|\n', inp_str)
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if '=' in line:
                try:
                    exec(line, {}, local_vars)
                except Exception:
                    pass
        
        cpp_vars = []
        cpp_args = []
        for name in param_names:
            if name in local_vars:
                val = local_vars[name]
                cpp_vars.append(to_cpp_initializer(val, name))
                cpp_args.append(name)
        
        cpp_vars_str = "\n        ".join(cpp_vars)
        cpp_args_str = ", ".join(cpp_args)
        escaped_out = out_str.replace('"', '\\"').replace('\n', '\\n')
        
        test_block = f"""
    {{
        // Test {i+1}
        {cpp_vars_str}
        std::string expected = "{escaped_out}";
        std::cout << "[Test {i+1}/{len(examples)}] " << std::flush;
        auto start = std::chrono::high_resolution_clock::now();
        try {{
            auto got = solution({cpp_args_str});
            auto end = std::chrono::high_resolution_clock::now();
            double dur = std::chrono::duration<double>(end - start).count();
            if (clean(serialize(got)) == clean(expected)) {{
                std::cout << "\\x1b[32m\\u2705 PASSED (" << dur << "s)\\x1b[0m" << std::endl;
            }} else {{
                std::cout << "\\x1b[31m\\u274C FAILED\\x1b[0m" << std::endl;
                std::cout << "   Expected: " << expected << ", Got: " << serialize(got) << std::endl;
                all_passed = false;
            }}
        }} catch (...) {{
            std::cout << "\\x1b[31m\\u274C ERROR (Exception thrown)\\x1b[0m" << std::endl;
            all_passed = false;
        }}
    }}
"""
        cpp_tests.append(test_block)

    all_tests_str = "\n".join(cpp_tests)

    main_func = f"""
int main() {{
    bool all_passed = true;
    [ALL_TESTS_BLOCK]
    if (all_passed) {{
        std::cout << "\\n\\x1b[32m\\u2728 ALL TESTS PASSED! Solution is Accepted.\\x1b[0m" << std::endl;
        return 0;
    }} else {{
        return 1;
    }}
}}
"""
    main_func = main_func.replace("[ALL_TESTS_BLOCK]", all_tests_str)

    return f"""{prepended}
{user_code}
{cpp_helpers}
{main_func}
"""

def action_run_python(editor, text, output_callback, finish_callback):
    # Check if we have an active task
    active_task = None
    if hasattr(editor, 'active_tasks') and editor.current_tab in editor.active_tasks:
        active_task = editor.active_tasks[editor.current_tab]
        
    if active_task:
        run_text = create_python_wrapper(text, active_task)
    else:
        run_text = text

    process = QProcess(editor)
    process.setProgram('python3')
    process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
    
    process.readyReadStandardOutput.connect(lambda: output_callback(process.readAllStandardOutput().data().decode()))
    process.readyReadStandardError.connect(lambda: output_callback(process.readAllStandardError().data().decode()))
    process.finished.connect(lambda exitCode, exitStatus: finish_callback(exitCode))
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(run_text)
        temp_path = f.name
    
    process.setArguments([temp_path])
    process.temp_path = temp_path
    
    # 2-second timeout logic
    from PyQt6.QtCore import QTimer
    timeout_timer = QTimer(editor)
    timeout_timer.setSingleShot(True)
    
    def on_timeout():
        if process.state() != QProcess.ProcessState.NotRunning:
            process.setProperty("is_timeout", True)
            process.kill()
            output_callback('\n\x1b[31mTime Limit Exceeded (TLE) - Execution took longer than 2.0 seconds\x1b[0m\n')
            
    timeout_timer.timeout.connect(on_timeout)
    timeout_timer.start(2000)
    
    process.finished.connect(lambda: timeout_timer.stop())
    
    def cleanup():
        if os.path.exists(process.temp_path):
            os.remove(process.temp_path)
            
    process.finished.connect(cleanup)
    process.start()
    return process

def action_run_cpp(editor, text, output_callback, finish_callback):
    # Check if we have an active task
    active_task = None
    if hasattr(editor, 'active_tasks') and editor.current_tab in editor.active_tasks:
        active_task = editor.active_tasks[editor.current_tab]
        
    # Check if user wrote their own main
    user_has_main = 'int main(' in text or 'int main (' in text or 'void main(' in text or 'void main (' in text
    
    if active_task and not user_has_main:
        run_text = create_cpp_wrapper(text, active_task)
    else:
        run_text = text

    with tempfile.NamedTemporaryFile(mode='w', suffix='.cpp', delete=False) as f:
        f.write(run_text)
        source_path = f.name
        
    bin_path = source_path[:-4]  # Remove .cpp
    
    output_callback('\x1b[34m[Compiler] Compiling solution...\x1b[0m\n')
    
    # 1. Compile synchronously
    import subprocess
    try:
        comp_res = subprocess.run(
            ['clang++', '-std=c++17', source_path, '-o', bin_path],
            capture_output=True,
            text=True,
            timeout=10.0
        )
        
        if comp_res.returncode != 0:
            # Print compiler errors to the pane
            output_callback(comp_res.stdout + comp_res.stderr)
            output_callback('\n\x1b[31m[Compiler] Compilation failed.\x1b[0m\n')
            
            # Clean up source
            if os.path.exists(source_path):
                os.remove(source_path)
                
            # To be compatible with QProcess return type, we return a finished process or mock
            fail_process = QProcess(editor)
            fail_process.setProgram('false')
            fail_process.finished.connect(lambda exitCode, exitStatus: finish_callback(comp_res.returncode))
            fail_process.start()
            return fail_process
            
    except Exception as e:
        output_callback(f'\n\x1b[31m[Compiler] Compilation failed with error: {e}\x1b[0m\n')
        if os.path.exists(source_path):
            os.remove(source_path)
        fail_process = QProcess(editor)
        fail_process.setProgram('false')
        fail_process.finished.connect(lambda exitCode, exitStatus: finish_callback(1))
        fail_process.start()
        return fail_process

    # 2. Compilation succeeded! Run the binary asynchronously with 2-second timeout
    run_process = QProcess(editor)
    run_process.setProgram(bin_path)
    run_process.setProcessChannelMode(QProcess.ProcessChannelMode.MergedChannels)
    
    run_process.readyReadStandardOutput.connect(lambda: output_callback(run_process.readAllStandardOutput().data().decode()))
    run_process.readyReadStandardError.connect(lambda: output_callback(run_process.readAllStandardError().data().decode()))
    
    # 2-second timeout logic for execution
    from PyQt6.QtCore import QTimer
    timeout_timer = QTimer(editor)
    timeout_timer.setSingleShot(True)
    
    def on_timeout():
        if run_process.state() != QProcess.ProcessState.NotRunning:
            run_process.setProperty("is_timeout", True)
            run_process.kill()
            output_callback('\n\x1b[31mTime Limit Exceeded (TLE) - Execution took longer than 2.0 seconds\x1b[0m\n')
            
    timeout_timer.timeout.connect(on_timeout)
    timeout_timer.start(2000)
    
    run_process.finished.connect(lambda: timeout_timer.stop())
    
    def cleanup():
        if os.path.exists(source_path):
            os.remove(source_path)
        if os.path.exists(bin_path):
            os.remove(bin_path)
            
    run_process.finished.connect(cleanup)
    run_process.finished.connect(lambda exitCode, exitStatus: finish_callback(exitCode))
    
    run_process.start()
    return run_process
