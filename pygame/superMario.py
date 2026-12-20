import pygame
from random import randint 

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Super Mario")

default_img = pygame.image.load("default.png")

def upload_image(path, size:set):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.scale(img, size)
    except FileNotFoundError:
        try:
            return pygame.transform.scale(default_img, size)
        except FileNotFoundError:
            return None


mario_img = upload_image("mario.png", (80,100))
background_img = upload_image("background.jpg",(WIDTH,HEIGHT))
background_img.set_alpha(120)

class MarioBody:
    def __init__(self, x,y):
        self.img = mario_img
        self.x = x
        self.y = y
        self.velocity_x = 0
        self.velocity_y = 0
        self.g_value = 1
        self.jump_power = -15
        self.sekme_gucu = 0.6
        self.air_friction = 0.9
        self.is_jumping = True

    @property
    def rect(self):
        return self.img.get_rect(center=(self.x,self.y))

    def update(self):
        self.velocity_y += self.g_value
        self.velocity_x *= self.air_friction

        self.x += self.velocity_x
        self.y += self.velocity_y

        if self.y >= HEIGHT-50: #yere degerse ne olacak
            self.y = HEIGHT-50

            if abs(self.velocity_y) > 2:
                self.velocity_y = self.sekme_gucu * (-self.velocity_y)
            else:
                self.velocity_y = 0
                self.is_jumping = False
        else: 
            self.is_jumping = True

    def jump(self):
        if not self.is_jumping:
            self.velocity_y = self.jump_power
            self.is_jumping = True

    def draw(self,screen):
        img = self.img
        if img:
            if self.velocity_x < 0: #sola gidiyorsa
                img = pygame.transform.flip(self.img,True, False)
            screen.blit(img, self.rect)



mario = MarioBody(20,40)

particles = []

is_running = True
while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                mario.jump()
                for i in range(16):
                    #particles.append([pygame.rect.Rect(randint(round(mario.x-20),round(mario.x+20)),randint(round(mario.y+20),round(mario.y-1)),10,10)])
                    particles.append([mario.img.get_rect().centerx,
                                      HEIGHT - mario.img.get_rect().bottom,
                                      randint(-3,3), 
                                      randint(-2,0),
                                      randint(4,8)])
                    
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        mario.velocity_x += -1
    if keys[pygame.K_RIGHT]:
        mario.velocity_x += 1
    
    screen.fill((45,45,45))
    screen.blit(background_img,(0,0))

    if mario.is_jumping:
        for p in particles:
            p[0] += p[2]
            p[1] += p[3]
            p[4] -= 0.2
            if p[4]<=0:
                particles.remove(p)
            else:
                pygame.draw.circle(screen,(255,255,255),(int(p[0]),int(p[1])),p[4])



    mario.draw(screen)
    mario.update()

    #denemeler 




    
    pygame.display.flip()
    pygame.time.Clock().tick(60)

pygame.quit()
