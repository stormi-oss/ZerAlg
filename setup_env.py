import os
import sys
import subprocess
import json
import base64

def check_command(cmd, name):
    try:
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        print(f"✅ {name} is installed.")
    except Exception as e:
        print(f"❌ {name} not found or error: {e}")

def create_dummy_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(base_dir, 'data')
    
    os.makedirs(data_dir, exist_ok=True)

    theory_file = os.path.join(data_dir, 'theory.json')
    if not os.path.exists(theory_file):
        with open(theory_file, 'w', encoding='utf-8') as f:
            json.dump([
                "1. Алгоритм: определение и свойства. Анализ сложности: память и время как ресурсы.",
                "2. О-символика как инструмент оценки ресурсов. Основные типы асимптотик.",
                "3. Статические и динамические массивы. Стратегия расширения динамического массива и амортизационный анализ сложности.",
                "4. Связные списки: односвязные, двусвязные и циклические. Сравнение с массивами (преимущества и недостатки).",
                "5. Абстрактные типы данных: Стек, Очередь, Дек. Принципы работы и примеры практического использования.",
                "6. Хеширование. Полиномиальный хеш и его применение.",
                "7. Хеш-таблицы. Разрешение коллизий методами цепочек и открытой адресации. Рехеширование."
            ], f, ensure_ascii=False, indent=4)
        print("✅ Created theory.json")

    practice_data = [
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
        },
        {
            "title": "Задача 3. Количество общих делителей",
            "description": "Даны два натуральных числа <b>a</b> и <b>b</b>. Найдите количество их общих делителей.",
            "constraints": "1 &le; a, b &le; 10<sup>9</sup>",
            "examples": [
                {"input": "a = 12<br>b = 18", "output": "4"},
                {"input": "a = 100<br>b = 100", "output": "9"},
                {"input": "a = 13<br>b = 17", "output": "1"}
            ],
            "starter_code": "def solution(a: int, b: int) -> int:\n    pass"
        },
        {
            "title": "Задача 4. K-тое простое число",
            "description": "Дано натуральное число <b>k</b>. Найдите <b>k</b>-тое простое число.<br><br>Считайте, что число 2 &mdash; это первое простое число.",
            "constraints": "1 &le; k &le; 10<sup>5</sup>",
            "examples": [
                {"input": "k = 1", "output": "2"},
                {"input": "k = 5", "output": "11"},
                {"input": "k = 10", "output": "29"}
            ],
            "starter_code": "def solution(k: int) -> int:\n    pass"
        },
        {
            "title": "Задача 5. Длина наибольшей правильной скобочной подстроки",
            "description": "Дана строка <b>s</b>, состоящая из символов <b>'('</b> и <b>')'</b>. Найдите длину наибольшей правильной скобочной подстроки.<br><br>Последовательность скобок верна, если для каждой открытой скобки есть закрытая и они закрываются в правильном порядке.",
            "constraints": "0 &le; |s| &le; 10<sup>6</sup>",
            "examples": [
                {"input": "s = \"(()\"", "output": "2"},
                {"input": "s = \")()())\"", "output": "4"},
                {"input": "s = \"\"", "output": "0"}
            ],
            "starter_code": "def solution(s: str) -> int:\n    pass"
        },
        {
            "title": "Задача 6. Разворот односвязного списка",
            "description": "Дан односвязный список. Разверните его задом наперёд.<br><br>Разворот должен выполняться на месте (in-place), без создания новых узлов.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1 -&gt; 2 -&gt; 3 -&gt; 4 -&gt; 5 -&gt; None<br><br>head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))", "output": "5 -&gt; 4 -&gt; 3 -&gt; 2 -&gt; 1 -&gt; None"},
                {"input": "1 -&gt; 2 -&gt; None<br><br>head = ListNode(1, ListNode(2))", "output": "2 -&gt; 1 -&gt; None"},
                {"input": "head = None", "output": "None"}
            ],
            "starter_code": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef solution(head: ListNode) -> ListNode:\n    pass"
        },
        {
            "title": "Задача 7. Поиск цикла в связном списке",
            "description": "Дан односвязный список. Определите, содержит ли он цикл.<br><br>Цикл возникает, когда последний узел ссылается на один из предыдущих узлов (или на самого себя).",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "3 -&gt; 2 -&gt; 0 -&gt; -4<br>^", "output": "| _ |<br>(цикл: -4 ссылается на 2) | True"},
                {"input": "1 -&gt; 2 -&gt; None", "output": "False"},
                {"input": "1 -&gt; 1 -&gt; None", "output": "False"}
            ],
            "starter_code": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef solution(head: ListNode) -> bool:\n    pass"
        },
        {
            "title": "Задача 8. Слияние двух отсортированных списков",
            "description": "Даны два отсортированных по возрастанию односвязных списка. Объедините их в один новый отсортированный список.",
            "constraints": "0 &le; n, m &le; 10<sup>4</sup>",
            "examples": [
                {"input": "list1 = 1 -&gt; 2 -&gt; 4<br>list2 = 1 -&gt; 3 -&gt; 4", "output": "1 -&gt; 1 -&gt; 2 -&gt; 3 -&gt; 4 -&gt; 4"},
                {"input": "list1 = None<br>list2 = 1 -&gt; 2", "output": "1 -&gt; 2"},
                {"input": "list1 = 1 -&gt; 3 -&gt; 5<br>list2 = None", "output": "1 -&gt; 3 -&gt; 5"}
            ],
            "starter_code": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef solution(list1: ListNode, list2: ListNode) -> ListNode:\n    pass"
        },
        {
            "title": "Задача 9. История браузера",
            "description": "Реализуйте класс, который эмулирует работу кнопок \"Назад\" и \"Вперёд\" в браузере.<br><br>Класс должен поддерживать следующие операции:<ul><li><code>visit(url)</code> &mdash; переход на новую страницу</li><li><code>back(steps)</code> &mdash; вернуться назад на <code>steps</code> страниц</li><li><code>forward(steps)</code> &mdash; перейти вперёд на <code>steps</code> страниц</li></ul><br>При посещении новой страницы после возврата назад, вся история \"вперёд\" удаляется.",
            "constraints": "1 &le; |homepage| &le; 20<br>1 &le; |url| &le; 20<br>1 &le; steps &le; 100",
            "examples": [
                {"input": "browser = BrowserHistory(\"leetcode.com\")<br>browser.visit(\"google.com\")<br>browser.visit(\"facebook.com\")<br>browser.back(1)<br>browser.forward(1)", "output": "\"facebook.com\""},
                {"input": "browser = BrowserHistory(\"home.com\")<br>browser.visit(\"page1.com\")<br>browser.visit(\"page2.com\")<br>browser.back(2)<br>browser.visit(\"page3.com\")<br>browser.forward(1)", "output": "\"page3.com\""}
            ],
            "starter_code": "class BrowserHistory:\n    def __init__(self, homepage: str):\n        pass\n\n    def visit(self, url: str) -> None:\n        pass\n\n    def back(self, steps: int) -> str:\n        pass\n\n    def forward(self, steps: int) -> str:\n        pass"
        },
        {
            "title": "Задача 10. Проверка палиндрома в связном списке",
            "description": "Дан односвязный список. Определите, является ли он палиндромом.<br><br>Список является палиндромом, если последовательность значений читается одинаково слева направо и справа налево.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1 -&gt; 2 -&gt; 2 -&gt; 1", "output": "True"},
                {"input": "1 -&gt; 2 -&gt; 3", "output": "False"},
                {"input": "1", "output": "True"}
            ],
            "starter_code": "class ListNode:\n    def __init__(self, val=0, next=None):\n        self.val = val\n        self.next = next\n\ndef solution(head: ListNode) -> bool:\n    pass"
        },
        {
            "title": "Задача 11. Валидация скобочной последовательности",
            "description": "Дана строка <b>s</b>, содержащая только символы <b>'(', ')', '{', '}', '[', ']'</b>. Определите, является ли последовательность скобок правильной.<br><br>Последовательность правильна, если:<ul><li>Каждая открывающая скобка имеет соответствующую закрывающую</li><li>Скобки закрываются в правильном порядке</li></ul>",
            "constraints": "0 &le; |s| &le; 10<sup>4</sup>",
            "examples": [
                {"input": "s = \"()[]{}\"", "output": "True"},
                {"input": "s = \"(]\"", "output": "False"},
                {"input": "s = \"([)]\"", "output": "False"}
            ],
            "starter_code": "def solution(s: str) -> bool:\n    pass"
        },
        {
            "title": "Задача 12. Реализация стека на массиве",
            "description": "Реализуйте структуру данных \"Стек\" с использованием массива.<br><br>Стек должен поддерживать операции:<ul><li><code>push(x)</code> &mdash; добавить элемент на вершину</li><li><code>pop()</code> &mdash; удалить и вернуть вершину</li><li><code>peek()</code> &mdash; вернуть вершину без удаления</li><li><code>is_empty()</code> &mdash; проверка на пустоту</li></ul>",
            "constraints": "1 &le; operations &le; 1000<br>-100 &le; x &le; 100",
            "examples": [
                {"input": "stack = Stack()<br>stack.push(1)<br>stack.push(2)<br>stack.pop()<br>stack.peek()", "output": "2, 1"},
                {"input": "stack = Stack()<br>stack.push(5)<br>stack.is_empty()<br>stack.pop()<br>stack.is_empty()", "output": "False, True"}
            ],
            "starter_code": "class Stack:\n    def __init__(self):\n        pass\n\n    def push(self, x: int) -> None:\n        pass\n\n    def pop(self) -> int:\n        pass\n\n    def peek(self) -> int:\n        pass\n\n    def is_empty(self) -> bool:\n        pass"
        },
        {
            "title": "Задача 13. Реализация очереди на деке",
            "description": "Реализуйте структуру данных \"Очередь\" с использованием дека.<br><br>Очередь должна поддерживать операции:<ul><li><code>enqueue(x)</code> &mdash; добавить элемент в конец</li><li><code>dequeue()</code> &mdash; удалить и вернуть элемент из начала</li><li><code>front()</code> &mdash; вернуть первый элемент без удаления</li><li><code>is_empty()</code> &mdash; проверка на пустоту</li></ul>",
            "constraints": "1 &le; operations &le; 1000<br>-100 &le; x &le; 100",
            "examples": [
                {"input": "queue = Queue()<br>queue.enqueue(1)<br>queue.enqueue(2)<br>queue.dequeue()<br>queue.front()", "output": "1, 2"},
                {"input": "queue = Queue()<br>queue.enqueue(5)<br>queue.is_empty()<br>queue.dequeue()<br>queue.is_empty()", "output": "False, True"}
            ],
            "starter_code": "class Queue:\n    def __init__(self):\n        pass\n\n    def enqueue(self, x: int) -> None:\n        pass\n\n    def dequeue(self) -> int:\n        pass\n\n    def front(self) -> int:\n        pass\n\n    def is_empty(self) -> bool:\n        pass"
        },
        {
            "title": "Задача 14. Flood Fill (заливка)",
            "description": "Дана матрица <b>image</b>, представляющая изображение, координаты стартового пикселя <b>(sr, sc)</b> и новый цвет <b>new_color</b>.<br><br>Выполните заливку области: измените цвет стартового пикселя и всех пикселей того же цвета, связанных с ним по вертикали или горизонтали, на <b>new_color</b>.",
            "constraints": "1 &le; m, n &le; 50<br>0 &le; image[i][j], new_color &le; 255",
            "examples": [
                {"input": "image = [<br>[1, 1, 1],<br>[1, 1, 0],<br>[1, 0, 1]<br>]<br>sr = 1<br>sc = 1<br>new_color = 2", "output": "[<br>[2, 2, 2],<br>[2, 2, 0],<br>[2, 0, 1]<br>]"},
                {"input": "image = [[0, 0, 0], [0, 0, 0]]<br>sr = 0<br>sc = 0<br>new_color = 0", "output": "[[0, 0, 0], [0, 0, 0]]"}
            ],
            "starter_code": "def solution(image: list[list[int]], sr: int, sc: int, new_color: int) -> list[list[int]]:\n    pass"
        },
        {
            "title": "Задача 15. Следующий больший элемент",
            "description": "Дан массив целых чисел <b>nums</b>. Для каждого элемента найдите первый больший элемент справа от него.<br><br>Если большего элемента нет, верните -1 для этой позиции.",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>0 &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [4, 5, 2, 10]", "output": "[5, 10, 10, -1]"},
                {"input": "nums = [3, 2, 1]", "output": "[-1, -1, -1]"},
                {"input": "nums = [1, 3, 2, 4]", "output": "[3, 4, 4, -1]"}
            ],
            "starter_code": "def solution(nums: list[int]) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 16. Поиск дубликатов с хешированием",
            "description": "Дан массив целых чисел <b>nums</b>. Определите, содержит ли он дубликаты.<br><br>Верните <b>True</b>, если какое-либо число встречается хотя бы дважды, иначе <b>False</b>.",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [1, 2, 3, 1]", "output": "True"},
                {"input": "nums = [1, 2, 3, 4]", "output": "False"},
                {"input": "nums = [1, 1, 1, 1]", "output": "True"}
            ],
            "starter_code": "def solution(nums: list[int]) -> bool:\n    pass"
        },
        {
            "title": "Задача 17. Подсчёт частоты элементов",
            "description": "Дан массив целых чисел <b>nums</b>. Подсчитайте частоту каждого элемента.<br><br>Верните словарь, где ключи &mdash; элементы массива, а значения &mdash; количество их вхождений.",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [1, 2, 2, 3, 3, 3]", "output": "{1: 1, 2: 2, 3: 3}"},
                {"input": "nums = [5, 5, 5, 5]", "output": "{5: 4}"},
                {"input": "nums = [1, 2, 3]", "output": "{1: 1, 2: 1, 3: 1}"}
            ],
            "starter_code": "def solution(nums: list[int]) -> dict[int, int]:\n    pass"
        },
        {
            "title": "Задача 18. Двухсуммная задача (Two Sum)",
            "description": "Дан массив целых чисел <b>nums</b> и целое число <b>target</b>. Найдите индексы двух чисел, сумма которых равна <b>target</b>.<br><br>Предполагается, что для каждого набора входных данных существует ровно одно решение. Один и тот же элемент нельзя использовать дважды.",
            "constraints": "2 &le; n &le; 10<sup>4</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup><br>-10<sup>9</sup> &le; target &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [2, 7, 11, 15]<br>target = 9", "output": "[0, 1]"},
                {"input": "nums = [3, 2, 4]<br>target = 6", "output": "[1, 2]"},
                {"input": "nums = [3, 3]<br>target = 6", "output": "[0, 1]"}
            ],
            "starter_code": "def solution(nums: list[int], target: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 19. Группировка анаграмм",
            "description": "Дан массив строк <b>strs</b>. Сгруппируйте анаграммы вместе.<br><br>Анаграммы &mdash; это строки, которые содержат одинаковые буквы в разном порядке.<br><br>Строки содержат только строчные латинские буквы.",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>0 &le; |strs[i]| &le; 100",
            "examples": [
                {"input": "strs = [\"eat\", \"tea\", \"tan\", \"ate\", \"nat\", \"bat\"]", "output": "[[\"eat\", \"tea\", \"ate\"], [\"tan\", \"nat\"], [\"bat\"]]"},
                {"input": "strs = [\"\"]", "output": "[[\"\"]]"},
                {"input": "strs = [\"a\"]", "output": "[[\"a\"]]" }
            ],
            "starter_code": "def solution(strs: list[str]) -> list[list[str]]:\n    pass"
        },
        {
            "title": "Задача 20. Бинарный поиск элемента",
            "description": "Дан отсортированный по возрастанию массив <b>nums</b> и число <b>target</b>. Найдите индекс элемента <b>target</b> в массиве.<br><br>Если элемент не найден, верните -1.<br><br>Все элементы уникальны.",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>-10<sup>4</sup> &le; nums[i], target &le; 10<sup>4</sup>",
            "examples": [
                {"input": "nums = [-1, 0, 3, 5, 9, 12]<br>target = 9", "output": "4"},
                {"input": "nums = [-1, 0, 3, 5, 9, 12]<br>target = 2", "output": "-1"},
                {"input": "nums = [5]<br>target = 5", "output": "0"}
            ],
            "starter_code": "def solution(nums: list[int], target: int) -> int:\n    pass"
        },
        {
            "title": "Задача 21. Бинарный поиск позиции вставки",
            "description": "Дан отсортированный по возрастанию массив <b>nums</b> и число <b>target</b>. Найдите индекс, на котором должно располагаться число <b>target</b>, чтобы сохранить порядок сортировки.<br><br>Если число уже есть в массиве, верните его индекс.",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>-10<sup>4</sup> &le; nums[i], target &le; 10<sup>4</sup><br><br>Все элементы уникальны.",
            "examples": [
                {"input": "nums = [1, 3, 5, 6]<br>target = 5", "output": "2"},
                {"input": "nums = [1, 3, 5, 6]<br>target = 2", "output": "1"},
                {"input": "nums = [1, 3, 5, 6]<br>target = 7", "output": "4"}
            ],
            "starter_code": "def solution(nums: list[int], target: int) -> int:\n    pass"
        },
        {
            "title": "Задача 22. Поиск в ротированном массиве",
            "description": "Дан отсортированный по возрастанию массив <b>nums</b>, который был ротирован (сдвинут) на некоторое количество позиций. Найдите индекс элемента <b>target</b> в этом массиве.<br><br>Например, массив [0, 1, 2, 4, 5, 6, 7] после ротации на 3 позиции превращается в [4, 5, 6, 7, 0, 1, 2].",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>-10<sup>4</sup> &le; nums[i], target &le; 10<sup>4</sup><br><br>Все элементы уникальны.",
            "examples": [
                {"input": "nums = [4, 5, 6, 7, 0, 1, 2]<br>target = 0", "output": "4"},
                {"input": "nums = [4, 5, 6, 7, 0, 1, 2]<br>target = 3", "output": "-1"},
                {"input": "nums = [1]<br>target = 0", "output": "-1"}
            ],
            "starter_code": "def solution(nums: list[int], target: int) -> int:\n    pass"
        },
        {
            "title": "Задача 23. QuickSelect (k-тая порядковая статистика)",
            "description": "Дан массив целых чисел <b>nums</b> и число <b>k</b>. Найдите k-тый наименьший элемент массива.<br><br>k-тый наименьший &mdash; это элемент, который находился бы на позиции k-1 в отсортированном массиве (нумерация с 0).",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup><br>1 &le; k &le; n",
            "examples": [
                {"input": "nums = [3, 2, 1, 5, 6, 4]<br>k = 2", "output": "2"},
                {"input": "nums = [3, 2, 3, 1, 2, 4, 5, 5, 6]<br>k = 4", "output": "3"},
                {"input": "nums = [1]<br>k = 1", "output": "1"}
            ],
            "starter_code": "def solution(nums: list[int], k: int) -> int:\n    pass"
        },
        {
            "title": "Задача 24. Сортировка вставками",
            "description": "Дан массив целых чисел <b>nums</b>. Отсортируйте его по возрастанию алгоритмом вставок (Insertion Sort).<br><br>Верните количество перестановок, выполненных в процессе сортировки.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>-10<sup>4</sup> &le; nums[i] &le; 10<sup>4</sup>",
            "examples": [
                {"input": "nums = [1, 3, 2, 5, 4]", "output": "2"},
                {"input": "nums = [1, 2, 3, 4, 5]", "output": "0"},
                {"input": "nums = [5, 4, 3, 2, 1]", "output": "10"}
            ],
            "starter_code": "def solution(nums: list[int]) -> int:\n    pass"
        },
        {
            "title": "Задача 25. Слияние двух отсортированных массивов",
            "description": "Даны два отсортированных по возрастанию массива <b>arr1</b> и <b>arr2</b>. Объедините их в один новый отсортированный массив.",
            "constraints": "0 &le; n, m &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; arr1[i], arr2[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "arr1 = [0, 2, 4, 6]<br>arr2 = [1, 3, 5]", "output": "[0, 1, 2, 3, 4, 5, 6]"},
                {"input": "arr1 = []<br>arr2 = [1, 2, 3]", "output": "[1, 2, 3]"},
                {"input": "arr1 = [1, 3, 5]<br>arr2 = []", "output": "[1, 3, 5]"}
            ],
            "starter_code": "def solution(arr1: list[int], arr2: list[int]) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 26. Сортировка слиянием",
            "description": "Дан массив целых чисел <b>nums</b>. Отсортируйте его по возрастанию алгоритмом слиянием (Merge Sort).",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [5, 2, 8, 1, 9]", "output": "[1, 2, 5, 8, 9]"},
                {"input": "nums = [1, 2, 3, 4, 5]", "output": "[1, 2, 3, 4, 5]"},
                {"input": "nums = [5, 5, 5, 5]", "output": "[5, 5, 5, 5]"}
            ],
            "starter_code": "def solution(nums: list[int]) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 27. Быстрая сортировка",
            "description": "Дан массив целых чисел <b>nums</b>. Отсортируйте его по возрастанию алгоритмом быстрой сортировки (Quick Sort).",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [10, 7, 8, 9, 1, 5]", "output": "[1, 5, 7, 8, 9, 10]"},
                {"input": "nums = [1, 2, 3, 4, 5]", "output": "[1, 2, 3, 4, 5]"},
                {"input": "nums = [3, 3, 3, 3]", "output": "[3, 3, 3, 3]"}
            ],
            "starter_code": "def solution(nums: list[int]) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 28. Пирамидальная сортировка",
            "description": "Дан массив целых чисел <b>nums</b>. Отсортируйте его по возрастанию алгоритмом пирамидальной сортировки (Heap Sort).",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>-10<sup>9</sup> &le; nums[i] &le; 10<sup>9</sup>",
            "examples": [
                {"input": "nums = [12, 11, 13, 5, 6, 7]", "output": "[5, 6, 7, 11, 12, 13]"},
                {"input": "nums = [1, 2, 3, 4, 5]", "output": "[1, 2, 3, 4, 5]"},
                {"input": "nums = [5, 5, 5, 5]", "output": "[5, 5, 5, 5]"}
            ],
            "starter_code": "def solution(nums: list[int]) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 29. Список смежности из рёбер",
            "description": "Дан неориентированный граф, заданный списком рёбер <b>edges</b>. Постройте список смежности этого графа.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1), (1, 2), (2, 0)]", "output": "{0: [1, 2], 1: [0, 2], 2: [1, 0]}"},
                {"input": "n = 4<br>edges = [(0, 1), (0, 2), (1, 3)]", "output": "{0: [1, 2], 1: [0, 3], 2: [0], 3: [1]}"},
                {"input": "n = 3<br>edges = []", "output": "{0: [], 1: [], 2: []}"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int]]) -> dict[int, list[int]]:\n    pass"
        },
        {
            "title": "Задача 30. Матрица смежности из списка рёбер",
            "description": "Дан неориентированный граф, заданный списком рёбер <b>edges</b>. Постройте матрицу смежности этого графа.",
            "constraints": "1 &le; n &le; 100<br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1), (1, 2), (2, 0)]", "output": "[<br>[0, 1, 1],<br>[1, 0, 1],<br>[1, 1, 0]<br>]"},
                {"input": "n = 4<br>edges = [(0, 1), (0, 2), (1, 3)]", "output": "[<br>[0, 1, 1, 0],<br>[1, 0, 0, 1],<br>[1, 0, 0, 0],<br>[0, 1, 0, 0]<br>]"},
                {"input": "n = 3<br>edges = []", "output": "[<br>[0, 0, 0],<br>[0, 0, 0],<br>[0, 0, 0]<br>]"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:\n    pass"
        },
        {
            "title": "Задача 31. Список рёбер из матрицы смежности",
            "description": "Дан неориентированный граф, заданный матрицей смежности <b>adj</b>. Постройте список рёбер этого графа.",
            "constraints": "1 &le; n &le; 100",
            "examples": [
                {"input": "n = 3<br>adj = [<br>[0, 1, 1],<br>[1, 0, 1],<br>[1, 1, 0]<br>]", "output": "[(0, 1), (0, 2), (1, 2)]"},
                {"input": "n = 4<br>adj = [<br>[0, 1, 1, 0],<br>[1, 0, 0, 1],<br>[1, 0, 0, 0],<br>[0, 1, 0, 0]<br>]", "output": "[(0, 1), (0, 2), (1, 3)]"},
                {"input": "n = 3<br>adj = [<br>[0, 0, 0],<br>[0, 0, 0],<br>[0, 0, 0]<br>]", "output": "[]"}
            ],
            "starter_code": "def solution(n: int, adj: list[list[int]]) -> list[tuple[int, int]]:\n    pass"
        },
        {
            "title": "Задача 32. Список смежности ориентированного графа",
            "description": "Дан ориентированный граф, заданный списком рёбер <b>edges</b>. Постройте список смежности этого графа.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1), (1, 2), (2, 0)]", "output": "{0: [1], 1: [2], 2: [0]}"},
                {"input": "n = 4<br>edges = [(0, 1), (0, 2), (1, 3), (3, 0)]", "output": "{0: [1, 2], 1: [3], 2: [], 3: [0]}"},
                {"input": "n = 3<br>edges = []", "output": "{0: [], 1: [], 2: []}"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int]]) -> dict[int, list[int]]:\n    pass"
        },
        {
            "title": "Задача 33. Список смежности взвешенного графа",
            "description": "Дан неориентированный взвешенный граф, заданный списком рёбер с весами. Постройте список смежности этого графа.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2<br>1 &le; w &le; 10<sup>6</sup>",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1, 5), (1, 2, 3), (0, 2, 1)]", "output": "{0: [(1, 5), (2, 1)], 1: [(0, 5), (2, 3)], 2: [(0, 1), (1, 3)]}"},
                {"input": "n = 4<br>edges = [(0, 1, 2), (1, 2, 4), (2, 3, 1)]", "output": "{0: [(1, 2)], 1: [(0, 2), (2, 4)], 2: [(1, 4), (3, 1)], 3: [(2, 1)]}"},
                {"input": "n = 3<br>edges = []", "output": "{0: [], 1: [], 2: []}"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int, int]]) -> dict[int, list[tuple[int, int]]]:\n    pass"
        },
        {
            "title": "Задача 34. Матрица инцидентности из списка рёбер",
            "description": "Дан неориентированный граф, заданный списком рёбер <b>edges</b>. Постройте матрицу инцидентности этого графа.",
            "constraints": "1 &le; n &le; 100<br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1), (1, 2), (2, 0)]", "output": "[<br>[1, 0, 1],<br>[1, 1, 0],<br>[0, 1, 1]<br>]"},
                {"input": "n = 4<br>edges = [(0, 1), (0, 2), (1, 3)]", "output": "[<br>[1, 1, 0],<br>[1, 0, 1],<br>[0, 1, 0],<br>[0, 0, 1]<br>]"},
                {"input": "n = 3<br>edges = []", "output": "[]"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:\n    pass"
        },
        {
            "title": "Задача 35. DFS обход графа",
            "description": "Дан неориентированный граф, заданный списком смежности <b>graph</b>, и стартовая вершина <b>start</b>. Выполните обход графа в глубину (DFS).<br><br>Верните список вершин в порядке их посещения.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "graph = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}<br>start = 0", "output": "[0, 1, 2, 3]"},
                {"input": "graph = {0: [1], 1: [0, 2], 2: [1]}<br>start = 0", "output": "[0, 1, 2]"},
                {"input": "graph = {0: [], 1: [], 2: []}<br>start = 0", "output": "[0]"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], start: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 36. Компоненты связности",
            "description": "Дан неориентированный граф, заданный списком смежности <b>graph</b>. Найдите все компоненты связности графа.<br><br>Верните список списков, где каждый внутренний список содержит вершины одной компоненты связности.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "graph = {0: [1], 1: [0], 2: [3], 3: [2], 4: []}<br>n = 5", "output": "[[0, 1], [2, 3], [4]]"},
                {"input": "graph = {0: [1, 2], 1: [0, 2], 2: [0, 1]}<br>n = 3", "output": "[[0, 1, 2]]"},
                {"input": "graph = {0: [], 1: [], 2: [], 3: []}<br>n = 4", "output": "[[0], [1], [2], [3]]"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], n: int) -> list[list[int]]:\n    pass"
        },
        {
            "title": "Задача 37. Топологическая сортировка",
            "description": "Дан ориентированный ациклический граф (DAG), заданный списком смежности <b>graph</b>. Выполните топологическую сортировку вершин.<br><br>Верните список вершин в топологическом порядке. Если таких порядков несколько, верните любой.<br><br>Граф гарантированно ациклический.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)",
            "examples": [
                {"input": "graph = {0: [], 1: [], 2: [3], 3: []}<br>n = 4", "output": "[2, 3, 0, 1]"},
                {"input": "graph = {0: [1, 2], 1: [3], 2: [3], 3: []}<br>n = 4", "output": "[0, 1, 2, 3]"},
                {"input": "graph = {0: [1], 1: [2], 2: []}<br>n = 3", "output": "[0, 1, 2]"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], n: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 38. Проверка графа на ацикличность",
            "description": "Дан ориентированный граф, заданный списком смежности <b>graph</b>. Определите, является ли граф ациклическим.<br><br>Верните <b>True</b>, если граф не содержит циклов, иначе <b>False</b>.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)",
            "examples": [
                {"input": "graph = {0: [1, 2], 1: [3], 2: [3], 3: []}<br>n = 4", "output": "True"},
                {"input": "graph = {0: [1], 1: [2], 2: [0]}<br>n = 3", "output": "False"},
                {"input": "graph = {0: [], 1: [], 2: []}<br>n = 3", "output": "True"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], n: int) -> bool:\n    pass"
        },
        {
            "title": "Задача 39. BFS обход графа",
            "description": "Дан неориентированный граф, заданный списком смежности <b>graph</b>, и стартовая вершина <b>start</b>. Выполните обход графа в ширину (BFS).<br><br>Верните список вершин в порядке их посещения.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "graph = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}<br>start = 0", "output": "[0, 1, 2, 3]"},
                {"input": "graph = {0: [1, 2], 1: [0], 2: [0], 3: []}<br>start = 0", "output": "[0, 1, 2]"},
                {"input": "graph = {0: [1], 1: [2], 2: [1]}<br>start = 0", "output": "[0, 1, 2]"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], start: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 40. Кратчайший путь в невзвешенном графе",
            "description": "Дан неориентированный невзвешенный граф, заданный списком смежности <b>graph</b>, и две вершины <b>start</b> и <b>end</b>. Найдите кратчайший путь от <b>start</b> до <b>end</b>.<br><br>Верните список вершин, составляющих кратчайший путь, или пустой список, если пути не существует.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)/2",
            "examples": [
                {"input": "graph = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2]}<br>start = 0<br>end = 3", "output": "[0, 1, 3]"},
                {"input": "graph = {0: [1], 1: [0, 2], 2: [1]}<br>start = 0<br>end = 2", "output": "[0, 1, 2]"},
                {"input": "graph = {0: [1], 1: [0], 2: []}<br>start = 0<br>end = 2", "output": "[]"}
            ],
            "starter_code": "def solution(graph: dict[int, list[int]], start: int, end: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 41. MST алгоритм Прима",
            "description": "Дан неориентированный взвешенный граф, заданный списком смежности <b>graph</b>. Найдите сумму весов рёбер минимального остовного дерева.<br><br>Используйте алгоритм Прима с приоритетной очередью.",
            "constraints": "1 &le; n &le; 100<br>0 &le; m &le; n(n - 1)/2<br>1 &le; w &le; 10<sup>6</sup><br><br>Граф связный.",
            "examples": [
                {"input": "n = 4<br>graph = {<br>0: [(1, 1), (3, 4)],<br>1: [(0, 1), (2, 2)],<br>2: [(1, 2), (3, 3)],<br>3: [(0, 4), (2, 3)]<br>}", "output": "6"},
                {"input": "n = 3<br>graph = {<br>0: [(1, 5), (2, 1)],<br>1: [(0, 5), (2, 3)],<br>2: [(0, 1), (1, 3)]<br>}", "output": "4"},
                {"input": "n = 3<br>graph = {<br>0: [(1, 1), (2, 3)],<br>1: [(0, 1), (2, 2)],<br>2: [(0, 3), (1, 2)]<br>}", "output": "3"}
            ],
            "starter_code": "import heapq\n\ndef solution(n: int, graph: dict[int, list[tuple[int, int]]]) -> int:\n    pass"
        },
        {
            "title": "Задача 42. Алгоритм Дейкстры",
            "description": "Дан ориентированный взвешенный граф с неотрицательными весами, заданный списком смежности <b>graph</b>, и стартовая вершина <b>start</b>. Найдите кратчайшие расстояния от <b>start</b> до всех остальных вершин.<br><br>Верните список расстояний, где <b>dist[i]</b> &mdash; кратчайшее расстояние от <b>start</b> до вершины <b>i</b>.",
            "constraints": "1 &le; n &le; 10<sup>3</sup><br>0 &le; m &le; n(n - 1)<br>0 &le; w &le; 10<sup>6</sup>",
            "examples": [
                {"input": "n = 4<br>graph = {<br>0: [(1, 1), (2, 4)],<br>1: [(2, 2), (3, 5)],<br>2: [(3, 1)],<br>3: []<br>}<br>start = 0", "output": "[0, 1, 3, 4]"},
                {"input": "n = 3<br>graph = {<br>0: [(1, 5), (2, 3)],<br>1: [(2, 1)],<br>2: [1]<br>}<br>start = 0", "output": "[0, 4, 3]"},
                {"input": "n = 3<br>graph = {<br>0: [(1, 1)],<br>1: [(2, 1)],<br>2: []<br>}<br>start = 0", "output": "[0, 1, 2]"}
            ],
            "starter_code": "import heapq\n\ndef solution(n: int, graph: dict[int, list[tuple[int, int]]], start: int) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 43. Алгоритм Беллмана-Форда",
            "description": "Дан ориентированный взвешенный граф, заданный списком рёбер <b>edges</b>, и стартовая вершина <b>start</b>. Найдите кратчайшие расстояния от <b>start</b> до всех остальных вершин.<br><br>Граф может содержать рёбра с отрицательными весами. Верните список расстояний или <b>None</b>, если достижим цикл отрицательного веса.",
            "constraints": "1 &le; n &le; 100<br>0 &le; m &le; n(n - 1)<br>-10<sup>6</sup> &le; w &le; 10<sup>6</sup>",
            "examples": [
                {"input": "n = 4<br>edges = [(0, 1, 1), (1, 2, 2), (2, 3, 3), (0, 3, 10)]<br>start = 0", "output": "[0, 1, 3, 6]"},
                {"input": "n = 3<br>edges = [(0, 1, 1), (1, 2, -5), (2, 0, 1)]<br>start = 0", "output": "None"},
                {"input": "n = 3<br>edges = [(0, 1, 5), (0, 2, 3), (1, 2, 1)]<br>start = 0", "output": "[0, 5, 3]"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int, int]], start: int) -> list[int] | None:\n    pass"
        },
        {
            "title": "Задача 44. Алгоритм Флойда-Уоршелла",
            "description": "Дан ориентированный взвешенный граф, заданный матрицей весов <b>adj</b>, где <b>adj[i][j]</b> &mdash; вес ребра из <b>i</b> в <b>j</b>, или <b>inf</b>, если ребра нет.<br><br>Найдите кратчайшие расстояния между всеми парами вершин.",
            "constraints": "1 &le; n &le; 100<br>-10<sup>6</sup> &le; w &le; 10<sup>6</sup>",
            "examples": [
                {"input": "inf = float('inf')<br>adj = [<br>[0, 3, inf],<br>[inf, 0, 1],<br>[2, inf, 0]<br>]", "output": "[<br>[0, 3, 4],<br>[3, 0, 1],<br>[2, 5, 0]<br>]"},
                {"input": "inf = float('inf')<br>adj = [<br>[0, 1, inf],<br>[inf, 0, 2],<br>[inf, inf, 0]<br>]", "output": "[<br>[0, 1, 3],<br>[inf, 0, 2],<br>[inf, inf, 0]<br>]"},
                {"input": "inf = float('inf')<br>adj = [<br>[0, 5, inf, 10],<br>[inf, 0, 3, inf],<br>[inf, inf, 0, 1],<br>[inf, inf, inf, 0]<br>]", "output": "[<br>[0, 5, 8, 9],<br>[inf, 0, 3, 4],<br>[inf, inf, 0, 1],<br>[inf, inf, inf, 0]<br>]"}
            ],
            "starter_code": "def solution(adj: list[list[float]]) -> list[list[float]]:\n    pass"
        },
        {
            "title": "Задача 45. Проверка цикла отрицательного веса",
            "description": "Дан ориентированный взвешенный граф, заданный списком рёбер <b>edges</b>. Определите, содержит ли граф цикл отрицательного веса.<br><br>Верните <b>True</b>, если цикл отрицательного веса существует, иначе <b>False</b>.",
            "constraints": "1 &le; n &le; 100<br>0 &le; m &le; n(n - 1)<br>-10<sup>6</sup> &le; w &le; 10<sup>6</sup>",
            "examples": [
                {"input": "n = 3<br>edges = [(0, 1, 1), (1, 2, -5), (2, 0, 1)]", "output": "True"},
                {"input": "n = 3<br>edges = [(0, 1, 2), (1, 2, 2), (2, 0, -3)]", "output": "False"},
                {"input": "n = 4<br>edges = [(0, 1, 1), (1, 2, -1), (2, 3, -1), (3, 1, -1)]", "output": "True"}
            ],
            "starter_code": "def solution(n: int, edges: list[tuple[int, int, int]]) -> bool:\n    pass"
        },
        {
            "title": "Задача 46. Прямой обход дерева (Preorder)",
            "description": "Дано бинарное дерево. Выполните прямой обход (корень-левый-правый).<br><br>Верните список значений узлов в порядке обхода.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "[1, 2, 4, 5, 3]"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "[2, 1, 3]"},
                {"input": "root = None", "output": "[]"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 47. Центрированный обход дерева (Inorder)",
            "description": "Дано бинарное дерево. Выполните центрированный обход (левый-корень-правый).<br><br>Верните список значений узлов в порядке обхода.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "[4, 2, 5, 1, 3]"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "[1, 2, 3]"},
                {"input": "root = None", "output": "[]"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 48. Обратный обход дерева (Postorder)",
            "description": "Дано бинарное дерево. Выполните обратный обход (левый-правый-корень).<br><br>Верните список значений узлов в порядке обхода.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "[4, 5, 2, 3, 1]"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "[1, 3, 2]"},
                {"input": "root = None", "output": "[]"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 49. Уровневый обход дерева (BFS)",
            "description": "Дано бинарное дерево. Выполните обход по уровням (слева направо).<br><br>Верните список значений узлов в порядке обхода.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 5<br>/ \\ \\<br>3 4 6<br><br>root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(5, None, TreeNode(6)))", "output": "[1, 2, 5, 3, 4, 6]"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "[2, 1, 3]"},
                {"input": "root = None", "output": "[]"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> list[int]:\n    pass"
        },
        {
            "title": "Задача 50. Высота дерева",
            "description": "Дано бинарное дерево. Найдите его высоту.<br><br>Высота дерева &mdash; это количество узлов на самом длинном пути от корня до листа.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "3"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "2"},
                {"input": "root = None", "output": "0"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> int:\n    pass"
        },
        {
            "title": "Задача 51. Ширина дерева",
            "description": "Дано бинарное дерево. Найдите его ширину.<br><br>Ширина дерева &mdash; это максимальное количество узлов на одном уровне.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "3"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "2"},
                {"input": "root = None", "output": "0"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> int:\n    pass"
        },
        {
            "title": "Задача 52. Проверка на сбалансированность",
            "description": "Дано бинарное дерево. Определите, является ли оно сбалансированным.<br><br>Дерево сбалансировано, если для каждого узла разница высот левого и правого поддеревьев не превышает 1.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "True"},
                {"input": "1<br> \\<br> 2<br>  \\<br>  3<br><br>root = TreeNode(1, None, TreeNode(2, None, TreeNode(3)))", "output": "False"},
                {"input": "root = None", "output": "True"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> bool:\n    pass"
        },
        {
            "title": "Задача 53. Проверка на бинарное дерево поиска",
            "description": "Дано бинарное дерево. Определите, является ли оно бинарным деревом поиска (BST).<br><br>В BST для каждого узла все значения в левом поддереве меньше значения узла, а все значения в правом поддереве больше.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "True"},
                {"input": "2<br>/ \\<br>5 3<br><br>root = TreeNode(2, TreeNode(5), TreeNode(3))", "output": "False"},
                {"input": "root = None", "output": "True"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> bool:\n    pass"
        },
        {
            "title": "Задача 54. Поиск в BST",
            "description": "Дано бинарное дерево поиска и значение <b>target</b>. Найдите узел с этим значением.<br><br>Верните <b>True</b>, если узел найден, иначе <b>False</b>.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))<br>target = 3", "output": "True"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))<br>target = 5", "output": "False"},
                {"input": "root = None<br>target = 1", "output": "False"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode, target: int) -> bool:\n    pass"
        },
        {
            "title": "Задача 55. Тупиковые узлы (листья)",
            "description": "Дано бинарное дерево. Найдите количество тупиковых узлов (листьев).<br><br>Тупиковый узел &mdash; это узел без потомков.",
            "constraints": "0 &le; n &le; 10<sup>4</sup>",
            "examples": [
                {"input": "1<br>/ \\<br>2 3<br>/ \\<br>4 5<br><br>root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))", "output": "3"},
                {"input": "2<br>/ \\<br>1 3<br><br>root = TreeNode(2, TreeNode(1), TreeNode(3))", "output": "2"},
                {"input": "root = None", "output": "0"}
            ],
            "starter_code": "class TreeNode:\n    def __init__(self, val=0, left=None, right=None):\n        self.val = val\n        self.left = left\n        self.right = right\n\ndef solution(root: TreeNode) -> int:\n    pass"
        },
        {
            "title": "Задача 56. Выбор интервалов",
            "description": "Дан список интервалов времени. Найдите максимальное количество непересекающихся интервалов.<br><br>Каждый интервал задается парой (начало, конец).",
            "constraints": "1 &le; n &le; 10<sup>4</sup><br>0 &le; start &lt; end &le; 10<sup>9</sup>",
            "examples": [
                {"input": "intervals = [(1, 3), (2, 4), (3, 5), (5, 7)]", "output": "3"},
                {"input": "intervals = [(1, 5), (2, 3), (4, 6)]", "output": "2"},
                {"input": "intervals = [(1, 2), (2, 3), (3, 4)]", "output": "3"}
            ],
            "starter_code": "def solution(intervals: list[tuple[int, int]]) -> int:\n    pass"
        },
        {
            "title": "Задача 57. Алгоритм Хаффмана",
            "description": "Даны частоты символов. Постройте коды Хаффмана для этих символов.<br><br>Верните словарь, где ключи &mdash; индексы символов, а значения &mdash; их коды Хаффмана.",
            "constraints": "1 &le; n &le; 100<br>1 &le; freq[i] &le; 10<sup>6</sup>",
            "examples": [
                {"input": "freqs = [5, 9, 12, 13, 16, 45]", "output": "{0: '1100', 1: '1101', 2: '100', 3: '101', 4: '111', 5: '0'}"},
                {"input": "freqs = [1, 1, 1, 1]", "output": "{0: '00', 1: '01', 2: '10', 3: '11'}"}
            ],
            "starter_code": "import heapq\n\ndef solution(freqs: list[int]) -> dict[int, str]:\n    pass"
        },
        {
            "title": "Задача 58. Соединение кабелей",
            "description": "Даны <b>n</b> кабелей разной длины. За один шаг можно соединить любые два кабеля, стоимость соединения равна сумме их длин.<br><br>Найдите минимальную суммарную стоимость объединения всех кабелей в один.",
            "constraints": "1 &le; n &le; 10<sup>5</sup><br>1 &le; length &le; 10<sup>6</sup>",
            "examples": [
                {"input": "ropes = [8, 4, 6, 12]", "output": "58"},
                {"input": "ropes = [1, 2, 3]", "output": "9"},
                {"input": "ropes = [5]", "output": "0"}
            ],
            "starter_code": "import heapq\n\ndef solution(ropes: list[int]) -> int:\n    pass"
        }
    ]

    prac_file = os.path.join(data_dir, 'practice.json')
    # Overwrite the file to make sure the format is updated
    with open(prac_file, 'w', encoding='utf-8') as f:
        json.dump(practice_data, f, ensure_ascii=False, indent=4)
    print(f"✅ Created/updated practice.json in {data_dir}")

def main():
    print("Running Environment Setup Validation...")
    check_command(['python3', '--version'], 'python3')
    check_command(['clang++', '--version'], 'clang++')
    
    try:
        import PyQt6
        print("✅ PyQt6 is installed.")
    except ImportError:
        print("❌ PyQt6 is NOT installed. Please run: pip3 install -r requirements.txt")

    create_dummy_data()
    print("Setup completed.")

if __name__ == '__main__':
    main()
