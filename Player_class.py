from pygame import *
from settings import *

#клас гравця
class Player:
    # конструктор класу
    def __init__(self):
        # створення прямокутника (хітбокса)
        self.rect = Rect(250, window_size[1] * 0.65, 100, 130)
        # завантаження картинки гравця
        self.image = transform.scale(image.load('assets/images/dino.png'), (130, 130))
        # швидкість гравця
        self.speed = 5
        self.velocity_y = 0
        self.gravity = 1
        self.jump_power = -20
        self.on_ground = True
        self.ground_y = window_size[1] * 0.65

    # метод малювання персонажа\хіт-бокса
    def draw(self, screen):
        # малювання прямокутника(хіт-бокса)
        #draw.rect(screen, (255,0,0), self.rect)
        # відображення картинки
        screen.blit(self.image, self.rect)

    # метод руху
    def move(self):
        keys = key.get_pressed()

        # jump
        if keys[K_SPACE] and self.on_ground:
            self.velocity_y = self.jump_power
            self.on_ground = False

        # apply gravity
        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        # ground collision
        if self.rect.y >= self.ground_y:
            self.rect.y = self.ground_y
            self.velocity_y = 0
            self.on_ground = True

    #метод оновлення персонажа
    def update(self,screen):
        # виклики його методів руху та малювання
        self.draw(screen)
        self.move()