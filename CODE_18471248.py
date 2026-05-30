#запускаем пайгейм
import pygame
import asyncio
import random
pygame.init()
#создаем окно
win = pygame.display.set_mode((1000,800))

pygame.display.set_caption("First Game")
#загружаем изображение
walkRight = [pygame.image.load('R1.png'), pygame.image.load('R2.png'), pygame.image.load('R3.png'), pygame.image.load('R4.png'), pygame.image.load('R5.png'), pygame.image.load('R6.png'), pygame.image.load('R7.png'), pygame.image.load('R8.png'), pygame.image.load('R9.png')]
walkLeft = [pygame.image.load('L1.png'), pygame.image.load('L2.png'), pygame.image.load('L3.png'), pygame.image.load('L4.png'), pygame.image.load('L5.png'), pygame.image.load('L6.png'), pygame.image.load('L7.png'), pygame.image.load('L8.png'), pygame.image.load('L9.png')]
bg = pygame.image.load('bg.jpg')
mn = pygame.image.load('mn.jpg')
char = pygame.image.load('standing.png')
berkR=pygame.image.load('berR.png')
berkL=pygame.image.load('berL.png')
berkR2=pygame.image.load('berR2.png')
berkL2=pygame.image.load('berL2.png')
berkR3=pygame.image.load('berR3.png')
berkL3=pygame.image.load('berL3.png')
#создаем игровое время
clock = pygame.time.Clock()
xio=0
speed=8
score=0
x1=-245
x2=990
y1=500
y2=600
#создаем класс игрока
class player(object):
#создаем перемннные
    def __init__(self,x,y,width,height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vel = 5
        self.isJump = False
        self.left = False
        self.right = False
        self.walkCount = 0
        self.jumpCount = 10
        self.standing = True
#рисуем фон и игрока
    def draw(self, win):
        if self.walkCount + 1 >= 27:
            self.walkCount = 0

        if not(self.standing):
            if self.left:
                win.blit(walkLeft[self.walkCount//3], (self.x,self.y))
                self.walkCount += 1
            elif self.right:
                win.blit(walkRight[self.walkCount//3], (self.x,self.y))
                self.walkCount +=1
        else:
            if self.right:
                win.blit(walkRight[0], (self.x, self.y))
            else:
                win.blit(walkLeft[0], (self.x, self.y))


#используем функцию для рисования фона и копья
def redrawGameWindow():
    win.blit(bg, (0,0))
    man.draw(win) 
    pygame.display.update()

def fenitos(x,y,img):
    if x==-245:
        kure=True
    else:
        if kure==True:
            while x<950:
                x+=speed
                q=random.randint(4,8)
                win.blit(img, (x, y))
                asyncio.sleep(q)
    if x==990:
        kure2=True
    else:
        if kure2==True:
            while x>-245:
                x-=speed
                q=random.randint(4,8)
                win.blit(img, (x, y))
                asyncio.sleep(q)

    


def tio(score):
    asyncio.sleep(1)
    score+=1
    
def menu():
    win.blit(mn, (0,0))
    keys = pygame.key.get_pressed()
    if keys[pygame.K_q]:
        run = True
    elif keys[pygame.K_v]:
        pygame.quit()
    
    
#размера игрока
man = player(200, 410, 100, 65)
bullets = []
run = False
death=True
#запускаем игрвой цикл
while death:
    score=0
    menu()
    while run:
        #запускаем игровое время
        clock.tick(27)
        #tio(score)
        #проверяем закрыта ли игра
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        #запускаем копья 
        #узнаем нажатые кнопки
        keys = pygame.key.get_pressed()
        #проверяем какие кнопки нажаты
        if 0<score<50:
            dim=random.randint(1,5)
            if dim==1:
                fenitos(berkL, (x1, y1))
            elif dim==2:
                fenitos(berkR, (x2, y1))
            elif dim==3:
                fenitos(berkL, (x1, y2))
            elif dim==4:
                fenitos(berkR, (x2, y2))
        elif 50<score<85:
            bg=pygame.image.load('bg2.jpg')
            dim=random.randint(1,5)
            if dim==1:
                fenitos(berkL2, (x1, y1))
            elif dim==2:
                fenitos(berkR2, (x2, y1))
            elif dim==3:
                fenitos(berkL2, (x1, y2))
            elif dim==4:
                fenitos(berkR2, (x2, y2))
        elif 85<score<125:
            bg=pygame.image.load('bg3.jpg')
            dim=random.randint(1,5)
            if dim==1:
                fenitos(berkL3, (x1, y1))
            elif dim==2:
                fenitos(berkR3, (x2, y1))
            elif dim==3:
                fenitos(berkL3, (x1, y2))
            elif dim==4:
                fenitos(berkR3, (x2, y2))
        if keys[pygame.K_LEFT] and man.x > -245 :
            man.x -= man.vel
            man.left = True
            man.right = False
            man.standing = False
        elif keys[pygame.K_RIGHT] and man.x < 1000 - man.width - man.vel:
            man.x += man.vel
            man.right = True
            man.left = False
            man.standing = False
        else:
            man.standing = True
            man.walkCount = 0
       
        if not(man.isJump):
            if keys[pygame.K_UP]:
                man.isJump = True
                man.right = False
                man.left = False
                man.walkCount = 0
        else:
            if man.jumpCount >= -10:
                neg = 1
                if man.jumpCount < 0:
                    neg = -1
                man.y -= (man.jumpCount ** 2) * 0.5 * neg
                man.jumpCount -= 1
            else:
                man.isJump = False
                man.jumpCount = 10
        
        redrawGameWindow()
