import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

plt.rcParams['font.family'] = 'DejaVu Sans'
out_dir = "/Users/vladgubar/Documents/01 Projects/GameOfLife/Game Life/docs/figures"

# -------------------------------------------------------------
# 4.1 Экран авторизации (Login / Setup)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

# Фон окна
ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))

# Карточка авторизации по центру
card = patches.Rectangle((400, 200), 400, 350, facecolor='#1a1a32', edgecolor='#ffdc5a', lw=1.5)
ax.add_patch(card)

ax.text(600, 500, "Библиотека фигур «Жизнь»", ha='center', va='center', color='#ffdc5a', fontsize=14, fontweight='bold')
ax.text(600, 460, "Авторизация в системе", ha='center', va='center', color='#ebebf5', fontsize=11)

# Поле Логин
ax.add_patch(patches.Rectangle((450, 380), 300, 42, facecolor='#0c0c18', edgecolor='#3b82f6', lw=1.2))
ax.text(465, 401, "admin", color='#ebebf5', fontsize=10, va='center')

# Поле Пароль
ax.add_patch(patches.Rectangle((450, 315), 300, 42, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(465, 336, "••••••••", color='#ebebf5', fontsize=12, va='center')

# Кнопка Войти
ax.add_patch(patches.Rectangle((450, 240), 300, 46, facecolor='#ffdc5a', edgecolor='black', lw=0.5))
ax.text(600, 263, "Войти", color='#0c0c18', fontsize=11, fontweight='bold', ha='center', va='center')

# Подсказка снизу
ax.text(600, 160, "Ролевая модель: Администратор (полный доступ) / Пользователь (просмотр и симуляция)",
        ha='center', va='center', color='#8c8caa', fontsize=8.5)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_1_screen_login.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4.2 Главный экран библиотеки фигур
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))

# Верхняя строка: приветствие и статус
ax.text(20, 725, "Библиотека фигур «Жизнь»", color='#ffdc5a', fontsize=13, fontweight='bold', va='center')
ax.text(400, 725, "Вы вошли как: admin (Администратор)  |  Всего фигур: 9  |  Показано: 9", color='#ebebf5', fontsize=9.5, va='center')
ax.add_patch(patches.Rectangle((1060, 708), 120, 34, facecolor='#ff6e6e', edgecolor='none'))
ax.text(1120, 725, "Выйти", color='white', fontsize=9.5, fontweight='bold', ha='center', va='center')

# Панель фильтров
ax.add_patch(patches.Rectangle((20, 650), 1160, 44, facecolor='#1a1a32', edgecolor='#333355', lw=1))
ax.add_patch(patches.Rectangle((30, 655), 220, 34, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(45, 672, "Поиск по названию...", color='#8c8caa', fontsize=8.5, va='center')

ax.add_patch(patches.Rectangle((260, 655), 180, 34, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(275, 672, "Автор: все", color='#8c8caa', fontsize=8.5, va='center')

ax.add_patch(patches.Rectangle((450, 655), 180, 34, facecolor='#252545', edgecolor='#ffdc5a', lw=1))
ax.text(540, 672, "Тип: Все фигуры", color='#ffdc5a', fontsize=8.5, ha='center', va='center')

ax.add_patch(patches.Rectangle((640, 655), 70, 34, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(675, 672, "Мин.", color='#8c8caa', fontsize=8.5, ha='center', va='center')

ax.add_patch(patches.Rectangle((720, 655), 70, 34, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(755, 672, "Макс.", color='#8c8caa', fontsize=8.5, ha='center', va='center')

ax.add_patch(patches.Rectangle((800, 655), 120, 34, facecolor='#3b82f6', edgecolor='none'))
ax.text(860, 672, "Применить", color='white', fontsize=8.5, fontweight='bold', ha='center', va='center')

ax.add_patch(patches.Rectangle((930, 655), 110, 34, facecolor='#404060', edgecolor='none'))
ax.text(985, 672, "Сбросить", color='#ebebf5', fontsize=8.5, ha='center', va='center')

# Таблица фигур
ax.add_patch(patches.Rectangle((20, 140), 1160, 490, facecolor='#141428', edgecolor='#252545', lw=1))

# Заголовок таблицы
ax.add_patch(patches.Rectangle((20, 595), 1160, 35, facecolor='#1e1e38'))
ax.text(40, 612, "ID", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(90, 612, "Тип фигуры", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(260, 612, "Название", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(460, 612, "Автор", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(620, 612, "Клеток", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(730, 612, "Размер", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')
ax.text(850, 612, "Особенности / Свойства", color='#ffdc5a', fontsize=8.5, fontweight='bold', va='center')

table_data = [
    ("1", "Устойчивая", "Блок", "Конвей", "4", "2 × 2", "не меняется (Still Life)", False),
    ("2", "Устойчивая", "Улей", "Конвей", "6", "4 × 3", "не меняется (Still Life)", False),
    ("3", "Устойчивая", "Каравай", "Конвей", "7", "4 × 4", "не меняется (Still Life)", False),
    ("4", "Осциллятор", "Мигалка", "Конвей", "3", "3 × 1", "период 2", False),
    ("5", "Осциллятор", "Жаба", "Конвей", "6", "4 × 2", "период 2", False),
    ("6", "Осциллятор", "Маяк", "Конвей", "6", "4 × 4", "период 2", False),
    ("7", "Космолёт", "Глайдер", "Конвей", "5", "3 × 3", "период 4, скорость c/4, смещение (1, 1)", True),
    ("8", "Космолёт", "Лёгкий космолёт", "Конвей", "9", "5 × 4", "период 4, скорость c/2, смещение (2, 0)", False),
    ("9", "Ружьё", "Ружьё Госпера", "Госпер", "36", "36 × 9", "период 30, испускает глайдеры", False)
]

for idx, (fid, ftype, fname, fauthor, fcells, fdim, fprop, is_sel) in enumerate(table_data):
    ry = 550 - idx * 45
    if is_sel:
        ax.add_patch(patches.Rectangle((20, ry), 1160, 42, facecolor='#2a2a50', edgecolor='#ffdc5a', lw=1.2))
    else:
        bg_col = '#181830' if idx % 2 == 0 else '#141428'
        ax.add_patch(patches.Rectangle((20, ry), 1160, 42, facecolor=bg_col))
        
    txt_col = '#ffdc5a' if is_sel else '#ebebf5'
    ax.text(40, ry + 21, fid, color=txt_col, fontsize=8.5, va='center')
    ax.text(90, ry + 21, ftype, color=txt_col, fontsize=8.5, va='center')
    ax.text(260, ry + 21, fname, color=txt_col, fontsize=8.5, fontweight='bold', va='center')
    ax.text(460, ry + 21, fauthor, color=txt_col, fontsize=8.5, va='center')
    ax.text(620, ry + 21, fcells, color=txt_col, fontsize=8.5, va='center')
    ax.text(730, ry + 21, fdim, color=txt_col, fontsize=8.5, va='center')
    ax.text(850, ry + 21, fprop, color=txt_col, fontsize=8.5, va='center')

# Панель нижних кнопок
btns_row1 = [("Симуляция выбранной", '#3b82f6'), ("Случайная симуляция", '#2563eb'),
             ("Свободный режим", '#1d4ed8'), ("Отчёты", '#8b5cf6'),
             ("Сохранить", '#059669'), ("Загрузить", '#047857')]

for i, (lbl, col) in enumerate(btns_row1):
    bx = 20 + i * 195
    ax.add_patch(patches.Rectangle((bx, 75), 185, 40, facecolor=col, edgecolor='none'))
    ax.text(bx + 92, 95, lbl, color='white', fontsize=8, fontweight='bold', ha='center', va='center')

btns_row2 = [("Добавить фигуру", '#d97706'), ("Изменить", '#b45309'),
             ("Удалить", '#dc2626'), ("Пользователи", '#475569')]

for i, (lbl, col) in enumerate(btns_row2):
    bx = 20 + i * 195
    ax.add_patch(patches.Rectangle((bx, 20), 185, 40, facecolor=col, edgecolor='none'))
    ax.text(bx + 92, 40, lbl, color='white', fontsize=8, fontweight='bold', ha='center', va='center')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_2_screen_main.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4.3 Интерактивный редактор фигур (Form)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))
ax.text(20, 725, "Редактор конфигурации (создание новой фигуры)", color='#ffdc5a', fontsize=12, fontweight='bold')

# Левая колонка: параметры
ax.add_patch(patches.Rectangle((20, 200), 400, 500, facecolor='#1a1a32', edgecolor='#333355', lw=1))
ax.text(40, 670, "Тип фигуры: [ Космолёт ]", color='#ffdc5a', fontsize=9.5, fontweight='bold')
ax.text(40, 620, "Название:   [ Тяжёлый космолёт ]", color='#ebebf5', fontsize=9)
ax.text(40, 570, "Автор:      [ Джон Конвей ]", color='#ebebf5', fontsize=9)
ax.text(40, 520, "Период T:   [ 4 ]", color='#ebebf5', fontsize=9)
ax.text(40, 470, "Смещение dx, dy: [ 2, 0 ]", color='#ebebf5', fontsize=9)
ax.text(40, 400, "Информация о фигуре:\nКлеток в сетке: 13\nРазмерность: 7 × 5 клеток\nСмещение центра: автоцентрирование",
        color='#8c8caa', fontsize=8.5)

# Кнопки управления редактором
ax.add_patch(patches.Rectangle((40, 290), 160, 38, facecolor='#059669', edgecolor='none'))
ax.text(120, 309, "Сохранить", color='white', fontsize=8.5, fontweight='bold', ha='center', va='center')

ax.add_patch(patches.Rectangle((220, 290), 160, 38, facecolor='#dc2626', edgecolor='none'))
ax.text(300, 309, "Очистить сетку", color='white', fontsize=8.5, ha='center', va='center')

ax.add_patch(patches.Rectangle((40, 230), 340, 38, facecolor='#404060', edgecolor='none'))
ax.text(210, 249, "Назад в библиотеку", color='#ebebf5', fontsize=8.5, ha='center', va='center')

# Правая колонка: интерактивная сетка 15x15
grid_ox, grid_oy = 480, 180
grid_s = 32
ax.text(grid_ox, 700, "Интерактивная матрица редактирования (15 × 15 клеток):", color='#ebebf5', fontsize=10, fontweight='bold')
ax.text(grid_ox, 680, "ЛКМ - поставить/снять клетку | Координаты транслируются в вектор Cells", color='#8c8caa', fontsize=8)

for gx in range(15):
    for gy in range(15):
        cell_col = '#1a1a32'
        # Нарисуем фигуру HWSS
        is_alive = False
        # HWSS pattern in center
        if (gx, gy) in [(5,5),(6,5),(7,5),(8,5),(9,5),(10,5),(4,6),(10,6),(10,7),(4,8),(9,8),(6,9),(7,9)]:
            is_alive = True
            cell_col = '#ffdc5a'
            
        rect = patches.Rectangle((grid_ox + gx*grid_s, grid_oy + (14-gy)*grid_s), grid_s-2, grid_s-2,
                                 facecolor=cell_col, edgecolor='#3b82f6' if is_alive else '#333355', lw=1)
        ax.add_patch(rect)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_3_screen_editor.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4.4 Экран моделирования на торе с цветовой градацией
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))

# Сетка симуляции
cell_sz = 10
for x in range(0, 1200, 100):
    ax.plot([x, x], [0, 750], color='#1e1e38', lw=0.5)
for y in range(0, 750, 100):
    ax.plot([0, 1200], [y, y], color='#1e1e38', lw=0.5)

# Рисуем колонию клеток с градацией цветов
np.random.seed(42)
# Пушка Госпера испускает глайдеры
# Нарисуем несколько глайдеров и статичных блоков с разными возрастами
def draw_sim_cell(cx, cy, age):
    t = min(age, 30) / 30.0
    hue = (180.0 + t * 150.0) / 360.0
    s = 0.3 if age < 3 else 0.85
    import colorsys
    r, g, b = colorsys.hsv_to_rgb(hue, s, 1.0)
    rect = patches.Rectangle((cx*cell_sz, cy*cell_sz), cell_sz-1, cell_sz-1,
                             facecolor=(r, g, b), edgecolor='none')
    ax.add_patch(rect)

# Блоки (возраст 30 - рубиново-пурпурные)
for bx, by in [(20, 50), (21, 50), (20, 51), (21, 51), (90, 20), (91, 20), (90, 21), (91, 21)]:
    draw_sim_cell(bx, by, 30)

# Осцилляторы (возраст 2 - бирюзовые)
for ox, oy in [(40, 40), (41, 40), (42, 40)]:
    draw_sim_cell(ox, oy, 2)

# Глайдеры на траектории через тороид (разные возрасты от 4 до 22)
for i in range(12):
    gx = (30 + i * 7) % 120
    gy = (60 - i * 4) % 75
    draw_sim_cell(gx, gy, 4 + i)
    draw_sim_cell(gx+1, gy+1, 4 + i)
    draw_sim_cell(gx-1, gy+2, 4 + i)
    draw_sim_cell(gx, gy+2, 4 + i)
    draw_sim_cell(gx+1, gy+2, 4 + i)

# Меню подсказок в левом верхнем углу (как в main.cpp)
menu_box = patches.Rectangle((12, 430), 280, 300, facecolor='#000000', alpha=0.8, edgecolor='#ffdc5a', lw=1)
ax.add_patch(menu_box)
ax.text(24, 705, "УПРАВЛЕНИЕ", color='#ffdc5a', fontsize=10, fontweight='bold')
hints = [
    "Мышь (левая) - рисовать клетки",
    "Мышь (правая) - стирать",
    "Пробел - пауза / запуск",
    "R - случайное заполнение",
    "C - очистить поле",
    "F - вернуть фигуру на место",
    "S - сетка вкл / выкл",
    "Вверх / Вниз - скорость",
    "H - скрыть / показать меню",
    "Esc - вернуться в библиотеку"
]
for idx, h in enumerate(hints):
    ax.text(24, 675 - idx*24, h, color='#ebebf5', fontsize=8)

# Панель скорости в правом верхнем углу
spd_box = patches.Rectangle((980, 670), 200, 65, facecolor='#000000', alpha=0.8, edgecolor='#3b82f6', lw=1)
ax.add_patch(spd_box)
ax.text(995, 715, "Скорость: 6 / 10", color='#ffdc5a', fontsize=9.5, fontweight='bold')
for i in range(10):
    col = '#ffdc5a' if i <= 5 else '#475569'
    ax.add_patch(patches.Rectangle((995 + i*18, 682), 14, 12, facecolor=col, edgecolor='none'))

# Заголовок окна (HUD)
ax.text(600, 725, "Симуляция | Ружьё Госпера | Поколение: 348 | Живых клеток: 142",
        ha='center', va='center', color='#ffffff', fontsize=10, fontweight='bold')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_4_screen_sim.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4.5 Экран аналитических отчетов
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))
ax.text(20, 725, "Аналитические отчёты по библиотеке конфигураций", color='#ffdc5a', fontsize=12, fontweight='bold')

# Кнопка возврата
ax.add_patch(patches.Rectangle((1040, 710), 140, 32, facecolor='#404060', edgecolor='none'))
ax.text(1110, 726, "В библиотеку", color='#ebebf5', fontsize=8.5, ha='center', va='center')

# 4 панели отчетов
panels = [
    ("Отчёт 1: Фигуры по типам", 20, 380, 560, 310,
     ["Устойчивая: 3 шт., в среднем 5.6 клеток",
      "Осциллятор: 3 шт., в среднем 5.0 клеток",
      "Космолёт: 2 шт., в среднем 7.0 клеток",
      "Ружьё: 1 шт., в среднем 36.0 клеток",
      "",
      "Всего конфигураций в базе: 9",
      "Суммарное число активных клеток: 78"]),
    ("Отчёт 2: Самые большие фигуры (ТОП-5)", 620, 380, 560, 310,
     ["1. Ружьё Госпера - 36 клеток (автор: Госпер)",
      "2. Лёгкий космолёт - 9 клеток (автор: Конвей)",
      "3. Каравай - 7 клеток (автор: Конвей)",
      "4. Улей - 6 клеток (автор: Конвей)",
      "5. Жаба - 6 клеток (автор: Конвей)"]),
    ("Отчёт 3: Фигуры по авторам", 20, 40, 560, 310,
     ["Конвей: 8 конфигураций (88.9%)",
      "Госпер: 1 конфигурация (11.1%)",
      "",
      "Классические паттерны кембриджской группы",
      "под руководством Дж. Конвея (1970 г.)"]),
    ("Отчёт 4: Движущиеся фигуры (космолёты)", 620, 40, 560, 310,
     ["Глайдер: период 4, смещение (1, 1), скорость c/4",
      "Лёгкий космолёт: период 4, смещение (2, 0), скорость c/2",
      "",
      "Динамическая идентификация через dynamic_cast",
      "Тороидальный транзит без диссипации массы"])
]

for title, px, py, pw, ph, lines in panels:
    ax.add_patch(patches.Rectangle((px, py), pw, ph, facecolor='#1a1a32', edgecolor='#333355', lw=1))
    ax.text(px + 20, py + ph - 25, title, color='#ffdc5a', fontsize=9.5, fontweight='bold')
    for l_idx, line in enumerate(lines):
        ax.text(px + 20, py + ph - 60 - l_idx*26, line, color='#ebebf5', fontsize=8.5)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_5_screen_reports.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# 4.6 Экран управления пользователями (Users)
# -------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6.25), dpi=200)
ax.set_xlim(0, 1200)
ax.set_ylim(0, 750)
ax.axis('off')

ax.add_patch(patches.Rectangle((0, 0), 1200, 750, facecolor='#0c0c18'))
ax.text(20, 725, "Управление учётными записями пользователей (Администратор)", color='#ffdc5a', fontsize=12, fontweight='bold')

# Кнопка возврата
ax.add_patch(patches.Rectangle((1040, 710), 140, 32, facecolor='#404060', edgecolor='none'))
ax.text(1110, 726, "В библиотеку", color='#ebebf5', fontsize=8.5, ha='center', va='center')

# Список существующих пользователей
ax.add_patch(patches.Rectangle((20, 100), 600, 580, facecolor='#1a1a32', edgecolor='#333355', lw=1))
ax.text(40, 650, "Зарегистрированные пользователи в системе:", color='#ffdc5a', fontsize=10, fontweight='bold')

users_data = [
    ("admin", "Администратор", "Полный доступ (CRUD, симуляция, пользователи, отчеты)", '#059669'),
    ("student", "Пользователь", "Ограниченный доступ (просмотр библиотеки, симуляция)", '#3b82f6'),
    ("teacher", "Администратор", "Полный доступ (редактирование базы фигур)", '#059669')
]

for idx, (uname, urole, udesc, ucol) in enumerate(users_data):
    uy = 580 - idx * 75
    ax.add_patch(patches.Rectangle((40, uy), 560, 60, facecolor='#121226', edgecolor=ucol, lw=1))
    ax.text(60, uy + 38, f"Логин: {uname}", color='#ebebf5', fontsize=9.5, fontweight='bold')
    ax.text(220, uy + 38, f"Роль: {urole}", color=ucol, fontsize=9, fontweight='bold')
    ax.text(60, uy + 16, udesc, color='#8c8caa', fontsize=7.8)
    if uname != "admin":
        ax.add_patch(patches.Rectangle((500, uy + 15), 85, 30, facecolor='#dc2626', edgecolor='none'))
        ax.text(542, uy + 30, "Удалить", color='white', fontsize=7.5, ha='center', va='center')

# Форма добавления нового пользователя
ax.add_patch(patches.Rectangle((660, 200), 520, 480, facecolor='#1a1a32', edgecolor='#333355', lw=1))
ax.text(690, 650, "Добавление новой учётной записи:", color='#ffdc5a', fontsize=10, fontweight='bold')

ax.text(690, 590, "Логин:", color='#ebebf5', fontsize=9)
ax.add_patch(patches.Rectangle((690, 545), 460, 36, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(710, 563, "new_user", color='#ebebf5', fontsize=8.5, va='center')

ax.text(690, 510, "Пароль:", color='#ebebf5', fontsize=9)
ax.add_patch(patches.Rectangle((690, 465), 460, 36, facecolor='#0c0c18', edgecolor='#505078', lw=1))
ax.text(710, 483, "••••••••", color='#ebebf5', fontsize=10, va='center')

ax.text(690, 430, "Роль учётной записи:", color='#ebebf5', fontsize=9)
ax.add_patch(patches.Rectangle((690, 385), 220, 36, facecolor='#059669', edgecolor='white', lw=1))
ax.text(800, 403, "Администратор", color='white', fontsize=8.5, fontweight='bold', ha='center', va='center')
ax.add_patch(patches.Rectangle((930, 385), 220, 36, facecolor='#252545', edgecolor='#505078', lw=1))
ax.text(1040, 403, "Пользователь", color='#8c8caa', fontsize=8.5, ha='center', va='center')

ax.add_patch(patches.Rectangle((690, 300), 460, 44, facecolor='#3b82f6', edgecolor='none'))
ax.text(920, 322, "Зарегистрировать пользователя", color='white', fontsize=9.5, fontweight='bold', ha='center', va='center')

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_4_6_screen_users.png"), bbox_inches='tight')
plt.close()

print("All UI screenshots generated successfully.")
