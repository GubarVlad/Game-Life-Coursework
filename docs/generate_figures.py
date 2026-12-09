import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10
out_dir = "/Users/vladgubar/Documents/01 Projects/GameOfLife/Game Life/docs/figures"
os.makedirs(out_dir, exist_ok=True)

# -------------------------------------------------------------
# Рис 1.1: Окрестность Мура и геометрия тора
# -------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5), dpi=200)

# 1. Окрестность Мура
ax1.set_xlim(-0.5, 3.5)
ax1.set_ylim(-0.5, 3.5)
ax1.set_aspect('equal')
ax1.axis('off')
ax1.set_title("а) Окрестность Мура (8 соседей клетки)", fontsize=11, pad=12)

for y in range(3):
    for x in range(3):
        if x == 1 and y == 1:
            rect = patches.Rectangle((x, y), 1, 1, facecolor='#ff7043', edgecolor='black', lw=1.5)
            ax1.add_patch(rect)
            ax1.text(x+0.5, y+0.5, "Клетка\n(x, y)", ha='center', va='center', color='white', fontweight='bold', fontsize=9)
        else:
            rect = patches.Rectangle((x, y), 1, 1, facecolor='#e0f2fe', edgecolor='black', lw=1)
            ax1.add_patch(rect)
            dx = x - 1
            dy = y - 1
            ax1.text(x+0.5, y+0.5, f"({dx:+d},{dy:+d})", ha='center', va='center', color='#0369a1', fontsize=9)

# 2. Тор: склеивание краев
ax2.set_xlim(-0.2, 4.2)
ax2.set_ylim(-0.2, 4.2)
ax2.set_aspect('equal')
ax2.axis('off')
ax2.set_title("б) Склеивание противоположных границ поля в тор", fontsize=11, pad=12)

field = patches.Rectangle((0.5, 0.5), 3, 3, facecolor='#f8fafc', edgecolor='#1e293b', lw=2)
ax2.add_patch(field)
ax2.text(2.0, 2.0, "Игровое поле\n(W × H клеток)\n\nx_тор = (x mod W + W) mod W\ny_тор = (y mod H + H) mod H",
         ha='center', va='center', fontsize=9, color='#334155')

# Стрелки склейки по горизонтали
ax2.annotate("", xy=(3.6, 2.0), xytext=(0.4, 2.0),
             arrowprops=dict(arrowstyle="<->", color="#dc2626", lw=2, shrinkA=0, shrinkB=0))
ax2.text(2.0, 3.65, "Склеивание левой и правой границы (цилиндр)", ha='center', va='bottom', color='#dc2626', fontsize=8)

# Стрелки склейки по вертикали
ax2.annotate("", xy=(2.0, 3.6), xytext=(2.0, 0.4),
             arrowprops=dict(arrowstyle="<->", color="#2563eb", lw=2, shrinkA=0, shrinkB=0))
ax2.text(2.0, 0.25, "Склеивание верхней и нижней границы (бублик / тор)", ha='center', va='top', color='#2563eb', fontsize=8)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_1_1_moore_torus.png"), bbox_inches='tight')
plt.close()

# -------------------------------------------------------------
# Рис 1.2: Основные типы фигур в клеточном автомате
# -------------------------------------------------------------
fig, axes = plt.subplots(1, 4, figsize=(11, 3.2), dpi=200)

patterns = [
    ("Устойчивая (StillLife)\n«Блок» (2×2)", [[1, 1], [1, 1]], '#3b82f6'),
    ("Осциллятор (Oscillator)\n«Мигалка» (период 2)", [[1, 1, 1]], '#10b981'),
    ("Космолёт (Spaceship)\n«Глайдер» (v=c/4)", [[0, 1, 0], [0, 0, 1], [1, 1, 1]], '#8b5cf6'),
    ("Ружьё (Gun)\n«Пушка Госпера» (P=30)", [[1,1,0,0],[1,1,0,0],[0,0,1,1],[0,0,1,1]], '#f59e0b')
]

for ax, (title, grid, col) in zip(axes, patterns):
    h = len(grid)
    w = len(grid[0])
    ax.set_xlim(-0.5, max(w, 4) - 0.5)
    ax.set_ylim(-0.5, max(h, 4) - 0.5)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(title, fontsize=8.5, pad=8)
    
    # Сетка
    for x in range(max(w, 4)):
        for y in range(max(h, 4)):
            rect = patches.Rectangle((x, max(h,4)-1-y), 1, 1, facecolor='#f1f5f9', edgecolor='#cbd5e1', lw=0.5)
            ax.add_patch(rect)
    
    for r in range(h):
        for c in range(w):
            if grid[r][c]:
                rect = patches.Rectangle((c, max(h,4)-1-r), 1, 1, facecolor=col, edgecolor='black', lw=1)
                ax.add_patch(rect)

plt.tight_layout()
plt.savefig(os.path.join(out_dir, "fig_1_2_patterns.png"), bbox_inches='tight')
plt.close()

print("Figure 1.1 and 1.2 created.")
