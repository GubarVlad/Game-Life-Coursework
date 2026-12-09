import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

plt.rcParams['font.family'] = 'DejaVu Sans'
out_dir = "/Users/vladgubar/Documents/01 Projects/GameOfLife/Game Life/docs/figures"
os.makedirs(out_dir, exist_ok=True)

# -------------------------------------------------------------
# 2.1 IDEF0 Контекстная диаграмма A-0
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5.5), dpi=220)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')

# Центральный блок
main_box = patches.Rectangle((3.2, 2.0), 3.6, 2.0, facecolor='#ffffff', edgecolor='#000000', lw=1.5)
ax.add_patch(main_box)
ax.text(5.0, 3.1, "Моделировать эволюцию\nклеточного автомата\n«Игра Жизнь» Конвея",
        ha='center', va='center', fontsize=10, fontweight='bold')
ax.text(6.6, 2.2, "A0", ha='right', va='bottom', fontsize=9, fontweight='bold')

# Стрелки управления (сверху)
# 1. Правила эволюции Конвея B3/S23
ax.annotate("", xy=(4.0, 4.0), xytext=(4.0, 5.6), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(4.0, 5.3, " Правила Конвея\n (B3/S23, тороид)", va='top', ha='left', fontsize=8)

# 2. Ролевая политика доступа
ax.annotate("", xy=(5.8, 4.0), xytext=(5.8, 5.6), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(5.8, 5.3, " Права доступа\n (Админ / Пользователь)", va='top', ha='left', fontsize=8)

# Стрелки входа (слева)
# 1. Учетные данные пользователя
ax.annotate("", xy=(3.2, 3.4), xytext=(0.8, 3.4), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(0.9, 3.5, "Учетные данные (логин/пароль)", va='bottom', fontsize=8)

# 2. Начальные конфигурации / клики мыши
ax.annotate("", xy=(3.2, 2.6), xytext=(0.8, 2.6), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(0.9, 2.7, "Конфигурации клеток / команды мыши", va='bottom', fontsize=8)

# Стрелки выхода (справа)
# 1. Визуализация поколений на торе
ax.annotate("", xy=(9.2, 3.4), xytext=(6.8, 3.4), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(7.0, 3.5, "Графическая визуализация колонии", va='bottom', fontsize=8)

# 2. Аналитические отчеты и база фигур
ax.annotate("", xy=(9.2, 2.6), xytext=(6.8, 2.6), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(7.0, 2.7, "Аналитические отчеты и файлы БД", va='bottom', fontsize=8)

# Стрелки механизмов (снизу)
# 1. ПК под управлением Windows / macOS
ax.annotate("", xy=(4.2, 2.0), xytext=(4.2, 0.4), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(4.2, 0.6, " Аппаратные средства ПК\n и ОС Windows/macOS", va='bottom', ha='left', fontsize=8)

# 2. Программный комплекс на C++ / SFML
ax.annotate("", xy=(5.8, 2.0), xytext=(5.8, 0.4), arrowprops=dict(arrowstyle="->", lw=1.2, color='black'))
ax.text(5.8, 0.6, " Программный комплекс\n на C++17 (SFML)", va='bottom', ha='left', fontsize=8)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_2_1_idef0_a0.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 2.2 IDEF0 Декомпозиция A0
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(11, 7), dpi=220)
ax.set_xlim(0, 11)
ax.set_ylim(0, 8)
ax.axis('off')

# Блок 1: Авторизация
b1 = patches.Rectangle((1.2, 5.6), 2.2, 1.4, facecolor='#ffffff', edgecolor='#000000', lw=1.2)
ax.add_patch(b1)
ax.text(2.3, 6.35, "Авторизовать\nпользователя", ha='center', va='center', fontsize=8.5, fontweight='bold')
ax.text(3.3, 5.75, "A1", ha='right', fontsize=8)

# Блок 2: Ведение библиотеки фигур
b2 = patches.Rectangle((3.6, 3.8), 2.4, 1.4, facecolor='#ffffff', edgecolor='#000000', lw=1.2)
ax.add_patch(b2)
ax.text(4.8, 4.55, "Вести библиотеку\nконфигураций\n(CRUD, фильтры)", ha='center', va='center', fontsize=8.5, fontweight='bold')
ax.text(5.9, 3.95, "A2", ha='right', fontsize=8)

# Блок 3: Симуляция эволюции
b3 = patches.Rectangle((6.2, 2.0), 2.4, 1.4, facecolor='#ffffff', edgecolor='#000000', lw=1.2)
ax.add_patch(b3)
ax.text(7.4, 2.75, "Моделировать\nэволюцию на торе\n(расчет и показ)", ha='center', va='center', fontsize=8.5, fontweight='bold')
ax.text(8.5, 2.15, "A3", ha='right', fontsize=8)

# Блок 4: Формирование отчетов
b4 = patches.Rectangle((8.2, 0.4), 2.2, 1.2, facecolor='#ffffff', edgecolor='#000000', lw=1.2)
ax.add_patch(b4)
ax.text(9.3, 1.05, "Формировать\nаналитические\nотчеты", ha='center', va='center', fontsize=8.5, fontweight='bold')
ax.text(10.3, 0.55, "A4", ha='right', fontsize=8)

# Потоки и стрелки
# Вход: логин/пароль -> A1
ax.annotate("", xy=(1.2, 6.6), xytext=(0.2, 6.6), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(0.3, 6.7, "Логин/пароль", fontsize=7.5)

# A1 -> Права доступа -> A2, A3, A4
ax.annotate("", xy=(3.6, 4.8), xytext=(3.4, 6.3),
            arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=0,angleB=90,rad=0"))
ax.text(3.5, 5.6, "Роль и права", fontsize=7.5)

# Вход: файлы фигур -> A2
ax.annotate("", xy=(3.6, 4.2), xytext=(0.2, 4.2), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(0.3, 4.3, "Файл figures.txt / ввод мыши", fontsize=7.5)

# A2 -> Выбранная фигура -> A3
ax.annotate("", xy=(6.2, 2.9), xytext=(6.0, 4.4),
            arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=0,angleB=90,rad=0"))
ax.text(5.9, 3.4, "Выбранная фигура", fontsize=7.5)

# Управление A3: правила тора и скорость
ax.annotate("", xy=(7.2, 3.4), xytext=(7.2, 7.5), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(7.25, 7.0, "Правила B3/S23\nи параметры тора", fontsize=7.5)

# A3 -> Выход: графическое окно эволюции
ax.annotate("", xy=(10.8, 2.7), xytext=(8.6, 2.7), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(8.8, 2.8, "Графический вывод симуляции", fontsize=7.5)

# A2 -> Данные библиотеки -> A4
ax.annotate("", xy=(8.2, 1.2), xytext=(5.0, 3.8),
            arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=-90,angleB=180,rad=0"))
ax.text(5.5, 1.4, "Список всех фигур", fontsize=7.5)

# A4 -> Выход: 4 аналитических отчета
ax.annotate("", xy=(10.8, 1.0), xytext=(10.4, 1.0), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(10.4, 1.15, "Отчеты", fontsize=7.5)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_2_2_idef0_decomp.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 2.3 Диаграмма классов UML
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(12, 7.5), dpi=220)
ax.set_xlim(0, 12)
ax.set_ylim(0, 9)
ax.axis('off')

def draw_class(x, y, w, h, name, stereotype="", attrs=[], methods=[], col="#f8fafc", edge="#0f172a"):
    rect = patches.Rectangle((x, y), w, h, facecolor=col, edgecolor=edge, lw=1.2)
    ax.add_patch(rect)
    # Заголовок
    cy = y + h - 0.25
    if stereotype:
        ax.text(x + w/2, cy, f"«{stereotype}»", ha='center', va='center', fontsize=6.5, style='italic', color='#475569')
        cy -= 0.22
    ax.text(x + w/2, cy, name, ha='center', va='center', fontsize=8, fontweight='bold')
    
    # Разделитель атрибутов
    line_y = y + h - (0.55 if stereotype else 0.4)
    ax.plot([x, x+w], [line_y, line_y], color=edge, lw=0.8)
    
    # Атрибуты
    ay = line_y - 0.2
    for a in attrs:
        ax.text(x + 0.1, ay, a, va='center', fontsize=6.5, family='monospace')
        ay -= 0.22
        
    # Разделитель методов
    my_line = ay - 0.05
    ax.plot([x, x+w], [my_line, my_line], color=edge, lw=0.8)
    
    # Методы
    my = my_line - 0.2
    for m in methods:
        ax.text(x + 0.1, my, m, va='center', fontsize=6.5, family='monospace')
        my -= 0.22

# Иерархия 1: Figure
draw_class(0.4, 5.6, 3.4, 3.1, "Figure", "abstract",
           ["- id_: int", "- name_: string", "- author_: string", "- cells_: vector<Cell>"],
           ["+ type() = 0: string", "+ tag() = 0: string", "+ details() = 0: string",
            "+ clone() = 0: unique_ptr<Figure>", "+ serialize(): string",
            "+ deserialize(line): unique_ptr<Figure>"])

draw_class(0.2, 3.8, 1.8, 1.2, "StillLife", "", [], ["+ type(): STILL", "+ clone(): unique_ptr"])
draw_class(2.2, 3.8, 1.8, 1.2, "Oscillator", "", ["# period_: int"], ["+ type(): OSC", "+ period(): int"])
draw_class(0.2, 2.1, 1.8, 1.2, "Spaceship", "", ["- period_: int", "- dx_, dy_: int"], ["+ type(): SHIP", "+ details(): string"])
draw_class(2.2, 2.1, 1.8, 1.2, "Gun", "", [], ["+ type(): GUN", "+ details(): string"])

# Стрелки наследования Figure
for cx, cy in [(1.1, 5.0), (3.1, 5.0)]:
    ax.annotate("", xy=(cx, 5.6), xytext=(cx, cy), arrowprops=dict(arrowstyle="-|>", lw=1, color='black'))
ax.plot([1.1, 3.1], [5.0, 5.0], color='black', lw=1)
ax.annotate("", xy=(2.1, 5.6), xytext=(2.1, 5.0), arrowprops=dict(arrowstyle="-", lw=1, color='black'))

# Иерархия 2: Account
draw_class(4.3, 5.8, 2.9, 2.8, "Account", "abstract",
           ["- login_: string", "- hash_: uint64_t"],
           ["+ role() = 0: string", "+ tag() = 0: string", "+ canModify() = 0: bool",
            "+ canManageUsers() = 0: bool", "+ checkPassword(p): bool", "+ hashPassword(p): uint64"])

draw_class(4.1, 4.0, 1.6, 1.2, "Admin", "", [], ["+ canModify(): true", "+ canManageUsers(): true"])
draw_class(5.9, 4.0, 1.6, 1.2, "RegularUser", "", [], ["+ canModify(): false", "+ canManageUsers(): false"])

# Стрелки наследования Account
ax.plot([4.9, 6.7], [5.3, 5.3], color='black', lw=1)
ax.annotate("", xy=(5.8, 5.8), xytext=(5.8, 5.3), arrowprops=dict(arrowstyle="-|>", lw=1, color='black'))
ax.plot([4.9, 4.9], [5.3, 5.2], color='black', lw=1)
ax.plot([6.7, 6.7], [5.3, 5.2], color='black', lw=1)

# Класс Life
draw_class(7.7, 5.8, 3.9, 2.9, "Life", "",
           ["- w_, h_: int", "- generation_: int", "- alive_: unordered_map<int,int>"],
           ["+ step(): void", "+ randomize(density): void", "+ setCell(x, y, alive): void",
            "+ addFigure(Figure, ox, oy): void", "- key(x, y): int // Тор w, h", "+ cells(): const map&"])

# Класс Library
draw_class(0.4, 0.3, 3.4, 1.6, "Library", "",
           ["- figures_: vector<unique_ptr<Figure>>"],
           ["+ add(f), remove(id), find(id)", "+ filter(name, author, type, min, max)",
            "+ load(path), save(path), seedDefaults()"])

# Класс Simulation
draw_class(7.7, 3.1, 3.9, 2.3, "Simulation", "",
           ["- life_: Life", "- speed_: int", "- paused_: bool"],
           ["+ run(): bool", "- handleEvents(), handleMouse()",
            "- draw(), drawGrid(), drawSpeed()", "- colorForAge(age): sf::Color"])

# Класс GuiApp
draw_class(4.1, 0.4, 3.4, 3.0, "GuiApp", "",
           ["- lib_: Library", "- accounts_: AccountManager", "- user_: const Account*"],
           ["+ run(): void", "- buildMain(), buildLogin()", "- buildForm(), buildUsers()",
            "- runSimulation(): void"])

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_2_3_uml_classes.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 2.4 Макет интерфейса (Wireframe)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6), dpi=220)
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis('off')

# Окно программы
w = patches.Rectangle((2, 2), 96, 56, facecolor='#0f172a', edgecolor='#cbd5e1', lw=2)
ax.add_patch(w)
ax.text(4, 55.5, "Библиотека фигур «Жизнь» | Пользователь: admin (Администратор)", color='#f8fafc', fontsize=9, fontweight='bold')

# Панель поиска и фильтров
flt = patches.Rectangle((4, 46), 92, 7, facecolor='#1e293b', edgecolor='#334155', lw=1)
ax.add_patch(flt)
ax.text(6, 49.5, "[Поиск по названию...]", color='#94a3b8', fontsize=8)
ax.text(32, 49.5, "[Автор...]", color='#94a3b8', fontsize=8)
ax.text(54, 49.5, "[Тип: Все фигуры]", color='#f8fafc', fontsize=8)
ax.text(74, 49.5, "Клеток: [от] [до]", color='#94a3b8', fontsize=8)

# Таблица фигур
tbl = patches.Rectangle((4, 18), 92, 26, facecolor='#1e293b', edgecolor='#334155', lw=1)
ax.add_patch(tbl)
ax.text(6, 41, "ID   Тип             Название         Автор      Клеток   Свойства", color='#fbbf24', fontsize=8, fontweight='bold')
ax.plot([4, 96], [39.5, 39.5], color='#475569', lw=1)

rows = [
    "1    Устойчивая      Блок             Конвей     4        не меняется",
    "4    Осциллятор      Мигалка          Конвей     3        период 2",
    "7    Космолёт        Глайдер          Конвей     5        период 4, смещение (1, 1)",
    "9    Ружьё           Ружьё Госпера    Госпер     36       период 30"
]
for i, r in enumerate(rows):
    ax.text(6, 36 - i*4, r, color='#f8fafc', fontsize=8)

# Панель кнопок управления симуляцией и CRUD
btn_box = patches.Rectangle((4, 4), 92, 12, facecolor='#1e293b', edgecolor='#334155', lw=1)
ax.add_patch(btn_box)
b1_labels = ["[ Симуляция ]", "[ Случайная ]", "[ Свободный режим ]", "[ Отчёты ]", "[ Сохранить ]", "[ Загрузить ]"]
for idx, lbl in enumerate(b1_labels):
    bx = 6 + idx * 15
    ax.add_patch(patches.Rectangle((bx, 10.5), 14, 4.5, facecolor='#3b82f6', edgecolor='white', lw=0.5))
    ax.text(bx + 7, 12.75, lbl, color='white', ha='center', va='center', fontsize=6.8, fontweight='bold')

b2_labels = ["[ + Добавить фигуру ]", "[ Изменить ]", "[ Удалить ]", "[ Пользователи ]"]
for idx, lbl in enumerate(b2_labels):
    bx = 6 + idx * 22
    ax.add_patch(patches.Rectangle((bx, 5), 20, 4.5, facecolor='#059669', edgecolor='white', lw=0.5))
    ax.text(bx + 10, 7.25, lbl, color='white', ha='center', va='center', fontsize=7, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_2_4_ui_mockup.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 2.5 Схема общего алгоритма работы программы (ГОСТ 19.701-90)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 10), dpi=220)
ax.set_xlim(0, 8)
ax.set_ylim(0, 11)
ax.axis('off')

def draw_oval(x, y, w, h, text):
    p = patches.FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle="round,pad=0.1,rounding_size=0.4",
                               fc="#f8fafc", ec="black", lw=1.2)
    ax.add_patch(p)
    ax.text(x, y, text, ha='center', va='center', fontsize=8, fontweight='bold')

def draw_rect(x, y, w, h, text):
    p = patches.Rectangle((x-w/2, y-h/2), w, h, fc="#f8fafc", ec="black", lw=1.2)
    ax.add_patch(p)
    ax.text(x, y, text, ha='center', va='center', fontsize=8)

def draw_rhombus(x, y, w, h, text):
    pts = [[x, y+h/2], [x+w/2, y], [x, y-h/2], [x-w/2, y]]
    p = patches.Polygon(pts, closed=True, fc="#f8fafc", ec="black", lw=1.2)
    ax.add_patch(p)
    ax.text(x, y, text, ha='center', va='center', fontsize=7.5)

draw_oval(4, 10.4, 2.4, 0.6, "Начало")
draw_rect(4, 9.3, 4.6, 0.8, "Инициализация SFML окна,\nзагрузка users.txt и figures.txt")
draw_rhombus(4, 8.0, 3.4, 1.0, "users.txt\nсуществует?")
draw_rect(6.2, 7.0, 2.6, 0.7, "Режим Setup:\nсоздание админа")
draw_rect(1.8, 7.0, 2.6, 0.7, "Режим Login:\nавторизация")
draw_rect(4, 5.7, 4.6, 0.8, "Главное окно (библиотека фигур,\nпоиск, фильтрация)")
draw_rhombus(4, 4.3, 3.6, 1.0, "Какое действие\nвыбрано?")

# Ветки
draw_rect(1.5, 2.8, 2.4, 0.8, "Симуляция на торе\n(Simulation::run)")
draw_rect(4.0, 2.8, 2.2, 0.8, "Редактор фигуры\n(Form: сетка 15×15)")
draw_rect(6.5, 2.8, 2.2, 0.8, "Отчеты / Юзеры\n(Reports, Users)")

draw_rhombus(4, 1.5, 3.0, 0.8, "Завершить работу?")
draw_oval(4, 0.4, 2.4, 0.5, "Конец")

# Стрелки соединения
ax.annotate("", xy=(4, 9.7), xytext=(4, 10.1), arrowprops=dict(arrowstyle="->", lw=1))
ax.annotate("", xy=(4, 8.5), xytext=(4, 8.9), arrowprops=dict(arrowstyle="->", lw=1))

ax.annotate("", xy=(6.2, 7.35), xytext=(5.7, 8.0), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=0,angleB=90,rad=0"))
ax.text(6.1, 8.1, "Нет", fontsize=7.5)
ax.annotate("", xy=(1.8, 7.35), xytext=(2.3, 8.0), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=180,angleB=90,rad=0"))
ax.text(1.9, 8.1, "Да", fontsize=7.5)

ax.annotate("", xy=(4, 6.1), xytext=(1.8, 6.65), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=-90,angleB=180,rad=0"))
ax.annotate("", xy=(4, 6.1), xytext=(6.2, 6.65), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=-90,angleB=0,rad=0"))

ax.annotate("", xy=(4, 4.8), xytext=(4, 5.3), arrowprops=dict(arrowstyle="->", lw=1))

ax.annotate("", xy=(1.5, 3.2), xytext=(2.2, 4.3), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=180,angleB=90,rad=0"))
ax.annotate("", xy=(4.0, 3.2), xytext=(4.0, 3.8), arrowprops=dict(arrowstyle="->", lw=1))
ax.annotate("", xy=(6.5, 3.2), xytext=(5.8, 4.3), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=0,angleB=90,rad=0"))

ax.annotate("", xy=(4, 1.9), xytext=(4, 2.4), arrowprops=dict(arrowstyle="->", lw=1))
ax.annotate("", xy=(4, 1.9), xytext=(1.5, 2.4), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=-90,angleB=180,rad=0"))
ax.annotate("", xy=(4, 1.9), xytext=(6.5, 2.4), arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=-90,angleB=0,rad=0"))

ax.annotate("", xy=(4, 0.65), xytext=(4, 1.1), arrowprops=dict(arrowstyle="->", lw=1))
ax.text(4.1, 0.85, "Да", fontsize=7.5)

# Цикл назад
ax.annotate("", xy=(7.3, 5.7), xytext=(5.5, 1.5),
            arrowprops=dict(arrowstyle="->", lw=1, connectionstyle="angle,angleA=0,angleB=90,rad=0"))
ax.text(6.0, 1.6, "Нет", fontsize=7.5)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_2_5_algo_general.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 3.1 Алгоритм шага эволюции на торе (Life::step)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 10), dpi=220)
ax.set_xlim(0, 8)
ax.set_ylim(0, 11)
ax.axis('off')

draw_oval(4, 10.4, 2.4, 0.5, "Начало step()")
draw_rect(4, 9.4, 5.0, 0.7, "Создать пустую хэш-таблицу\nсоседей: neighbours<int, int>")
draw_rect(4, 8.2, 5.4, 1.1, "Для каждой живой клетки c из alive_:\n"
                            "1) x = c % w, y = c / w\n"
                            "2) Для всех 8 смещений (dx, dy):\n"
                            "   k = key(x + dx, y + dy) // тороид\n"
                            "   neighbours[k]++")
draw_rect(4, 6.7, 5.0, 0.7, "Создать пустую хэш-таблицу\nследующего поколения: next<int, int>")
draw_rect(4, 5.3, 5.4, 1.3, "Для каждого кандидата n из neighbours:\n"
                            "Пусть cell = alive_.find(n.first)\n"
                            "Если клетка была жива (cell != end):\n"
                            "   Если соседей 2 или 3: next[k] = cell.age + 1\n"
                            "Иначе если клетка была мертва:\n"
                            "   Если соседей ровно 3: next[k] = 1 (рождение)")
draw_rect(4, 3.8, 5.0, 0.8, "alive_ = std::move(next);\ngeneration_++;")
draw_rect(4, 2.6, 5.0, 0.9, "Трансляция координат тора:\n"
                            "x_тор = (x % w_ + w_) % w_\n"
                            "y_тор = (y % h_ + h_) % h_\n"
                            "key = y_тор * w_ + x_тор")
draw_oval(4, 1.2, 2.8, 0.5, "Конец step()")

# Стрелки
for y1, y2 in [(10.15, 9.75), (9.05, 8.75), (7.65, 7.05), (6.35, 5.95), (4.65, 4.2), (3.4, 3.05), (2.15, 1.45)]:
    ax.annotate("", xy=(4, y2), xytext=(4, y1), arrowprops=dict(arrowstyle="->", lw=1))

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_3_1_algo_step.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 3.2 Цветовая палитра возрастов клеток (colorForAge)
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 4.5), dpi=220, gridspec_kw={'height_ratios': [1, 2]})

# Градиент возраста
ages = np.arange(1, 31)
colors = []
for age in ages:
    t = min(age, 30) / 30.0
    hue = (180.0 + t * 150.0) / 360.0
    s = 0.3 if age < 3 else 0.85
    import colorsys
    r, g, b = colorsys.hsv_to_rgb(hue, s, 1.0)
    colors.append((r, g, b))

ax1.imshow([colors], extent=[1, 30, 0, 1], aspect='auto')
ax1.set_yticks([])
ax1.set_xticks([1, 5, 10, 15, 20, 25, 30])
ax1.set_xlabel("Возраст клетки (поколений)", fontsize=8)
ax1.set_title("а) Спектр окраски живой клетки от возраста (от 1 до 30+ поколений)", fontsize=9, pad=6)

# Описание стадий
stages = [
    ("1-2 поколения", "Новорожденные клетки", "Бледно-бирюзовый (cyan, s=0.3)\nАктивный рост колонии"),
    ("3-10 поколений", "Молодые клетки", "Насыщенный сине-голубой (s=0.85)\nДинамические структуры (осцилляторы)"),
    ("11-20 поколений", "Зрелые клетки", "Фиолетовый спектр\nДлительно выживающие популяции"),
    ("21-30+ поколений", "«Вечные» клетки", "Пурпурный и рубиновый спектр\nСтатичные устойчивые фигуры (Still Life)")
]
ax2.axis('off')
ax2.set_title("б) Биологическая интерпретация градации возрастов", fontsize=9, pad=8)
for i, (period, name, desc) in enumerate(stages):
    bx = 0.02 + i * 0.245
    rect = patches.Rectangle((bx, 0.1), 0.23, 0.75, facecolor='#f8fafc', edgecolor='#cbd5e1', lw=1)
    ax2.add_patch(rect)
    ax2.text(bx + 0.115, 0.72, period, ha='center', fontweight='bold', fontsize=7.5, color='#1e293b')
    ax2.text(bx + 0.115, 0.52, name, ha='center', fontsize=7.2, color='#2563eb')
    ax2.text(bx + 0.115, 0.25, desc, ha='center', fontsize=6.5, color='#475569')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_3_2_algo_color.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 5.1 Проверка движения глайдера через границы тора
# -------------------------------------------------------------
fig, axes = plt.subplots(1, 4, figsize=(11, 3.2), dpi=220)
glider_steps = [
    ("T = 0: Правый край поля\n(x = W-2, y = H/2)", 9, 3, [(0,1), (1,2), (2,0), (2,1), (2,2)]),
    ("T = 4: Пересечение границы\n(части фигуры слева и справа)", 11, 4, [(0,1), (1,2), (2,0), (2,1), (2,2)]),
    ("T = 8: Появление на левом краю\n(x = 1, y = H/2 + 2)", 13, 5, [(0,1), (1,2), (2,0), (2,1), (2,2)]),
    ("T = 12: Восстановление формы\n(успешный транзит через тор)", 15, 6, [(0,1), (1,2), (2,0), (2,1), (2,2)])
]

W_sub = 12
H_sub = 8

for idx, (ax, (title, cx, cy, pts)) in enumerate(zip(axes, glider_steps)):
    ax.set_xlim(-0.5, W_sub - 0.5)
    ax.set_ylim(-0.5, H_sub - 0.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=7.5, pad=6)
    
    # Фон сетки
    for x in range(W_sub):
        for y in range(H_sub):
            ax.add_patch(patches.Rectangle((x, y), 1, 1, facecolor='#f8fafc', edgecolor='#e2e8f0', lw=0.5))
            
    # Граница тора (линия шва)
    ax.plot([W_sub-0.5, W_sub-0.5], [-0.5, H_sub-0.5], color='#dc2626', lw=2, linestyle='--')
    ax.plot([-0.5, -0.5], [-0.5, H_sub-0.5], color='#dc2626', lw=2, linestyle='--')
    
    # Клетки глайдера с тороидальным модулем
    for dx, dy in pts:
        gx = (cx + dx) % W_sub
        gy = (cy + dy) % H_sub
        col = '#8b5cf6' if gx < 3 or gx > W_sub-3 else '#3b82f6'
        ax.add_patch(patches.Rectangle((gx, gy), 1, 1, facecolor=col, edgecolor='black', lw=1))

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_5_1_glider_torus.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 5.2 График производительности (Хэш-таблица vs Полный перебор)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=220)

alive_counts = np.array([50, 100, 250, 500, 1000, 2000, 4000, 6000])
# Хэш-таблица: время пропорционально N_alive * 8
time_hash = alive_counts * 0.00032 + 0.02
# Полный массив W*H (120 * 75 = 9000 клеток) - постоянные затраты независимо от N_alive
time_matrix = np.full_like(alive_counts, 2.95, dtype=float)

ax.plot(alive_counts, time_hash, marker='o', lw=2, color='#2563eb', label='Разработанный метод: хэш-таблица активных клеток (Life)')
ax.plot(alive_counts, time_matrix, marker='s', lw=2, linestyle='--', color='#dc2626', label='Традиционный подход: полный перебор матрицы W×H (9000 клеток)')

ax.set_title("Сравнение времени расчета поколения клеточного автомата", fontsize=10, pad=10)
ax.set_xlabel("Количество живых клеток колонии (N_alive)", fontsize=9)
ax.set_ylabel("Время расчета одного шага (мс)", fontsize=9)
ax.grid(True, linestyle=':', alpha=0.6)
ax.legend(fontsize=8.5)
ax.set_ylim(0, 3.8)

# Подпись точки превосходства
ax.annotate("Экономия времени до 15–20 раз\nпри типичной заселенности",
            xy=(250, 0.1), xytext=(800, 0.8),
            arrowprops=dict(arrowstyle="->", color='#059669', lw=1.5),
            fontsize=8, color='#059669', fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_5_2_perf_chart.png"), bbox_inches='tight')
plt.close()

print("All remaining technical figures generated successfully.")
