import random

import pygame

secret = random.randint(0, 100)

words = ["Mira", "word"]

guess = random.choice(words)

result = str(secret) + guess

pygame.init()

screen = pygame.display.set_mode((800, 700))

pygame.display.set_caption("HACKER123321228")

font = pygame.font.Font(None, 50) 

text_surface = font.render("твой ник  " + result, True, (255, 255, 255))

btn_font = pygame.font.Font(None, 30)

btn_text_surface = btn_font.render("ЗАБРАТЬ", True, (255, 255, 255))

ui_visible = True

running = True

while running:

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if ui_visible and button_rect.collidepoint(mouse_pos):

                ui_visible = False
                
                print("Ник сохранен:", result)

    screen.fill((20, 10, 0)) 

    if ui_visible:

        button_rect = pygame.Rect(100, 400, 200, 50)

        color = (0, 255, 0) if button_rect.collidepoint(mouse_pos) else (0, 180, 0)

        pygame.draw.rect(screen, color, button_rect, border_radius=10)

        screen.blit(text_surface, (100, 100)) 

        screen.blit(btn_text_surface, (button_rect.x + 55, button_rect.y + 15))

    pygame.display.flip()

pygame.quit()