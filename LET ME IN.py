import pygame
import random

# Initialize Pygame
pygame.init()

# Game Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 400, 600
GRAVITY = 0.25
FLAP_STRENGTH = -6
PIPE_SPEED = 3
PIPE_GAP = 150

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

def create_pipe():
    random_pipe_pos = random.randint(100, 400)
    top_pipe = pygame.Rect(SCREEN_WIDTH, 0, 50, random_pipe_pos - PIPE_GAP // 2)
    bottom_pipe = pygame.Rect(SCREEN_WIDTH, random_pipe_pos + PIPE_GAP // 2, 50, SCREEN_HEIGHT)
    return top_pipe, bottom_pipe

# Game Variables
bird_rect = pygame.Rect(50, SCREEN_HEIGHT // 2, 30, 30)
bird_movement = 0
pipes = []
score = 0
SPAWNPIPE = pygame.USEREVENT
pygame.time.set_timer(SPAWNPIPE, 1200)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_movement = FLAP_STRENGTH
        if event.type == SPAWNPIPE:
            pipes.extend(create_pipe())

    # Bird Mechanics
    bird_movement += GRAVITY
    bird_rect.centery += bird_movement

    # Pipe Mechanics
    for pipe in pipes:
        pipe.centerx -= PIPE_SPEED
    pipes = [pipe for pipe in pipes if pipe.right > 0] # Remove off-screen pipes

    # Collision Detection
    if bird_rect.top <= 0 or bird_rect.bottom >= SCREEN_HEIGHT:
        running = False
    for pipe in pipes:
        if bird_rect.colliderect(pipe):
            running = False

    # Drawing
    screen.fill(BLUE)
    pygame.draw.rect(screen, WHITE, bird_rect)
    for pipe in pipes:
        pygame.draw.rect(screen, GREEN, pipe)
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()
