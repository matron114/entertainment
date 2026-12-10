import pygame
import random

pygame.init()

screen_width = 1280
screen_height = 720
pixel_width = 50

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Змейка")
clock = pygame.time.Clock()

running = True

def generate_starting_position():
    x_pos = random.randrange(pixel_width, screen_width - pixel_width, pixel_width)
    y_pos = random.randrange(pixel_width, screen_height - pixel_width, pixel_width)
    return [x_pos, y_pos]

def teleport_if_out_of_bounds(snake_head):
    if snake_head.left < 0:
        snake_head.right = screen_width
    elif snake_head.right > screen_width:
        snake_head.left = 0
    if snake_head.top < 0:
        snake_head.bottom = screen_height
    elif snake_head.bottom > screen_height:
        snake_head.top = 0

def reset():
    return [pygame.Rect(generate_starting_position()[0], generate_starting_position()[1], pixel_width, pixel_width)]

def generate_target(snake):
    while True:
        target_position = generate_starting_position()
        target = pygame.Rect(target_position[0], target_position[1], pixel_width, pixel_width)
        if not any(part.colliderect(target) for part in snake):
            return target

snake = reset()
snake_direction = (0, 0)  # Направление змейки
snake_length = 1

target = generate_target(snake)

def check_collision(snake):
    for part in snake[1:]:
        if snake[0].colliderect(part):
            return True
    return False

is_dead = False

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not is_dead:  
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w] and snake_direction != (0, pixel_width):
            snake_direction = (0, -pixel_width)  # Двигаться вверх
        if keys[pygame.K_s] and snake_direction != (0, -pixel_width):
            snake_direction = (0, pixel_width)  # Двигаться вниз
        if keys[pygame.K_a] and snake_direction != (pixel_width, 0):
            snake_direction = (-pixel_width, 0)  # Двигаться влево
        if keys[pygame.K_d] and snake_direction != (-pixel_width, 0):
            snake_direction = (pixel_width, 0)  # Двигаться вправо

    new_head = snake[0].copy()
    new_head.move_ip(snake_direction)

    teleport_if_out_of_bounds(new_head)

    if check_collision(snake):
        snake = reset()
        snake_direction = (0, 0)  
        snake_length = 1
        target = generate_target(snake)  
        is_dead = True  

    if new_head.colliderect(target):
        snake_length += 1
        target = generate_target(snake)  

    snake.insert(0, new_head)
    if len(snake) > snake_length:
        snake.pop()

    screen.fill("black")

    for part in snake:
        pygame.draw.rect(screen, "green", part)

    pygame.draw.rect(screen, "red", target)

    pygame.display.flip()

    if is_dead:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN] or keys[pygame.K_SPACE]:
            snake = reset()  
            snake_direction = (pixel_width, 0)  
            snake_length = 1  
            is_dead = False  
            target = generate_target(snake)  

    clock.tick(15)  
