import random
import pygame

# Initialize Pygame
pygame.init()

# Window settings
WIDTH, HEIGHT = 800, 600
WINDOW = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Multi Snake")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)

# Snake settings
SNAKE_SIZE = 20
FOOD_RADIUS = 10
SNAKE_SPEED = 20  # consistent with grid

# Fonts
FONT = pygame.font.SysFont(None, 30)

# Game variables
score = 0
clock = pygame.time.Clock()

# --- Snake 1 ---
snake1_pos = [WIDTH // 2, HEIGHT // 2]
snake1_body = [tuple(snake1_pos)]
direction1 = "RIGHT"

# --- Snake 2 ---
snake2_pos = [random.randrange(0, WIDTH - SNAKE_SIZE, SNAKE_SIZE),
              random.randrange(0, HEIGHT - SNAKE_SIZE, SNAKE_SIZE)]
snake2_body = [tuple(snake2_pos)]
direction2 = "LEFT"

# Food
food_pos = [random.randrange(0, WIDTH - SNAKE_SIZE, SNAKE_SIZE),
            random.randrange(0, HEIGHT - SNAKE_SIZE, SNAKE_SIZE)]

# Game over flag
game_over = False

# --- Functions ---
def draw_snake(snake_body, color):
    for i, (x, y) in enumerate(snake_body):
        pygame.draw.rect(WINDOW, color, [x, y, SNAKE_SIZE, SNAKE_SIZE])
        if i == len(snake_body) - 1:  # Draw eyes for head
            eye_x = x + SNAKE_SIZE // 2
            eye_y = y + SNAKE_SIZE // 2
            pygame.draw.circle(WINDOW, GREEN, (eye_x - 5, eye_y - 5), 3)
            pygame.draw.circle(WINDOW, GREEN, (eye_x + 5, eye_y - 5), 3)

def move_snake(snake_pos, direction, snake_body):
    if direction == "RIGHT":
        snake_pos[0] += SNAKE_SPEED
    elif direction == "LEFT":
        snake_pos[0] -= SNAKE_SPEED
    elif direction == "UP":
        snake_pos[1] -= SNAKE_SPEED
    elif direction == "DOWN":
        snake_pos[1] += SNAKE_SPEED
    snake_body.append(tuple(snake_pos))
    return snake_pos, snake_body

def spawn_food():
    return [random.randrange(0, WIDTH - SNAKE_SIZE, SNAKE_SIZE),
            random.randrange(0, HEIGHT - SNAKE_SIZE, SNAKE_SIZE)]

# --- Game Loop ---
while not game_over:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over = True
        elif event.type == pygame.KEYDOWN:
            # Controls for Snake 1
            if event.key == pygame.K_RIGHT and direction1 != "LEFT":
                direction1 = "RIGHT"
            elif event.key == pygame.K_LEFT and direction1 != "RIGHT":
                direction1 = "LEFT"
            elif event.key == pygame.K_UP and direction1 != "DOWN":
                direction1 = "UP"
            elif event.key == pygame.K_DOWN and direction1 != "UP":
                direction1 = "DOWN"
            # Controls for Snake 2
            elif event.key == pygame.K_d and direction2 != "LEFT":
                direction2 = "RIGHT"
            elif event.key == pygame.K_a and direction2 != "RIGHT":
                direction2 = "LEFT"
            elif event.key == pygame.K_w and direction2 != "DOWN":
                direction2 = "UP"
            elif event.key == pygame.K_s and direction2 != "UP":
                direction2 = "DOWN"

    # Move snakes
    snake1_pos, snake1_body = move_snake(snake1_pos, direction1, snake1_body)
    snake2_pos, snake2_body = move_snake(snake2_pos, direction2, snake2_body)

    # Collision detection: boundaries
    for snake_pos in [snake1_pos, snake2_pos]:
        if snake_pos[0] < 0 or snake_pos[0] >= WIDTH or snake_pos[1] < 0 or snake_pos[1] >= HEIGHT:
            game_over = True

    # Collision detection: self & other snake
    if tuple(snake1_pos) in snake1_body[:-1] or tuple(snake1_pos) in snake2_body:
        game_over = True
    if tuple(snake2_pos) in snake2_body[:-1] or tuple(snake2_pos) in snake1_body:
        game_over = True

    # Check food collection
    for snake_pos in [(snake1_pos, snake1_body), (snake2_pos, snake2_body)]:
        pos, body = snake_pos
        if abs(pos[0] - food_pos[0]) < SNAKE_SIZE and abs(pos[1] - food_pos[1]) < SNAKE_SIZE:
            score += 1
            food_pos = spawn_food()
        else:
            if len(body) > score + 1:
                del body[0]

    # Draw everything
    WINDOW.fill(BLACK)
    draw_snake(snake1_body, WHITE)
    draw_snake(snake2_body, (0, 150, 255))  # Different color for second snake
    pygame.draw.circle(WINDOW, RED, (food_pos[0] + SNAKE_SIZE // 2, food_pos[1] + SNAKE_SIZE // 2), FOOD_RADIUS)
    score_text = FONT.render(f"Score: {score}", True, RED)
    WINDOW.blit(score_text, [10, 10])

    pygame.display.update()
    clock.tick(10)  # Game speed

pygame.quit()
