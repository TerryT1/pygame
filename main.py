import pygame

pygame.init()
width = 1080
height = 540

screen = pygame.display.set_mode((width, height))
bg_img = pygame.image.load('bg.png')
bg = pygame.transform.scale(bg_img, (width, height))


i = 0

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    screen.fill((0, 0, 0))
    screen.blit(bg, (i, 0))
    screen.blit(bg, (width + i, 0))
    if i < -width:
        screen.blit(bg, (width - i, 0))
        i = 0
    i -= .2
    pygame.display.update()