import pygame
import serial
import random


# Arduino COM Port
arduino = serial.Serial('COM3', 9600)

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Arduino Joystick Snake Game")

# Colors
BLACK = (0,0,0)
GREEN = (0,255,0)
RED = (255,0,0)

# Snake settings
block = 20

snake = [[100,100]]
direction = "RIGHT"

food_x = random.randrange(0, WIDTH, block)
food_y = random.randrange(0, HEIGHT, block)

clock = pygame.time.Clock()

running = True

while running:

    # Read joystick data
    if arduino.in_waiting:
        data = arduino.readline().decode().strip()

        if data == "LEFT" and direction != "RIGHT":
            direction = "LEFT"

        elif data == "RIGHT" and direction != "LEFT":
            direction = "RIGHT"

        elif data == "UP" and direction != "DOWN":
            direction = "UP"

        elif data == "DOWN" and direction != "UP":
            direction = "DOWN"

    # Move snake
    head_x = snake[0][0]
    head_y = snake[0][1]

    if direction == "LEFT":
        head_x -= block

    elif direction == "RIGHT":
        head_x += block

    elif direction == "UP":
        head_y -= block

    elif direction == "DOWN":
        head_y += block

    new_head = [head_x, head_y]

    snake.insert(0, new_head)

    # Food collision
    if head_x == food_x and head_y == food_y:
        food_x = random.randrange(0, WIDTH, block)
        food_y = random.randrange(0, HEIGHT, block)

    else:
        snake.pop()

    # Wall collision
    if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT:
        running = False

    # Self collision
    if new_head in snake[1:]:
        running = False

    # Drawing
    screen.fill(BLACK)

    pygame.draw.rect(screen, RED, (food_x, food_y, block, block))

    for segment in snake:
        pygame.draw.rect(screen, GREEN,
                         (segment[0], segment[1], block, block))

    pygame.display.update()

    # Speed
    clock.tick(3)

pygame.quit()
