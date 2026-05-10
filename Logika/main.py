import pygame
import random

pygame.init()

WIDTH = 1000
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mars Puzzle")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (200, 50, 50)
GREEN = (0, 255, 0)
BLUE = (50, 100, 255)
GRAY = (120, 120, 120)
YELLOW = (255, 255, 0)
ORANGE = (255, 120, 0)
PURPLE = (180, 0, 255)

font = pygame.font.SysFont("arial", 30)
small_font = pygame.font.SysFont("arial", 20)


class Player:
    def __init__(self):
        self.x = 100
        self.y = 300
        self.width = 40
        self.height = 60
        self.speed = 5

    def move(self, keys):

        if keys[pygame.K_a]:
            self.x -= self.speed

        if keys[pygame.K_d]:
            self.x += self.speed

        if keys[pygame.K_w]:
            self.y -= self.speed

        if keys[pygame.K_s]:
            self.y += self.speed

        if self.x < 0:
            self.x = 0

        if self.x > WIDTH - self.width:
            self.x = WIDTH - self.width

        if self.y < 0:
            self.y = 0

        if self.y > HEIGHT - self.height:
            self.y = HEIGHT - self.height

    def draw(self):

        pygame.draw.rect(
            screen,
            BLUE,
            (self.x, self.y, self.width, self.height)
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (self.x + 20, self.y - 10),
            15
        )

        pygame.draw.rect(
            screen,
            GRAY,
            (self.x + 35, self.y + 20, 20, 6)
        )


class Bullet:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.speed = 12
        self.radius = 5

    def update(self):
        self.x += self.speed

    def draw(self):

        pygame.draw.circle(
            screen,
            YELLOW,
            (self.x, self.y),
            self.radius
        )


class Alien:
    def __init__(self):

        self.x = random.randint(700, 950)
        self.y = random.randint(50, 500)

        self.width = 50
        self.height = 50

        self.health = 2
        self.speed = 2

    def move(self, player):

        if self.x > player.x:
            self.x -= self.speed

        if self.x < player.x:
            self.x += self.speed

        if self.y > player.y:
            self.y -= self.speed

        if self.y < player.y:
            self.y += self.speed

    def draw(self):

        pygame.draw.rect(
            screen,
            GREEN,
            (self.x, self.y, self.width, self.height)
        )

        pygame.draw.circle(screen, BLACK, (self.x + 15, self.y + 15), 5)
        pygame.draw.circle(screen, BLACK, (self.x + 35, self.y + 15), 5)


class PuzzlePiece:
    def __init__(self, x, y):

        self.x = x
        self.y = y
        self.size = 25

    def draw(self):

        pygame.draw.rect(
            screen,
            PURPLE,
            (self.x, self.y, self.size, self.size)
        )


player = Player()

bullets = []
aliens = []
puzzle_pieces = []

game_state = "menu"

puzzle_count = 0

ammo = 20
magazines = 2

start_time = pygame.time.get_ticks()

spawn_timer = 0

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "game":

                if event.key == pygame.K_e:

                    if ammo > 0:

                        bullets.append(
                            Bullet(player.x + 50, player.y + 25)
                        )

                        ammo -= 1

                if event.key == pygame.K_r:

                    if magazines > 0 and ammo < 20:

                        ammo = 20
                        magazines -= 1

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_x, mouse_y = pygame.mouse.get_pos()

            if game_state == "menu":

                if 400 < mouse_x < 600 and 250 < mouse_y < 330:

                    game_state = "game"

                    start_time = pygame.time.get_ticks()

    if game_state == "menu":

        screen.fill((10, 10, 30))

        for i in range(120):

            pygame.draw.circle(
                screen,
                WHITE,
                (random.randint(0, WIDTH),
                 random.randint(0, HEIGHT)),
                1
            )

        pygame.draw.circle(screen, ORANGE, (500, 180), 90)

        title = font.render("MARS PUZZLE", True, WHITE)
        screen.blit(title, (380, 80))

        pygame.draw.circle(screen, RED, (500, 290), 70)

        play_text = font.render("PLAY", True, WHITE)
        screen.blit(play_text, (450, 275))

    if game_state == "game":

        screen.fill((90, 40, 25))

        pygame.draw.rect(
            screen,
            (130, 60, 30),
            (0, 500, WIDTH, 100)
        )

        keys = pygame.key.get_pressed()

        player.move(keys)
        player.draw()

        current_time = pygame.time.get_ticks()

        if current_time - start_time > 5000:

            spawn_timer += 1

            if spawn_timer >= 60:

                aliens.append(Alien())
                spawn_timer = 0

        for bullet in bullets:

            bullet.update()
            bullet.draw()

            if bullet.x > WIDTH:

                try:
                    bullets.remove(bullet)
                except:
                    pass

        for alien in aliens:

            alien.move(player)
            alien.draw()

            if abs(alien.x - player.x) < 40 and abs(alien.y - player.y) < 40:
                running = False

            for bullet in bullets:

                if alien.x < bullet.x < alien.x + alien.width:
                    if alien.y < bullet.y < alien.y + alien.height:

                        alien.health -= 1

                        try:
                            bullets.remove(bullet)
                        except:
                            pass

                        if alien.health <= 0:

                            chance = random.randint(1, 100)

                            if chance <= 55:

                                puzzle_pieces.append(
                                    PuzzlePiece(alien.x, alien.y)
                                )

                            try:
                                aliens.remove(alien)
                            except:
                                pass

        for piece in puzzle_pieces:

            piece.draw()

            if player.x < piece.x < player.x + player.width:
                if player.y < piece.y < player.y + player.height:

                    puzzle_count += 1

                    try:
                        puzzle_pieces.remove(piece)
                    except:
                        pass

        ammo_text = small_font.render(
            "Ammo: " + str(ammo),
            True,
            WHITE
        )
        screen.blit(ammo_text, (20, 20))

        mag_text = small_font.render(
            "Magazines: " + str(magazines),
            True,
            WHITE
        )

        screen.blit(mag_text, (20, 50))

        puzzle_text = small_font.render(
            "Puzzle: " + str(puzzle_count) + "/10",
            True,
            WHITE
        )

        screen.blit(puzzle_text, (20, 80))

        if puzzle_count >= 10:

            game_state = "win"

    if game_state == "win":

        screen.fill(BLACK)

        text = font.render(
            "BASE LOGIKA FOUND",
            True,
            GREEN
        )

        screen.blit(text, (320, 150))

        pygame.draw.rect(
            screen,
            GRAY,
            (300, 250, 400, 200)
        )

        pygame.draw.line(
            screen,
            RED,
            (350, 300),
            (500, 380),
            5
        )

        pygame.draw.circle(
            screen,
            RED,
            (500, 380),
            15
        )

        base = font.render(
            "LOGIKA",
            True,
            WHITE
        )

        screen.blit(base, (450, 470))

    pygame.display.update()

pygame.quit()