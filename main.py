import pygame
import sys
import math
import os

pygame.init()

WIDTH, HEIGHT = 600, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("One Stroke Game")

CLOCK = pygame.time.Clock()

# pastel colors
BG = (245, 240, 255)
POINT_COLOR = (180, 190, 255)
POINT_TOUCHED = (255, 170, 210)
LINE_COLOR = (170, 200, 255)
USED_LINE = (255, 130, 180)
TEXT_COLOR = (60, 50, 100)
WHITE = (255, 255, 255)

def get_font(size):
    jp_paths = [
        "C:/Windows/Fonts/meiryo.ttc",
        "C:/Windows/Fonts/msgothic.ttc",
    ]
    for path in jp_paths:
        if os.path.exists(path):
            return pygame.font.Font(path, size)
    return pygame.font.SysFont(None, size)

FONT = get_font(22)

# grid points
grid_rows = 3
grid_cols = 3
margin = 120
space = (WIDTH - margin * 2) // (grid_cols - 1)

points = []
for r in range(grid_rows):
    for c in range(grid_cols):
        x = margin + c * space
        y = margin + r * space
        points.append((x, y))
# indices:
# 0 1 2
# 3 4 5
# 6 7 8

# solvable pattern
edges = [
    (0, 1), (1, 2),
    (0, 3), (1, 4), (2, 5),
    (3, 4), (4, 5),
    (3, 6), (4, 7), (5, 8),
    (6, 7), (7, 8),
    (1, 3), (5, 7),
    (0, 4), (4, 8)
]

used_edges = set()
touched_points = set()
dragging = False
current_pos = None
last_point = None
clear_flag = False

def draw_text(text, x, y):
    img = FONT.render(text, True, TEXT_COLOR)
    SCREEN.blit(img, (x, y))

def point_at_pos(pos):
    mx, my = pos
    for idx, (x, y) in enumerate(points):
        if math.dist((mx, my), (x, y)) < 18:
            return idx
    return None

def all_edges_used():
    return len(used_edges) == len(edges)

def reset_stage():
    global used_edges, touched_points, dragging, current_pos, last_point, clear_flag
    used_edges.clear()
    touched_points.clear()
    dragging = False
    current_pos = None
    last_point = None
    clear_flag = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if clear_flag:
                    reset_stage()
                dragging = True
                current_pos = event.pos
                p = point_at_pos(event.pos)
                if p is not None:
                    last_point = p
                    touched_points.add(p)

        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                dragging = False
                current_pos = None
                last_point = None

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_stage()

    if dragging:
        current_pos = pygame.mouse.get_pos()
        p = point_at_pos(current_pos)
        if p is not None and last_point is not None and p != last_point:
            a, b = min(last_point, p), max(last_point, p)
            if (a, b) in edges and (a, b) not in used_edges:
                used_edges.add((a, b))
                touched_points.add(p)
                last_point = p

    if all_edges_used():
        clear_flag = True

    SCREEN.fill(BG)

    for a, b in edges:
        x1, y1 = points[a]
        x2, y2 = points[b]
        pygame.draw.line(SCREEN, LINE_COLOR, (x1, y1), (x2, y2), 5)

    for a, b in used_edges:
        x1, y1 = points[a]
        x2, y2 = points[b]
        pygame.draw.line(SCREEN, USED_LINE, (x1, y1), (x2, y2), 7)

    if dragging and last_point is not None and current_pos is not None:
        x1, y1 = points[last_point]
        pygame.draw.line(SCREEN, (255, 190, 220), (x1, y1), current_pos, 4)

    for idx, (x, y) in enumerate(points):
        if idx in touched_points:
            pygame.draw.circle(SCREEN, POINT_TOUCHED, (x, y), 14)
        else:
            pygame.draw.circle(SCREEN, POINT_COLOR, (x, y), 14)
        pygame.draw.circle(SCREEN, WHITE, (x, y), 6)

    if clear_flag:
        draw_text("CLEAR! Left click or R to retry.", 90, 30)
    else:
        draw_text("Drag to connect all lines in one stroke.", 80, 30)
        draw_text("Press R to reset.", 80, 55)

    pygame.display.flip()
    CLOCK.tick(60)
