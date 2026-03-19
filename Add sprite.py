import pygame
import random

# Initialize Pygame
pygame.init()

# Define basic colors using pygame.Color
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Sprite class representing the rectangle object
class RectangleSprite(pygame.sprite.Sprite):
    # Constructor method
    def __init__(self, color, width, height, x, y, controllable=False):
        # Call to parent class (sprite) constructor
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.controllable = controllable
        self.speed = 5
        if not self.controllable:
            # Set initial velocity with random direction
            self.velocity = [random.choice([-3, 3]), random.choice([-3, 3])]

    # Method to update the sprite's position
    def update(self, keys=None):
        if self.controllable and keys:
            if keys[pygame.K_LEFT]:
                self.rect.x -= self.speed
            if keys[pygame.K_RIGHT]:
                self.rect.x += self.speed
            if keys[pygame.K_UP]:
                self.rect.y -= self.speed
            if keys[pygame.K_DOWN]:
                self.rect.y += self.speed
        elif not self.controllable:
            # Move the sprite by its velocity
            self.rect.x += self.velocity[0]
            self.rect.y += self.velocity[1]
            # Bounce off the edges
            if self.rect.left <= 0 or self.rect.right >= 800:
                self.velocity[0] = -self.velocity[0]
            if self.rect.top <= 0 or self.rect.bottom >= 600:
                self.velocity[1] = -self.velocity[1]
        # Keep sprite within screen bounds
        self.rect.x = max(0, min(self.rect.x, 800 - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, 600 - self.rect.height))

# Create a group to hold the sprites
all_sprites = pygame.sprite.Group()
player = RectangleSprite(RED, 100, 60, 100, 100, controllable=True)
other = RectangleSprite(BLUE, 100, 60, 400, 300)
all_sprites.add(player)
all_sprites.add(other)

# Create the game window
screen = pygame.display.set_mode((800, 600))
# Set the window title
pygame.display.set_caption('Rectangle Sprite Game')

# Game loop control flag
exit_game = False
# Create a clock object to control frame rate
clock = pygame.time.Clock()

# Main game loop
while not exit_game:
    # Event handling loop
    for event in pygame.event.get():
        # If the window's close button is clicked, exit the game
        if event.type == pygame.QUIT:
            exit_game = True

    keys = pygame.key.get_pressed()
    for sprite in all_sprites:
        if hasattr(sprite, 'controllable') and sprite.controllable:
            sprite.update(keys)
        else:
            sprite.update()
    # Fill the screen with the background color
    screen.fill(WHITE)
    # Draw all sprites to the screen
    all_sprites.draw(screen)
    # Refresh the display
    pygame.display.flip()
    # Limit the frame rate to 60 fps
    clock.tick(60)

# Uninitialize all pygame modules and close the window
pygame.quit()
