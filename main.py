from pygame import * # type: ignore

init() 
mixer.init()

win_width = 700
win_height = 500

class GameSprite(sprite.Sprite): # type: ignore
    def __init__(self, player_image, player_x, player_y, size_x, size_y): # type: ignore
        super().__init__() # type: ignore
        self.image = transform.scale(image.load(player_image), (size_x, size_y)) # type: ignore
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite): # type: ignore
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed, player_y_speed): # type: ignore
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed

    def update(self):
        if packman.rect.x <= win_width-80 and packman.x_speed > 0 or packman.rect.x >= 0 and packman.x_speed < 0:
            self.rect.x += self.x_speed
        platform_touched = sprite.spritecollide(self, barriers, False) # type: ignore
        if self.x_speed > 0:
            for p in platform_touched:
                self.rect.right = min(self.rect.right, p.rect.left)
        elif self.x_speed < 0:
            for p in platform_touched:
                self.rect.left = max(self.rect.left, p.rect.right)

        if packman.rect.y <= win_height-80 and packman.y_speed > 0 or packman.rect.y >= 0 and packman.y_speed < 0:
            self.rect.y += self.y_speed
        platform_touched = sprite.spritecollide(self, barriers, False) # type: ignore
        if self.y_speed > 0:
            for p in platform_touched:
                self.rect.bottom = min(self.rect.bottom, p.rect.top)
        elif self.y_speed < 0:
            for p in platform_touched:
                self.rect.top = max(self.rect.top, p.rect.bottom)

class Enemy(GameSprite):
    side = "left"
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
    def update(self):
        if self.rect.x <= 420:
            self.side = "right"
        if self.rect.x == win_width - 85:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__(player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width + 10:
            self.kill()

win_width = 700
win_height = 500
background_color = (119, 210, 223)
display.set_caption("Maze") # type: ignore
window = display.set_mode((win_width, win_height)) # type: ignore

barriers = sprite.Group() # type: ignore
w1 = GameSprite('platform2.png', win_width / 2 - win_width / 3, win_height / 2, 300, 50) # type: ignore
w2 = GameSprite('platform2_v.png', 370, 100, 40, 400) # type: ignore
barriers.add(w1)
barriers.add(w2)

packman = Player('player.png', 5, win_height - 80, 80, 80, 0, 0) # type: ignore
final_sprite = GameSprite('goal.png', win_width - 85, win_height - 100, 80, 80)
bullets = sprite.Group()

mosnter1 = Enemy('enemy.png', win_width - 100, 100, 80, 80, 5) # type: ignore
mosnter2 = Enemy('enemy.png', win_width - -50, 100, 80, 80, 5) # type: ignore
mosnters = sprite.Group() # type: ignore
mosnters.add(mosnter1) # type: ignore
mosnters.add(mosnter2) # type: ignore

main_sound = mixer.Sound('assets/sound.wav')
lose_sound = mixer.Sound('assets/lose.wav')
winner_sound = mixer.Sound('assets/win.wav')

main_sound.play()
main_sound.set_volume(0.5)
main_sound.play(-1)

run = True
finish = False

while run: # type: ignore
    time.delay(50) # type: ignore
    window.fill(background_color) # type: ignore

    for e in event.get(): # type: ignore
        if e.type == QUIT: # type: ignore
            run = False
        elif e.type == KEYDOWN: # type: ignore
            if e.key == K_LEFT: # type: ignore
                packman.x_speed = -5
            elif e.key == K_RIGHT: # type: ignore
                packman.x_speed = 5
            elif e.key == K_UP: # type: ignore
                packman.y_speed = -5
            elif e.key == K_DOWN: # type: ignore
                packman.y_speed = 5
            else:
                e.key == K_SPACE
                bullet = Bullet(
                    'Bullet.png',
                    packman.rect.right - 10,
                    packman.rect.centery - 5,20, 10, 10
                )
                bullets.add(bullet)

        elif e.type == KEYUP: # type: ignore
            if e.key == K_LEFT: # type: ignore
                packman.x_speed = 0
            elif e.key == K_RIGHT: # type: ignore
                packman.x_speed = 0 
            elif e.key == K_UP: # type: ignore
                packman.y_speed = 0
            elif e.key == K_DOWN: # type: ignore
                packman.y_speed = 0

    if sprite.spritecollide(packman, mosnters, False): # type: ignore
        run = False

    if not finish:
        window.fill(background_color)
        packman.update()
        bullets.update()
        bullets.draw(window)
        packman.reset()
        barriers.draw(window)
        final_sprite.reset()

        sprite.groupcollide(mosnters, bullets, True, True)
        mosnters.update()
        mosnters.draw(window)
        sprite.groupcollide(bullets, barriers, True, False)
    
        if sprite.spritecollide(packman, mosnters, False):
            finish = True
            main_sound.stop()
            lose_sound.play()
            img = image.load('game.over.png')
            d = img.get_weidht() // img.get_height
            window.fill((255, 255, 255))
            window.blitt(transform.scale(img, (win_height * d, win_height)), (0, 0))

        if sprite.collide_rect(packman, final_sprite):
            finish = True
            main_sound.stop()
            winner_sound.play()
            img = image.load('images.jpg')
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))

    display.update() # type: ignore
