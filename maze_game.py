import pygame
import sys
import random
import time

pygame.init()

WIDTH, HEIGHT = 600, 600
CELL_SIZE = 30

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maze Game - Advanced")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (255, 0, 0)
PURPLE = (128, 0, 128)

font = pygame.font.Font(None, 36)

maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,1,0,0,0,0,1],
    [1,0,1,0,1,0,1,1,0,1,0,1,1,0,1],
    [1,0,1,0,0,0,0,1,0,0,0,0,1,0,1],
    [1,0,1,1,1,1,0,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,1,0,0,0,0,1,0,0,0,1],
    [1,1,1,1,0,1,1,1,1,0,1,1,1,0,1],
    [1,0,0,1,0,0,0,0,1,0,0,0,1,0,1],
    [1,0,1,1,1,1,1,0,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,1,0,0,0,1,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

player_x, player_y = 1, 1
player_color = RED

move_count = 0
start_time = time.time()
game_over = False   # ✅ important

def random_goal():
    empty = []
    for y in range(len(maze)):
        for x in range(len(maze[0])):
            if maze[y][x] == 0:
                empty.append((x, y))
    return random.choice(empty)

goal_pos = random_goal()

def reset_game():
    global player_x, player_y, player_color, goal_pos, move_count, start_time, game_over
    player_x, player_y = 1, 1
    player_color = RED
    goal_pos = random_goal()
    move_count = 0
    start_time = time.time()
    game_over = False

clock = pygame.time.Clock()

def draw():
    screen.fill(WHITE)

    for row in range(len(maze)):
        for col in range(len(maze[row])):
            if maze[row][col] == 1:
                pygame.draw.rect(screen, BLACK,
                                 (col*CELL_SIZE, row*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Goal
    gx, gy = goal_pos
    pygame.draw.rect(screen, GREEN,
                     (gx*CELL_SIZE, gy*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # Player
    pygame.draw.rect(screen, player_color,
                     (player_x*CELL_SIZE, player_y*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    # ✅ Timer stop logic
    if game_over:
        elapsed_time = final_time
    else:
        elapsed_time = int(time.time() - start_time)

    moves_text = font.render("Moves: " + str(move_count), True, BLACK)
    time_text = font.render("Time: " + str(elapsed_time) + "s", True, BLACK)

    screen.blit(moves_text, (10, 10))
    screen.blit(time_text, (10, 40))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            new_x, new_y = player_x, player_y

            if event.key == pygame.K_UP:
                new_y -= 1
            if event.key == pygame.K_DOWN:
                new_y += 1
            if event.key == pygame.K_LEFT:
                new_x -= 1
            if event.key == pygame.K_RIGHT:
                new_x += 1

            if event.key == pygame.K_r:
                reset_game()

            # ✅ Movement + move count fix
            if 0 <= new_y < len(maze) and 0 <= new_x < len(maze[0]):
                if maze[new_y][new_x] != 1:
                    player_x, player_y = new_x, new_y
                    if not game_over:
                        move_count += 1

            # ✅ Goal reached fix
            if (player_x, player_y) == goal_pos and not game_over:
                player_color = PURPLE
                game_over = True
                final_time = int(time.time() - start_time)
                print(f"🎉 Completed in {move_count} moves and {final_time} seconds! Press R")

    draw()
    pygame.display.update()
    clock.tick(10)