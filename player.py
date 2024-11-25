import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, colour, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.health = 20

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
        if self.rect.y >= 390:
            self.rect.y = 390

    def moveLeft(self, pixels):
        self.rect.x -= pixels
        if self.rect.x <= 0:
            self.rect.x = 0

    def moveRight(self, pixels):
        self.rect.x += pixels
        if self.rect.x >= 590:
            self.rect.x = 590

    def changeHealth(self,healthLost):
        self.health = self.health - healthLost
        self.rect.x = 300
        self.rect.y = 200
