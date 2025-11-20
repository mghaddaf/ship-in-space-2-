import pygame
WIDTH = 500
HEIGHT = 500
TITLE = "rocket!"
run = True

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("rocket :D")
rocket = pygame.image.load("rocket.png")
space = pygame.image.load("space.png")
rocketx = 300
rockety = 300
while run:
    screen.blit(space, (0, 0))
    screen.blit(rocket, (rocketx, rockety))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_DOWN:
                rockety = rockety + 10
            if event.key == pygame.K_UP:
                rockety = rockety - 10
            if event.key == pygame.K_LEFT:
                rocketx = rocketx - 10
            if event.key == pygame.K_RIGHT:
                rocketx = rocketx + 10

    Kb = pygame.key.get_pressed()
    if Kb[pygame.K_DOWN]:
        rockety = rockety + 1
    if Kb[pygame.K_UP]:
        rockety = rockety - 1
    if Kb[pygame.K_LEFT]:
        rocketx = rocketx - 1
    if Kb[pygame.K_RIGHT]:
        rocketx = rocketx + 1

    if rocketx >= 450:
        rocketx = rocketx - 10
    if rocketx <= 0:
        rocketx = rocketx + 10
    if rockety >= 375:
        rockety = rockety - 10
    if rockety <= 0:
        rockety = rockety + 10
    pygame.display.update()
