import pygame
import random
import sys

WIDTH, HEIGHT = 480, 640
FPS = 60
PLAYER_WIDTH, PLAYER_HEIGHT = 50, 80
OBSTACLE_WIDTH, OBSTACLE_HEIGHT = 50, 80

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 30, 30)
BLUE = (30, 144, 255)
GREEN = (50, 205, 50)

class Player:
    def __init__(self):
        self.rect = pygame.Rect((WIDTH - PLAYER_WIDTH) // 2,
                                HEIGHT - PLAYER_HEIGHT - 20,
                                PLAYER_WIDTH, PLAYER_HEIGHT)
        self.speed = 6

    def move(self, dx):
        self.rect.x += dx * self.speed
        self.rect.x = max(0, min(WIDTH - self.rect.width, self.rect.x))

    def draw(self, surf):
        pygame.draw.rect(surf, BLUE, self.rect)

class Obstacle:
    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x, y, OBSTACLE_WIDTH, OBSTACLE_HEIGHT)
        self.speed = speed

    def update(self):
        self.rect.y += self.speed

    def draw(self, surf):
        pygame.draw.rect(surf, RED, self.rect)


def draw_text(surf, text, size, x, y, color=WHITE):
    font = pygame.font.SysFont(None, size)
    img = font.render(text, True, color)
    surf.blit(img, (x, y))


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Simple Car Game")
    clock = pygame.time.Clock()

    player = Player()
    obstacles = []
    spawn_event = pygame.USEREVENT + 1
    pygame.time.set_timer(spawn_event, 900)

    score = 0
    running = True
    game_over = False
    obstacle_speed = 4

    while running:
        dt = clock.tick(FPS) / 1000.0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == spawn_event and not game_over:
                x = random.randint(0, WIDTH - OBSTACLE_WIDTH)
                obstacles.append(Obstacle(x, -OBSTACLE_HEIGHT, obstacle_speed))

            if event.type == pygame.KEYDOWN and game_over:
                if event.key == pygame.K_r:
                    obstacles.clear()
                    player.rect.x = (WIDTH - PLAYER_WIDTH) // 2
                    score = 0
                    obstacle_speed = 4
                    game_over = False

        keys = pygame.key.get_pressed()
        if not game_over:
            dx = 0
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -1
            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = 1
            player.move(dx)

            for ob in list(obstacles):
                ob.update()
                if ob.rect.top > HEIGHT:
                    obstacles.remove(ob)
                    score += 1
                    if score % 5 == 0:
                        obstacle_speed += 0.5
                if ob.rect.colliderect(player.rect):
                    game_over = True

        screen.fill(BLACK)
        player.draw(screen)
        for ob in obstacles:
            ob.draw(screen)

        draw_text(screen, f"Score: {score}", 30, 10, 10)
        if game_over:
            draw_text(screen, "GAME OVER", 64, WIDTH // 2 - 150, HEIGHT // 2 - 60, color=GREEN)
            draw_text(screen, "Press R to restart", 28, WIDTH // 2 - 110, HEIGHT // 2 + 10)

        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
