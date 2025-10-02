import pygame
import os
pygame.init()
clock = pygame.time.Clock()

pygame.display.set_caption("Rise Game")
screen = pygame.display.set_mode((600, 200))
# load image
icon = pygame.image.load(os.path.join("assets", "flash.png"))
bg = pygame.image.load(os.path.join("assets", "background.png"))
rise = pygame.image.load(os.path.join("assets", "rise.jpg"))
flash = pygame.image.load(os.path.join("assets", "flash.png"))
pygame.display.set_icon(icon)
pygame.display.set_caption("Rise Game")

flash = pygame.transform.scale(flash, (40, 40))
rise = pygame.transform.scale(rise, (40, 40))

bg_x = bg_y = 0
rise_x, rise_y = 600, 105
flash_x, flash_y = 0, 105

jum = False
y_default = 4
x_default = 10

score = 0

game_play = True


def check_collision():
    if flash_hcn.colliderect(rise_hcn):
        return False
    return True


def score_show():
    font = pygame.font.Font(None, 32)
    text = font.render("Score: " + str(int(score)), True, (255, 0, 255))
    screen.blit(text, (255, 30))

run = True
while run:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and game_play:
                jum = True
                score = score + 1
                if score % 5 == 0:
                    y_default += 1
                    x_default += 1
            if event.key == pygame.K_SPACE and game_play == False:
                game_play = True
            
    if game_play:
        bg_hcn = screen.blit(bg, (bg_x, bg_y))
        bg_hcn2 = screen.blit(bg, (bg_x + 600, bg_y))
        bg_x = bg_x - x_default
        if bg_x <= -600:
            bg_x = 0
        rise_hcn = screen.blit(rise, (rise_x, rise_y))
        rise_x = rise_x - x_default
        if rise_x <= -10:
            rise_x = 600

        flash_hcn = screen.blit(flash, (flash_x, flash_y))
        if jum and flash_y > 50:
            flash_y = flash_y - y_default
        else:
            jum = False
        if jum == False and flash_y < 105:
            flash_y = flash_y + y_default
        # hien thi diem
        score_show()
    else:
        bg_x = bg_y = 0
        rise_x, rise_y = 600, 105
        flash_x, flash_y = 0, 105
        score = 0
    game_play = check_collision()
    pygame.display.update()
