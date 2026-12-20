import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Coin Collector")

player = pygame.Rect(50, 50, 40, 40)
coin = pygame.Rect(300, 200, 20, 20)

speed = 5
score = 0
font = pygame.font.SysFont(None, 30)

running = True
while running:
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
    if player.colliderect(coin):
        score += 1
        coin.x = random.randint(0, 580)
        coin.y = random.randint(0, 380)
    screen.fill((30, 30, 30))
    pygame.draw.rect(screen, (50, 150, 255), player)
    pygame.draw.ellipse(screen, (255, 220, 0), coin)
    text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(text, (10, 10))
    pygame.display.update()
pygame.quit()