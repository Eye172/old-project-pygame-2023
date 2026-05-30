import pygame
import random
import asyncio

# Инициализация Pygame
pygame.init()

# Цвета RGB
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Размер окна
WIDTH = 1000
HEIGHT = 500

# Создание окна
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Time keeper ...")

# Изображение героя, предметов и фонов
char=pygame.image.load('CHAR_1.png')
walk_right=[pygame.image.load('R1.png'),pygame.image.load('R2.png'),pygame.image.load('R3.png'),pygame.image.load('R4.png'),pygame.image.load('R5.png'),pygame.image.load('R6.png'),pygame.image.load('L3.png')]
walk_left=[pygame.image.load('L2.png'),pygame.image.load('L3.png'),pygame.image.load('L4.png'),pygame.image.load('L5.png'),pygame.image.load('L6.png'),pygame.image.load('L3.png')]
coin0_img = pygame.image.load("BULLET_1.png")
coin1_img = pygame.image.load("RUNE_1.png")
coin2_img = pygame.image.load("WU_1.png")
coin3_img = pygame.image.load("Pla_1.png")
coin4_img = pygame.image.load("STAR_1.jpg")
coin5_img = pygame.image.load("WU_2.png")
coin5_img = pygame.image.load("WU_2.png")
bg1 = pygame.image.load("BG_1.jpg")
bg2 = pygame.image.load("BG_2.jpg")
bg3 = pygame.image.load("BG_3.jpg")
bg4 = pygame.image.load("BG_4.jpg")
bg5 = pygame.image.load("BG_5.jpg")
bg6 = pygame.image.load("BG_6.jpg")
bg7 = pygame.image.load("BG_7.jpg")
bg8 = pygame.image.load("BG_8.jpg")
mn = pygame.image.load("MN_1.jpg")

# Файлы музыки
music_file=pygame.mixer.music.load("music1.mp3")


# Задаем шрифт
f = pygame.font.SysFont('arial', 30)

# Переменная для количества игровых баллов
score=0

# Переменная "Разлом во времени" ( Найдите за что она отвечает )
diorene=1

# Секретная переменная ( Найдите за что она отвечает )
secret=""

# Переменная "Храниtель Времени" ( Найдите за что она отвечает )
t=10000

# Переменная количества побед игрока
w=0

# Переменная "Vозродитель" ( Найдите за что она отвечает )
v=10000

# Класс героя
class Hero:
    def __init__(self):
        self.x = 50
        self.y = 50
        self.width = 50
        self.height = 100
        self.speed = 5
        self.image = char
        self.wc1 = 0
        self.tf_left1=False
        self.tf_right1=True
    def move_left(self):
        self.x -= self.speed

    def move_right(self):
        self.x += self.speed

    def move_up(self):
        self.y -= self.speed

    def move_down(self):
        self.y += self.speed

    def draw(self, win):
        if self.wc1+1>=18:
            self.wc1=0
            
        if self.tf_left1:
                self.image=walk_left[self.wc1//3]
                self.wc1+=1
        elif self.tf_right1:
                self.image=walk_right[self.wc1//3]
                self.wc1+=1
        win.blit(self.image, (self.x, self.y))

# Класс предмета
class Coin:
    def __init__(self):
        self.x = random.randint(0, WIDTH-20)
        self.y = random.randint(0, HEIGHT-35)
        self.width = 40
        self.height = 35
        self.image = coin2_img

    def draw(self, win):
        win.blit(self.image, (self.x, self.y))

#Функция для рисования обьектов и отображения баллов игрока
def drawer(win, diorene, score, coin, t, w):
    if diorene == 1:
        win.blit(bg1, (0,0))
        coin.image = coin2_img
    if diorene == 2:
        win.blit(bg2, (0,0))
        coin.image = coin0_img
    if diorene == 3:
        win.blit(bg3, (0,0))
        coin.image = coin1_img
    if diorene == 4:
        win.blit(bg4, (0,0))
        coin.image = coin3_img
    if diorene == 5:
        win.blit(bg5, (0,0))
        coin.image = coin4_img
    if diorene == 6:
        win.blit(bg6, (0,0))
        coin.image = coin2_img
    if diorene == 7:
        win.blit(bg7, (0,0))
        coin.image = coin5_img
    if diorene == 8:
        win.blit(bg8, (0,0))
        coin.image = coin5_img
    text1 = f.render(str(score), 1, (172, 20, 120))
    win.blit(text1, (20, 10))
    text2 = f.render(str(t//40), 1, (45, 100, 255))
    win.blit(text2, (20, 50))
    text3 = f.render(str(w), 1, (205, 255, 205))
    win.blit(text3, (20, 450))

# Остановка музыки
def music_stp():
    pygame.mixer.music.stop()

# Включение музыки 1
def music_on():
    pygame.mixer.music.play(-1)
    
# Включение музыки 2
def music_on2():
    music_file=pygame.mixer.music.load("music2.mp3") 
    pygame.mixer.music.play(-1)

# Ожидание
async def WAIT():
    await asyncio.sleep(30)

# Основной игровой цикл
def main(score, diorene, t, w, v):
    run = True
    clock = pygame.time.Clock()

    hero = Hero()
    coin = Coin()

    while run:
        # События Pygame
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                music_stp()
                run = False
                pygame.quit()
                quit()
                
        # Условие победы
        if v==0:
            run = False
            secret = "YOU WIN "
                
        # Движение героя
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and hero.x > hero.speed:
            hero.move_left()
            hero.tf_left1=True
            hero.tf_right1=False
        if keys[pygame.K_RIGHT] and hero.x < WIDTH - hero.speed - hero.width:
            hero.move_right()
            hero.tf_left1=False
            hero.tf_right1=True
        if keys[pygame.K_UP] and hero.y > hero.speed:
            hero.move_up()
        if keys[pygame.K_DOWN] and hero.y < HEIGHT - hero.speed - hero.height:
            hero.move_down()
        if keys[pygame.K_o]:
            pygame.quit()
            
        # Проверка количества баллов игрока
        if score == 100 :
            diorene = 2
        if score == 200:
            diorene = 3
        if score == 300:
            diorene = 4
        if score == 400:
            diorene = 5
        if score == 500:
            diorene = 6
        if score == 600:
            diorene = 7
        if score == 700:
            diorene = 8
        if score == 800:
            diorene = 1
            score=0
            t+=v
            coin=Coin()
            hero=Hero()
            v-=2000
            w+=1
        
        t-=1
        
        # Рисование игровых объектов
        drawer(win, diorene, score, coin, t, w)
        hero.draw(win)
        coin.draw(win)
        pygame.display.update()

        # Проверка столкновения героя и предмета
        if hero.x < coin.x + coin.width and hero.x + hero.width > coin.x and hero.y < coin.y + coin.height and hero.y + hero.height > coin.y:
            coin = Coin()
            score+=10

        # Обновление экрана
        pygame.display.update()
        
        # Скорость игрового времени
        clock.tick(100)
        
        
        # Условие поражения
        if t==0:
            run = False
            secret = "Oh, you died ... "
            

# Запуск игры
if __name__ == "__main__":
    music_on()
    main(score, diorene, t, w, v)

music_stp()
music_on2()
win2 = pygame.display.set_mode((500, 10))
pygame.display.set_caption(secret+"Number of WINS: "+str(w)+" Last Game Points: "+str(score))
win2.blit(mn,(0, 0))
text4 = f.render("Number of WINS: "+str(w)+" Last Game Points: "+str(score), 1, (255, 245, 255))
win2.blit(text4, (0, 0))
asyncio.run(WAIT())
pygame.quit() 