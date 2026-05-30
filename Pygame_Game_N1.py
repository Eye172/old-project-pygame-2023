import pygame
import random
import asyncio
t=0
x1=499
y1=350
w1=50
h1=100
w2=100
h2=14
w3=200
h3=170
w4=77
h4=90
tf_jump1=False
jc1=10
tf_left1=False
tf_right1=False
wc1=0
wc2=0
v1=1
blts=[]
score=0
speed=0
c=True
tiomere=0

pygame.init()
root = pygame.display.set_mode((1000,500))
pygame.display.set_caption("Game_N1")

walk_right=[pygame.image.load('R1.png'),pygame.image.load('R2.png'),pygame.image.load('R3.png'),pygame.image.load('R4.png'),pygame.image.load('R5.png'),pygame.image.load('R6.png')]
walk_left=[pygame.image.load('L1.png'),pygame.image.load('L2.png'),pygame.image.load('L3.png'),pygame.image.load('L4.png'),pygame.image.load('L5.png'),pygame.image.load('L6.png')]
bg=pygame.image.load('BG_1.jpg')
bg2=pygame.image.load('BG_2.jpg')
bg3=pygame.image.load('BG_3.jpg')
mn=pygame.image.load('MN_2.jpg')
mn2=pygame.image.load('MN_3.jpg')
char=pygame.image.load('CHAR_1.png')
knight_r=[pygame.image.load('Knight_R1.png'),pygame.image.load('Knight_R2.png'),pygame.image.load('Knight_R3.png')]
knight_l=[pygame.image.load('Knight_L1.png'),pygame.image.load('Knight_L2.png'),pygame.image.load('Knight_L3.png')]
watcher=pygame.image.load('Watcher_1.png')
br_img=pygame.image.load('Nameless_Spear_R.png')
bl_img=pygame.image.load('Nameless_Spear_L.png')
music_file=pygame.mixer.music.load("music1.mp3")

class opi(pygame.sprite.Sprite):
    def __init__(self,hp,x1,y1,w1,h1,img,gp):
        pygame.sprite.Sprite.__init__(self)
        self.image=img
        self.hp=hp
        self.x1=x1
        self.y1=y1
        self.w1=w1
        self.h1=h1
        self.rect = self.image.get_rect(centerx=x1, bottom=y1)
        self.v1=1
        self.tf_jump1=False
        self.jc1=10
        self.tf_left1=False
        self.tf_right1=False
        self.wc1=0
        self.stn=True
        self.add(gp)
        
    def draw(self):  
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
                
class obi(object):
    def __init__(self,xb,yb,fc,w2,h2):
        self.xb = xb
        self.yb = yb
        self.fc = fc
        self.v1 = 8 * fc
        self.wb = w2
        self.hb = h2

    def draw(self,rootex):
        if eye1.tf_right1==True:
            rootex.blit(br_img, (self.xb,self.yb))
            pygame.display.update()
        elif eye1.tf_left1==True:
            rootex.blit(bl_img, (self.xb-100,self.yb))
            pygame.display.update()
       
class evil(pygame.sprite.Sprite):
    def __init__(self,x1,x2,y12,hp2,gp):
        pygame.sprite.Sprite.__init__(self)
        self.x1=x1
        self.x2=x2
        self.y12=y12
        self.hp2=hp2
        self.wc2=0
        self.image=knight_r[self.wc2//3]
        self.rect = self.image.get_rect(center=(x1,350))
        self.speed = speed
        self.add(gp)
    def start(self,rootex,wc2):
        if self.wc2+1>=9:
            self.wc2=0
        if self.tf_left1:
                self.imagex=knight_l[self.wc2//3]
                self.wc2+=1
        elif self.tf_right1:
                self.imagex=knight_r[self.wc2//3]
                self.wc2+=1
        speed = random.randint(1, 4)
        v = random.randint(0,2)
        if v==0:
            self.x1=20
        elif v==1:
            self.x1=980
    
        return Ball(self.x1, speed, self.imagex, gp)
        
        
    def check(self,v):
        if t<200:
            speed=1
        elif t<300:
            speed=2
        elif t<400:
            speed=3
        elif t<500:
            speed=4
        elif t<600:
            speed=5
        elif t<720:
            speed=7
        if c==False:
            if v==0:
                self.x1+=speed
                if self.x1>900:
                    v=1
            elif v==1:
                self.x2-=speed
                if self.x2>100:
                    v=0

pl_gp=pygame.sprite.Group()
en_gp=pygame.sprite.Group()
sp_gp=pygame.sprite.Group()
eye1=opi(3,x1,y1,w1,h1,char,pl_gp)
eclipse=evil(100,900,y1,10,en_gp)
onoff=False
qwe=True
time=pygame.time.Clock()
en=pygame.sprite.Group()
pl=pygame.sprite.Group()
kp=pygame.sprite.Group()


def bg_change(tiomere,root):
    if tiomere==0:
        root.blit(bg,(0,0))
    elif tiomere==1:
        root.blit(bg2,(0,0))
    elif tiomere==2:
        root.blit(bg3,(0,0))
    opi.draw(eye1,root)
    evil.start(eclipse,root)
    for blt in blts:
        blt.draw(root)
    f1 = pygame.font.Font(None, 100)
    f2 = pygame.font.Font(None, 50)
    if eye1.hp==3:
        text1 = f1.render('❤ ❤ ❤', True,(180, 0, 0))
    elif eye1.hp==2:
        text1 = f1.render('❤ ❤', True,(180, 0, 0))
    elif eye1.hp==1:
        text1 = f1.render('❤', True,(180, 0, 0))
    elif eye1.hp>=0:
        text1 = f1.render('GAME OVER', True,(180, 0, 0))
    text2 = f2.render(str(score), True,(180, 0, 0))
    root.blit(text1, (500, 100))
    root.blit(text2, (50, 100))
    pygame.display.update()
    
def music_stp():
    pygame.mixer.music.stop()
    
def music_on():
    pygame.mixer.music.play(-1)
    
def menu(onoff,root):
    if onoff==False:
        kio = pygame.key.get_pressed()
        root = pygame.display.set_mode((500,749))
        root.blit(mn,(0,0)) 
        if kio[pygame.K_q]:
            pygame.quit()
        if kio[pygame.K_z]:
            root.blit(mn2,(0,0))
        if kio[pygame.K_e]:
            onoff=True
            root = pygame.display.set_mode((1000,500))
def col_con():
    while qwe:
        menu(onoff,root)
yxilon=1
if yxilon==1:
    while onoff:
        time.tick(27)
        if eye1.hp==0 or eye1.hp<0:
            onoff=False
            score=0
            eye1=opi(3,x1,y1,w1,h1)
            eclipse=evil(100,900,y1,10)
        else:
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    onoff=False

            for blt in blts:
                if blt.xb < eye1.x1 and blt.xb > eye1.x1*-1:
                    blt.xb += blt.v1
                else:
                    blts.pop(blts.index(blt))
            
            t+=1
            print(t)
            if c==True:
                music_on()
                v=random.randint(0,1)
                evil.start(eclipse,root)
                c=False
            evil.check(eclipse, v)
            keys = pygame.key.get_pressed()  
    
            if eye1.tf_jump1==False:
                if keys[pygame.K_d] and eye1.rect.x<1000-eye1.w1-eye1.v1:
                    eye1.rect.x+=eye1.v1
                    eye1.tf_left1=False
                    eye1.tf_right1=True
                    eye1.stn=False
                elif keys[pygame.K_a] and eye1.rect.x>eye1.v1:
                    eye1.rect.x-=eye1.v1
                    eye1.tf_left1=True
                    eye1.stn=False
                    eye1.tf_right1=False
                elif keys[pygame.K_SPACE]:
                    eye1.tf_jump1 = True
                elif keys[pygame.K_x]:
                    if eye1.tf_left1:
                        fc = -1
                    else:
                        fc = 1
                    if len(blts) < 5:
                        blts.append(obi(round(eye1.rect.x + eye1.w1 //2), round(eye1.rect.y + eye1.h1//2), fc, w2, h2))
                else:
                    eye1.stn=True
                    eye1.wc1=0
            else:
                if eye1.jc1>=-10:
                    eye1.i1=1
                    if eye1.jc1<0:
                        eye1.i1=-1
                    eye1.rect.y-=(eye1.jc1**2) * 0.5 *eye1.i1
                    eye1.jc1-=1
                else:
                    eye1.tf_jump1=False
                    eye1.jc1=10
            
            col_con()
            sc.blit(eye1.image, eye1)
            bg_change(score,root)
            
    
pygame.quit()

