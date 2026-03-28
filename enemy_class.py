import random
from settings import *
import pygame


def spawn_cactus(cactus_img, screen_width, ground_y = 550):
    rect = cactus_img.get_rect()

    rect.x = random.randint(screen_width + 400, screen_width + 500)
    rect.y = ground_y - rect.height

    return rect