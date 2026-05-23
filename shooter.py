from pygame import *
from random import randint

win_width = 700
win_height = 500

display.set_caption('The Shooter Game')
font.init()
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))
font2 = font.Font(None, 36)


mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('pistol-shot.mp3')

font1 = font.Font(None, 80)
win = font1.render('you win!!', True, (0, 255, 0))
lose = font1.render('you lose..', True, (255, 0, 0))


class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys [K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys [K_RIGHT] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx - 20, self.rect.top, 35, 50, -15)
        bullets.add(bullet)
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill

monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy('ufo.jpg', randint(80, win_width -80), -40, 80, 50, randint(1, 10))
    monsters.add(monster)

bullets = sprite.Group()
score = 0
lost = 0
max_lost = 10
goal = 20
ship = Player('rocket.png.jpg', 5, win_height - 100, 80, 100, 10)

run = True
finish = False
while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                fire_sound.play()
                ship.fire()

    if not finish:
        window.blit(background, (0, 0))
        text = font2.render('Score: ' + str(score), 1,(255, 255, 255))
        window.blit(text, (10,20))

        text_lose = font2.render('Missed:' + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))

        ship.update()
        ship.reset()

        bullets.update()
        bullets.draw(window)

        monsters.update()
        monsters.draw(window)

        colliders = sprite.groupcollide(monsters, bullets, True, True)
        for c in colliders:
            score += 1
            monster = Enemy('ufo.jpg', randint(80, win_width -80), -40, 80, 50, randint(1, 6))
            monsters.add(monster)

        if sprite.spritecollideany(ship, monsters) or lost >= max_lost:
            finish = True
            window.blit(lose, (200, 200))


        if score >= goal:
                finish = True
                window.blit(win, (200, 200))


        display.update()
    time.delay(50)