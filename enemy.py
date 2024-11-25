import pygame

class Enemy(pygame.sprite.Sprite):
    def __init__(self, colour, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])

        pygame.draw.rect(self.image, colour, [0,0,width,height])
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def moveUp(self, pixels):
        self.rect.y -= pixels
        if self.rect.y <= 0:
            self.rect.y = 0

    def moveDown(self, pixels):
        self.rect.y += pixels
        if self.rect.y >= 400:
            self.rect.y = 400

    def moveLeft(self, pixels):
        self.rect.x -= pixels
        if self.rect.x <= 0:
            self.rect.x = 0

    def moveRight(self, pixels):
        self.rect.x += pixels
        if self.rect.x >= 600:
            self.rect.x = 600