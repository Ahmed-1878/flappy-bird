import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH = 400
HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (135, 206, 235)
YELLOW = (255, 255, 0)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Flappy Bird')
clock = pygame.time.Clock()

# Bird settings
bird_x = 50
bird_y = int(HEIGHT / 2)
bird_radius = 15
bird_velocity = 0
gravity = 0.5
jump_strength = -8

# Pipe settings
pipe_width = 70
pipe_gap = 150
pipe_velocity = -4
SPAWNPIPE = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWNPIPE, 1500)

font = pygame.font.Font(None, 36)

def draw_bird(x, y):
    pygame.draw.circle(screen, YELLOW, (int(x), int(y)), bird_radius)
    pygame.draw.circle(screen, BLACK, (int(x), int(y)), bird_radius, 1)

def check_collision(pipes, bird_rect):
    for p in pipes:
        if bird_rect.colliderect(p['top']) or bird_rect.colliderect(p['bottom']):
            return True
    if bird_rect.top <= -100 or bird_rect.bottom >= HEIGHT:
        return True
    return False

def main():
    global bird_y, bird_velocity
    
    score = 0
    active = True
    pipes = []
    bird_y = int(HEIGHT / 2)
    bird_velocity = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if active:
                        bird_velocity = jump_strength
                    else:
                        # Reset game
                        active = True
                        pipes = []
                        bird_y = int(HEIGHT / 2)
                        bird_velocity = 0
                        score = 0
            if event.type == SPAWNPIPE and active:
                pipe_height = random.randint(100, 400)
                top_pipe = pygame.Rect(WIDTH, 0, pipe_width, pipe_height)
                bottom_pipe = pygame.Rect(WIDTH, pipe_height + pipe_gap, pipe_width, HEIGHT - pipe_height - pipe_gap)
                pipes.append({'top': top_pipe, 'bottom': bottom_pipe, 'passed': False})

        screen.fill(BLUE)

        if active:
            # Bird movement
            bird_velocity += gravity
            bird_y += bird_velocity
            bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius * 2, bird_radius * 2)

            # Pipe movement & score
            for p in pipes:
                p['top'].centerx += pipe_velocity
                p['bottom'].centerx += pipe_velocity
                
                if not p['passed'] and p['top'].right < bird_x:
                    p['passed'] = True
                    score += 1

            # Remove off-screen pipes
            pipes = [p for p in pipes if p['top'].right > 0]

            # Collision
            if check_collision(pipes, bird_rect):
                active = False

            # Draw pipes
            for p in pipes:
                pygame.draw.rect(screen, GREEN, p['top'])
                pygame.draw.rect(screen, BLACK, p['top'], 2)
                pygame.draw.rect(screen, GREEN, p['bottom'])
                pygame.draw.rect(screen, BLACK, p['bottom'], 2)

            draw_bird(bird_x, bird_y)

            # Score display
            score_surface = font.render(f'Score: {score}', True, WHITE)
            screen.blit(score_surface, (10, 10))
        else:
            game_over_surface = font.render('Game Over! Press Space to Restart', True, WHITE)
            game_over_rect = game_over_surface.get_rect(center=(WIDTH/2, HEIGHT/2 - 20))
            screen.blit(game_over_surface, game_over_rect)
            
            score_surface = font.render(f'Final Score: {score}', True, WHITE)
            score_rect = score_surface.get_rect(center=(WIDTH/2, HEIGHT/2 + 20))
            screen.blit(score_surface, score_rect)

        pygame.display.update()
        clock.tick(60)

if __name__ == '__main__':
    main()
