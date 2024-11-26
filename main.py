import pygame
import random
from player import Player
from enemy import Enemy
pygame.init()
pygame.font.init()
clock = pygame.time.Clock()
screen = pygame.display.set_mode((1000,600))
pygame.display.set_caption("Collision")

charlie = Player("blue",10,10,300,200)
sprite_list = pygame.sprite.Group()
sprite_list.add(charlie)
oliver = Enemy("red",20,20,400,100)
sprite_list.add(oliver)
daniel = Enemy("green",50,50,100,100)
sprite_list.add(daniel)
constantino = Enemy("yellow",25,25,random.randint(0,975),random.randint(0,575))
sprite_list.add(constantino)
start_button = pygame.Rect(250,150,400,300)

def playerMovement():
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        charlie.moveUp(5)
    if keys[pygame.K_a]:
        charlie.moveLeft(5)
    if keys[pygame.K_s]:
        charlie.moveDown(5)
    if keys[pygame.K_d]:
        charlie.moveRight(5)

def enemyMovement():
    threshold = 5
    if abs(oliver.rect.x - charlie.rect.x) > threshold: 
        if charlie.rect.x >= oliver.rect.x:
             oliver.moveRight(2.5)
        else:
            oliver.moveLeft(2.5)
    if abs(oliver.rect.y - charlie.rect.y) > threshold:
        if charlie.rect.y >= oliver.rect.y:
            oliver.moveDown(2.5)
        else:
            oliver.moveUp(2.5)

    

def collisions():
    global cd,ld,score
    if pygame.sprite.collide_rect(oliver,charlie):
        currentTime = pygame.time.get_ticks()
        if currentTime - ld > cd:
            charlie.changeHealth(10)
            ld = pygame.time.get_ticks()
    if pygame.sprite.collide_rect(charlie,daniel):
        charlie.changeHealth(-10)
    if pygame.sprite.collide_rect(constantino,charlie):
        score = score + 1
        constantino.rect.x = random.randint(0,1000)
        constantino.rect.y = random.randint(0,600)

score = 0
start_time = 0
ld = 0
cd = 2000
running = True
start = True
gameplay = False
end = False
fps = 60
deltatime = clock.tick(fps)/1000
while running:
    screen.fill("white")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button.collidepoint(event.pos):
                start = False
                gameplay = True
    if start == True:
        start_time = pygame.time.get_ticks()
    countdown = 10000 
    timer = pygame.time.get_ticks() - start_time
    gameplay_timer = countdown - timer
    if gameplay_timer <= 0:
        gameplay = False
        end = True
    if charlie.health <= 0:
        gameplay = False
        end = True
    if start == True:
        pygame.draw.rect(screen,"black",start_button)
        font = pygame.font.Font(None, 74)
        text = font.render("Start", True, 'white')
        screen.blit(text, (start_button.x + 40, start_button.y + 75))
    elif gameplay == True:
        pygame.font.init()
        font = pygame.font.Font(None, 74)
        text = font.render(f'{gameplay_timer/1000:.1f}', True, 'black')
        screen.blit(text,(400,10))
        font = pygame.font.Font(None, 74)
        health_text = f"Health: {charlie.health}"
        text = font.render((health_text), 1, 'black')
        screen.blit(text,(10,10))
        sprite_list.draw(screen)
        playerMovement()
        enemyMovement()
        collisions()
    elif end == True:
        font = pygame.font.Font(None, 74)
        text = font.render("'Press r to restart'", True, 'black')
        screen.blit(text,(75,125))
        font = pygame.font.Font(None, 74)
        text = font.render(f'Score:{score}', True, 'black')
        screen.blit(text,(75,200))
        k = pygame.key.get_pressed()
        if k[pygame.K_r]:
            charlie.health = 20
            start = True
            end = False
    pygame.display.update()
    clock.tick(fps)
    pygame.time.get_ticks()
pygame.quit()