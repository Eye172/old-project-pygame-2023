import pygame
import random

pygame.init()
pygame.time.set_timer(pygame.USEREVENT, 2000)

W, H = 1000, 500
sc = pygame.display.set_mode((W, H))
pygame.display.set_caption('Ashes of Time <0>')

kio=False
stop=0
game_score = 0
diorene=1
v=0
FPS = 60
clock = pygame.time.Clock()

pl = pygame.sprite.Sprite()
en = pygame.sprite.Group()
sp = pygame.sprite.Group()

walk_right=[pygame.image.load('R1.png'),pygame.image.load('R2.png'),pygame.image.load('R3.png'),pygame.image.load('R4.png'),pygame.image.load('R5.png'),pygame.image.load('R6.png')]
walk_left=[pygame.image.load('L1.png'),pygame.image.load('L2.png'),pygame.image.load('L3.png'),pygame.image.load('L4.png'),pygame.image.load('L5.png'),pygame.image.load('L6.png')]
kR = ['Knight_R1.png', 'Knight_R2.png', 'Knight_R3.png']
kL = ['Knight_L1.png', 'Knight_L2.png', 'Knight_L3.png']
spR=pygame.image.load('Nameless_Spear_R.png')
spL=pygame.image.load('Nameless_Spear_L.png')
bg = pygame.image.load('BG_1.jpg')
bg2 = pygame.image.load('BG_2.jpg')
bg3 = pygame.image.load('BG_3.jpg')
CHAR=pygame.image.load('CHAR_1.png')

f = pygame.font.SysFont('arial', 30)
f2 = pygame.font.SysFont('arial', 100)
class opi():
    def __init__(self,image,x,y):
        pygame.sprite.Sprite.__init__(self)
        self.image = image
        self.rect = self.image.get_rect(centerx=W//2, bottom=H-5)
        self.tf_jump1=False
        self.jc1=10
        self.tf_left1=False
        self.tf_right1=False
        self.wc1=0
        self.hp=5
    def drawing():
        if self.wc1+1>=18:
            self.wc1=0
            
        if not(self.stn):
            if self.tf_left1:
                self.image=walk_left[self.wc1//3]
                self.wc1+=1
            elif self.tf_right1:
                self.image=walk_right[self.wc1//3]
                self.wc1+=1
        else:
            if self.tf_left1:
                self.image=walk_left[0]
            else:
                self.image=walk_right[0]
                
class evil(pygame.sprite.Sprite):
    def __init__(self,x,speed,surf,group):
        pygame.sprite.Sprite.__init__(self)
        self.image = surf
        self.rect = self.image.get_rect(center=(x,0))
        self.speed = speed
        self.add(group)
       
    def update(self,*args):
        if self.rect.y < args[0] - 20:
            self.rect.y += self.speed
        else:
            self.rect.y = 0
        if pl_rect.hp==0:
            mio=False
           
def drawer(rootex, diorene):
    if diorene==1:
        rootex.blit(bg, (0, 0))
    if diorene==2:
        rootex.blit(bg2, (0, 0))
    if diorene==3:
        rootex.blit(bg3, (1, 1))
    if diorene==4:
        rootex.blit(bg4, (2, 2))
    if stop==0:
        en.draw(rootex)
        sc_text = f.render(str(game_score), 1, (94, 138, 14))
        sc.blit(sc_text, (20, 10))
    elif stop==1:
        sc_text = f2.render("WIN", 1, (94, 138, 14))
        sc.blit(sc_text, (20, 10))

def createEN(group,kR,kL):
    x = random.randint(20, W-20)
    speed = random.randint(1, 4)
    if x>500:
        v=0
    else:
        v=1
    if v==0:
        indx = random.randint(0, len(kR)-1)
        return evil(x, speed, kR[indx], group)
    elif v==1:
        indx = random.randint(0, len(kL)-1)
        return evil(x, speed, kL[indx], group)

def collideEN():
    global game_score
    for ball in en:
        if sp_rect.rect.collidepoint(ball.rect.center):
            game_score += 100
            ball.kill()
        if ball.rect.y>570:
            pygame.quit()

def collidePL():
    global game_score
    for ball in en:
        if t_rect.rect.collidepoint(ball.rect.center):
            game_score += 100
            ball.kill()
        if ball.rect.y>570:
            pygame.quit()

def xios(keys,kio, game_score, stop, diorene):
    sc_text = f2.render("WIN !!!", 1, (94, 138, 14))
    sc.blit(sc_text, (10, 10))
    if keys[pygame.K_q]:
        pygame.quit()
       
    if keys[pygame.K_e]:
        stop = 0
        diorene = 1
        game_score = 0
        kio=True
   


speed = 10
createEN(en,kR,kL)
pl_rect=player(100,100)
mio=True
while mio:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.USEREVENT:
            createEN(en)
           
    keys = pygame.key.get_pressed()
    if pl_rect.tf_jump1==False:
        if keys[pygame.K_LEFT]:
            pl_rect.rect.x -= speed
            if pl_rect.rect.x < 0:
                pl_rect.rect.x = 0
        elif keys[pygame.K_RIGHT]:
            pl_rect.rect.x += speed
            if pl_rect.rect.x > W-pl_rect.rect.width:
                pl_rect.rect.x = W-pl_rect.rect.width
        elif keys[pygame.K_o]:
            mio=False
            game_score=0
        elif keys[pygame.K_SPACE]:
            pl_rect.tf_jump1 = True
        elif keys[pygame.K_x]:
                if pl_rect.tf_left1:
                    xios=0
                else:
                    xios=1
    else:
        if pl_rect.jc1>=-10:
            pl_rect.i1=1
        if pl_rect.jc1<0:
            pl_rect.i1=-1
            pl_rect.rect.y-=(pl_rect.jc1**2) * 0.5 *pl_rect.i1
            pl_rect.jc1-=1
        else:
            pl_rect.tf_jump1=False
            pl_rect.jc1=10
   
    clock.tick(FPS)
   
    if game_score >= 500:
        diorene = 2
    if game_score >= 1000:
        diorene = 3
    if game_score >= 2000:
        diorene = 4
        xios(keys, kio, game_score, stop, diorene)
        stop = 1
        drawer(sc, diorene)
       
    if kio==True:
        createBall(balls)
        pl_rect=opi(CHAR,100,100)
        kio=False
        pygame.display.update()
       
    if stop == 0:
        drawer(sc, diorene)
       
        collideBalls()
       
        sc.blit(telega, t_rect)
       
        en.update(H)
       
        pygame.display.update()
       
pygame.quit()
