import pygame
import sys
import random
import math
import time

pygame.init()

# =============================
# WINDOW SETUP
# =============================
WIDTH, HEIGHT = 900, 600
TILE = 30
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Minecraft Maze Escape")

clock = pygame.time.Clock()

# =============================
# COLORS
# =============================
RED = (255, 40, 40)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DIRT = (133, 96, 66)
LEAF = (74, 110, 40)
LEAF_BORDER = (54, 90, 20)
CREEPER_GREEN = (30, 150, 30)

# =============================
# FONT
# =============================
font_big = pygame.font.SysFont("minecraft", 70)
font_mid = pygame.font.SysFont("minecraft", 40)
font_small = pygame.font.SysFont("minecraft", 28)


# =============================
# DRAW TEXT WITH BORDER
# =============================
def draw_text_center(text, font, color, y):
    txt = font.render(text, True, color)
    rect = txt.get_rect(center=(WIDTH // 2, y))
    screen.blit(txt, rect)


def draw_leaf_frame():
    for x in range(0, WIDTH, 40):
        pygame.draw.rect(screen, LEAF, (x, 0, 40, 40))
        pygame.draw.rect(screen, LEAF_BORDER, (x, 0, 40, 40), 3)
        pygame.draw.rect(screen, LEAF, (x, HEIGHT - 40, 40, 40))
        pygame.draw.rect(screen, LEAF_BORDER, (x, HEIGHT - 40, 40, 40), 3)

    for y in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, LEAF, (0, y, 40, 40))
        pygame.draw.rect(screen, LEAF_BORDER, (0, y, 40, 40), 3)
        pygame.draw.rect(screen, LEAF, (WIDTH - 40, y, 40, 40))
        pygame.draw.rect(screen, LEAF_BORDER, (WIDTH - 40, y, 40, 40), 3)


# =============================
# PORTAL DIAMOND BLOCK (FINISH)
# =============================
def draw_finish_portal(surface, x, y, r=26):
    for i in range(r, 0, -2):
        cur = 150 + (r - i) * 4
        cur = max(0, min(255, cur))
        col = (
            max(0, min(255, cur)),
            max(0, min(255, cur + 40)),
            max(0, min(255, cur + 60))
        )
        pygame.draw.circle(surface, col, (x, y), i)

    pygame.draw.circle(surface, (200, 240, 255), (x, y), int(r * 0.35))


# =============================
# MAZE GENERATION
# =============================
def generate_maze(cols, rows):
    maze = [[1 for _ in range(cols)] for _ in range(rows)]

    stack = []
    cx, cy = 1, 1
    maze[cy][cx] = 0

    while True:
        neighbors = []
        if cy > 1 and maze[cy - 2][cx] == 1:
            neighbors.append((cx, cy - 2, cx, cy - 1))
        if cy < rows - 2 and maze[cy + 2][cx] == 1:
            neighbors.append((cx, cy + 2, cx, cy + 1))
        if cx > 1 and maze[cy][cx - 2] == 1:
            neighbors.append((cx - 2, cy, cx - 1, cy))
        if cx < cols - 2 and maze[cy][cx + 2] == 1:
            neighbors.append((cx + 2, cy, cx + 1, cy))

        if neighbors:
            nx, ny, wx, wy = random.choice(neighbors)
            maze[ny][nx] = 0
            maze[wy][wx] = 0
            stack.append((cx, cy))
            cx, cy = nx, ny
        elif stack:
            cx, cy = stack.pop()
        else:
            break

    return maze


# =============================
# DRAW MAZE
# =============================
def draw_maze(maze):
    for y in range(len(maze)):
        for x in range(len(maze[0])):
            if maze[y][x] == 1:
                pygame.draw.rect(screen, DIRT, (x*TILE, y*TILE, TILE, TILE))
                pygame.draw.rect(screen, LEAF_BORDER, (x*TILE, y*TILE, TILE, TILE), 2)


# =============================
# MAIN LEVEL FUNCTION
# =============================
def run_level(level, time_limit):

    cols = WIDTH // TILE
    rows = HEIGHT // TILE
    maze = generate_maze(cols, rows)

    # Player spawn
    px, py = TILE + 15, TILE + 15

    # Finish portal position
    finish_x = WIDTH - TILE*1.3
    finish_y = HEIGHT - TILE*1.3
    finish_r = 26

    start_time = time.time()

    # LEVEL ANNOUNCEMENT
    running = True
    while running:
        screen.fill(BLACK)
        draw_leaf_frame()
        draw_text_center(f"LEVEL {level}", font_big, WHITE, HEIGHT//2)
        pygame.display.update()
        pygame.time.wait(1600)
        running = False

    # LEVEL LOOP
    while True:
        dt = clock.tick(60)

        elapsed = int(time_limit - (time.time() - start_time))
        if elapsed <= 0:
            return "timeout"

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Movement
        keys = pygame.key.get_pressed()
        speed = 2

        mx, my = px, py

        if keys[pygame.K_UP]:
            my -= speed
        if keys[pygame.K_DOWN]:
            my += speed
        if keys[pygame.K_LEFT]:
            mx -= speed
        if keys[pygame.K_RIGHT]:
            mx += speed

        # Wall collision
        cx = mx // TILE
        cy = my // TILE
        if maze[cy][cx] == 1:
            return "wall"

        px, py = mx, my

        # Portal win detection (distance)
        dist = math.sqrt((px - finish_x)**2 + (py - finish_y)**2)
        if dist < finish_r:
            return "win"

        # DRAW
        screen.fill(BLACK)
        draw_maze(maze)
        draw_finish_portal(screen, int(finish_x), int(finish_y), finish_r)

        pygame.draw.circle(screen, RED, (int(px), int(py)), 10)

        timer_text = font_small.render(f"{elapsed} s", True, WHITE)
        screen.blit(timer_text, (WIDTH - 120, 20))

        pygame.display.update()


# =============================
# GAME OVER SCREEN
# =============================
def screen_game_over():
    screen.fill(BLACK)
    draw_text_center("GAME OVER", font_big, RED, HEIGHT//2 - 40)
    draw_text_center("Creeper is watching...", font_mid, CREEPER_GREEN, HEIGHT//2 + 40)
    pygame.display.update()
    pygame.time.wait(2000)


# =============================
# WINNER SCREEN
# =============================
def screen_winner():
    screen.fill(BLACK)
    draw_leaf_frame()

    draw_text_center("YOU ARE THE WINNER!", font_big, (0, 255, 255), HEIGHT//2)
    draw_text_center("Legendary Maze Master", font_mid, WHITE, HEIGHT//2 + 70)

    pygame.display.update()
    pygame.time.wait(3500)


# =============================
# MAIN GAME FLOW
# =============================
while True:

    result = run_level(1, 120)
    if result != "win":
        screen_game_over()
        continue

    result = run_level(2, 90)
    if result != "win":
        screen_game_over()
        continue

    screen_winner()