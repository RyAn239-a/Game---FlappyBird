import pygame, random, math

pygame.init()
screen = pygame.display.set_mode((600, 400))
HEIGHT = screen.get_height()
WIDTH = screen.get_width()
pygame.display.set_caption("Ball Game")
clock = pygame.time.Clock()
running = True
dt = 0
points = 0
counter_font = pygame.font.Font(None, 60)


class Ball:
    def __init__(self, x, y):
        # set ball location
        self.x = x
        self.y = y

        # default values
        self.velocity = 0
        self.gravity = 800
        self.space_strength = -400
        self.radius = 15

    def update(self):
        # apply gravity
        self.velocity += self.gravity * dt
        self.y += self.velocity * dt

        # prevent falling off screen
        if self.y  > HEIGHT - 15:
            self.y = HEIGHT - 15
            self.velocity = 0
        if self.y < 15:
            self.y = 15
            self.velocity = 0
        if self.x < 15:
            self.x = 15
        if self.x > WIDTH - 15:
            self.x = WIDTH - 15
    
    def space(self):
        self.velocity = self.space_strength
    
    def left(self):
        self.x -= 300 * dt
    
    def right(self):
        self.x += 300 * dt
    
    def draw(self, screen):
        pygame.draw.circle(screen, "#463f3a", (int(self.x), int(self.y)), self.radius)
    
class Gem:
    def __init__(self):
        self.radius = 8
        self.respawn()

    def respawn(self):
        self.x = random.randint(8, WIDTH - 8)
        self.y = random.randint(8, HEIGHT - 8)

    def draw(self, screen):
        pygame.draw.circle(screen, "#839788", (int(self.x), int(self.y)), self.radius)

    def check(self):
        distance = math.sqrt((self.x - ball.x)**2 + (self.y - ball.y)**2)
        if distance <= ball.radius + self.radius:
            self.respawn()
            global points
            points += 1

ball = Ball(WIDTH / 2 , HEIGHT / 2)
gem = Gem()

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                ball.space()

    # get user movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        ball.left()
    if keys[pygame.K_d]:
        ball.right()
    
    ball.update()

    screen.fill("#e7d8c9")
    points_counter_surface = counter_font.render(str(points), True, "#e6beae")
    screen.blit(points_counter_surface, (10, 10))
    ball.draw(screen) 
    gem.draw(screen)
    gem.check()

    pygame.display.flip()

    dt = clock.tick(120) / 1000

pygame.quit()
