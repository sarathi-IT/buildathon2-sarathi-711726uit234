import random
import sys

import pygame


WIDTH, HEIGHT = 480, 640
FPS = 60
SKY = (112, 197, 207)
GROUND = (222, 216, 149)
GREEN = (82, 180, 75)
GREEN_DARK = (55, 130, 55)
WHITE = (255, 255, 255)
YELLOW = (248, 196, 48)
ORANGE = (220, 120, 35)
BLACK = (25, 25, 25)


class Bird:
    def __init__(self):
        self.x = 120
        self.y = HEIGHT // 2
        self.radius = 18
        self.velocity = 0

    def flap(self):
        self.velocity = -8.5

    def update(self):
        self.velocity += 0.55
        self.y += self.velocity

    def rect(self):
        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2,
        )

    def draw(self, screen):
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), self.radius)
        pygame.draw.circle(screen, WHITE, (int(self.x + 7), int(self.y - 7)), 6)
        pygame.draw.circle(screen, BLACK, (int(self.x + 9), int(self.y - 7)), 2)
        pygame.draw.polygon(
            screen,
            ORANGE,
            [
                (int(self.x + 13), int(self.y)),
                (int(self.x + 28), int(self.y + 5)),
                (int(self.x + 13), int(self.y + 10)),
            ],
        )


def make_pipe_pair():
    gap = 165
    top_height = random.randint(100, HEIGHT - 220 - gap)
    return {
        "x": WIDTH,
        "top": pygame.Rect(WIDTH, 0, 72, top_height),
        "bottom": pygame.Rect(
            WIDTH,
            top_height + gap,
            72,
            HEIGHT - top_height - gap,
        ),
        "scored": False,
    }


def draw_pipe(screen, rect, is_top):
    pygame.draw.rect(screen, GREEN, rect)
    pygame.draw.rect(screen, GREEN_DARK, rect, 4)
    cap_height = 24
    if is_top:
        cap = pygame.Rect(rect.x - 5, rect.bottom - cap_height, rect.width + 10, cap_height)
    else:
        cap = pygame.Rect(rect.x - 5, rect.y, rect.width + 10, cap_height)
    pygame.draw.rect(screen, GREEN, cap)
    pygame.draw.rect(screen, GREEN_DARK, cap, 4)


def draw_ground(screen, ground_y, offset):
    pygame.draw.rect(screen, GROUND, (0, ground_y, WIDTH, HEIGHT - ground_y))
    pygame.draw.rect(screen, GREEN_DARK, (0, ground_y, WIDTH, 6))
    for x in range(-40 + offset, WIDTH + 40, 40):
        pygame.draw.line(screen, (190, 184, 125), (x, ground_y + 8), (x + 20, ground_y + 35), 3)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Flappy Bird")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 52)
    small_font = pygame.font.Font(None, 32)

    bird = Bird()
    pipes = []
    score = 0
    state = "start"
    spawn_timer = 0
    ground_offset = 0
    ground_y = HEIGHT - 80

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_SPACE, pygame.K_UP):
                    if state == "start":
                        state = "playing"
                        bird.flap()
                    elif state == "playing":
                        bird.flap()
                    else:
                        bird = Bird()
                        pipes = []
                        score = 0
                        spawn_timer = 0
                        state = "playing"
                        bird.flap()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "start":
                    state = "playing"
                    bird.flap()
                elif state == "playing":
                    bird.flap()
                else:
                    bird = Bird()
                    pipes = []
                    score = 0
                    spawn_timer = 0
                    state = "playing"
                    bird.flap()

        if state == "playing":
            bird.update()
            spawn_timer += 1
            if spawn_timer >= 95:
                pipes.append(make_pipe_pair())
                spawn_timer = 0

            ground_offset = (ground_offset - 3) % 40
            for pipe in pipes:
                pipe["x"] -= 3
                pipe["top"].x = pipe["x"]
                pipe["bottom"].x = pipe["x"]

                if not pipe["scored"] and pipe["x"] + pipe["top"].width < bird.x:
                    pipe["scored"] = True
                    score += 1

                if bird.rect().colliderect(pipe["top"]) or bird.rect().colliderect(pipe["bottom"]):
                    state = "gameover"

            pipes = [pipe for pipe in pipes if pipe["x"] + pipe["top"].width > -10]

            if bird.y - bird.radius <= 0 or bird.y + bird.radius >= ground_y:
                state = "gameover"

        screen.fill(SKY)
        pygame.draw.circle(screen, (255, 230, 150), (390, 90), 38)

        for pipe in pipes:
            draw_pipe(screen, pipe["top"], True)
            draw_pipe(screen, pipe["bottom"], False)

        draw_ground(screen, ground_y, ground_offset)
        bird.draw(screen)

        score_text = font.render(str(score), True, WHITE)
        score_shadow = font.render(str(score), True, BLACK)
        screen.blit(score_shadow, (WIDTH // 2 - score_text.get_width() // 2 + 2, 28))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 26))

        if state == "start":
            title = font.render("FLAPPY BIRD", True, WHITE)
            hint = small_font.render("Press SPACE or click", True, WHITE)
            screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 180))
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 230))
        elif state == "gameover":
            title = font.render("GAME OVER", True, WHITE)
            hint = small_font.render("Press SPACE or click to restart", True, WHITE)
            screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 220))
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 270))

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    main()