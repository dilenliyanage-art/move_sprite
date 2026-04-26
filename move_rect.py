import pygame
pygame.init()
width, height = 640, 480
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Sprite Movement")
bg_color = (30, 30, 30)
player_color = (1, 2, 3)
enemy_color = (3, 2, 1)
player = pygame.Rect(100, 200, 50, 50)
enemy = pygame.Rect(400, 200, 50, 50)
speed = 5
running = True
while running:
    pygame.time.delay(20)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= speed
    if keys[pygame.K_RIGHT]:
        player.x += speed
    if keys[pygame.K_UP]:
        player.y -= speed
    if keys[pygame.K_DOWN]:
        player.y += speed
    screen.fill(bg_color)
    pygame.draw.rect(screen, player_color, player)
    pygame.draw.rect(screen, enemy_color, enemy)
    pygame.display.update()
pygame.quit()
