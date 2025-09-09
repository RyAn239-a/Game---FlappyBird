import pygame, random, math

pygame.init()
screen = pygame.display.set_mode((600, 400))
HEIGHT = screen.get_height()
WIDTH = screen.get_width()
pygame.display.set_caption("Flappy")
clock = pygame.time.Clock()
running = True
dt = 0

bird_default = pygame.image.load("assets/bird_regular.png").convert_alpha()
platform = pygame.image.load("assets/platform.png").convert_alpha()


class Bird:
    def __init__(self, x, y):
        self.image = bird_default
        self.width, self.height = self.image.get_size()
        self.image = pygame.transform.scale(self.image, (self.width * 3, self.height * 3))
        self.width, self.height = self.image.get_size()
        self.rect = self.image.get_rect(midbottom = (x, y))

        self.x, self.y = x, y
        self.velocity = 0
        self.gravity = 800
        self.space_strength = -400

        self.on_platform = False
    def draw(self):
        screen.blit(self.image, self.rect)
    def update(self, platform):
        # apply gravity
        self.velocity += self.gravity * dt
        self.y += self.velocity * dt

        # prevent falling off screen
        if self.y  > HEIGHT - 2:
            self.y = HEIGHT - 2
            self.velocity = 0
        if self.y < 25:
            self.y = 25
            self.velocity = 0
        if self.x < 15:
            self.x = 15
        if self.x > WIDTH - 15:
            self.x = WIDTH - 15
        
        if self.rect.colliderect(platform.rect):
            if self.rect.bottom >= platform.rect.top and self.velocity > 0:
                self.y= platform.rect.top
                self.velocity = 0
            elif self.rect.top <= platform.rect.bottom + 25 and self.velocity < 0: 
                self.y = platform.rect.top + 40
                self.velocity = 0

        # update x and y coordinates
        self.rect.midbottom = (self.x, self.y)
    
    def space(self):
        self.velocity = self.space_strength
    
    def left(self):
        self.x -= 300 * dt
    
    def right(self):
        self.x += 300 * dt

class Platform:
    def __init__(self, x, y):
        self.image = platform
        self.width, self.height = self.image.get_size()
        self.image = pygame.transform.scale(self.image, (self.width * 2, self.height * 2))
        self.width, self.height = self.image.get_size()
        self.rect = self.image.get_rect(midtop = (x, y))
    def draw(self):
        screen.blit(self.image, self.rect)

platform = Platform(WIDTH / 10, HEIGHT / 2) 
bird = Bird(WIDTH / 10, HEIGHT / 2)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird.space()
    
    # get user movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        bird.left()
    if keys[pygame.K_d]:
        bird.right()

    bird.update(platform)
    
    screen.fill("#DAF1FF")
    platform.draw()
    bird.draw()

    # TODO make terraria like platform pixelart. start the bird on the flatform. make pillars pixel art add it in like flappy bird

    pygame.display.flip()

    dt = clock.tick(120) / 1000

pygame.quit()