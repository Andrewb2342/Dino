from pygame import *
from Player_class import Player
from settings import *
from enemy_class import *

init()

window = display.set_mode(window_size)
clock = time.Clock()

background = transform.scale(image.load('assets/images/background.jpg'), window_size)
cactus_img = image.load("assets/images/cactus.png")

font.init()
game_over_font = font.SysFont("Arial", 50)

player = Player()
cacti = []
for i in range(3):
    cacti.append(spawn_cactus(cactus_img, 1200 + i * 300, 580))

running = True
game_over = False
"""GAME CYCLE"""
while running:
    for e in event.get():
        if e.type == QUIT:
            running = False

    if not game_over:
        # UPDATE CACTI
        for cactus in cacti[:]:
            cactus.x -= 6
            if cactus.x < -cactus.width:
                cacti.remove(cactus)
                cacti.append(spawn_cactus(cactus_img, window_size[0], 580))

        # COLLISION
        for cactus in cacti:
            if player.rect.colliderect(cactus):
                game_over = True
    else:
        # RESTART
        keys = key.get_pressed()
        if keys[K_r]:
            game_over = False
            cacti.clear()
            for i in range(3):
                cacti.append(spawn_cactus(cactus_img, 1200 + i * 300, 580))
            player.__init__()

    # DRAW
    window.blit(background, (0, 0))
    for cactus in cacti:
        window.blit(cactus_img, cactus)
    player.update(window)

    if game_over:
        text = game_over_font.render("GAME OVER — Press R to restart", True, (255, 255, 255))
        text_rect = text.get_rect(center=(window_size[0] // 2, window_size[1] // 2))
        window.blit(text, text_rect)

    display.update()
    clock.tick(60)
