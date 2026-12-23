import time

import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600

clock = pygame.time.Clock()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dusman Vurma Oyunu")

mermi_ses = pygame.mixer.Sound("mermi_ses.mp3")

top_pos = pygame.math.Vector2(WIDTH // 2, HEIGHT // 2)

mermiler = []
hedefler = []
skor = 0
MERMI_HIZI = 10
sure = 30

skor_yazi = pygame.font.SysFont("Arial", 30, bold=True)

def yeni_hedef():
    x = random.randint(0, WIDTH - 50)
    y = random.randint(0, HEIGHT - 50)

    # #Karakter değmeme
    # if not WIDTH//2-100<=x:
    #     x -= 100
    # if not WIDTH // 2 + 100 >= x:
    #     x += 100

    return pygame.Rect(x, y, 40, 40)

ozel_guc = False

for _ in range(5):
    hedefler.append(yeni_hedef())
durma = 0

is_running = True
while is_running:
    bas = time.time()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False

        # Fare tıklaması ile mermi ateşleme
        if event.type == pygame.MOUSEBUTTONDOWN:
            durma = 0.1
            fare = pygame.math.Vector2(pygame.mouse.get_pos())
            yon = (fare - top_pos).normalize()
            mermiler.append([top_pos.copy(), yon])
            mermi_ses.play()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_d]:
        ozel_guc = True
    else:
        ozel_guc = False

    screen.fill((0, 0, 0))

    # Namlu çizimi
    pygame.draw.circle(screen, (0, 0, 255), top_pos, 25)
    fare = pygame.math.Vector2(pygame.mouse.get_pos())
    if fare != top_pos:
        namlu_ucu = top_pos + (fare - top_pos).normalize() * 45
        pygame.draw.line(screen, (0, 0, 255), top_pos, namlu_ucu, 12)

    # Mermileri çiz
    for mermi in mermiler:
        mermi[0] += mermi[1] * MERMI_HIZI
        if ozel_guc:
            pygame.draw.circle(screen, (0, 150, 210), mermi[0], 25)
        else:
            pygame.draw.circle(screen, (255, 255, 0), mermi[0], 5)

    # Ekranın dışına çıkan mermileri temizle
    mermiler = [mermi for mermi in mermiler if 0 <= mermi[0].x <= WIDTH and 0 <= mermi[0].y <= HEIGHT]

    # Hedefleri çiz
    for hedef in hedefler:
        pygame.draw.rect(screen, (0, 255, 0), hedef)

    #Çarpışma kontrolü
    for mermi in mermiler:
        mermi_rect = pygame.Rect(mermi[0].x-5,mermi[0].y-5,10,10)
        for hedef in hedefler:
            if hedef.colliderect(mermi_rect):
                hedefler.remove(hedef)
                mermiler.remove(mermi)
                skor+=1
                sure += 0.5
                hedefler.append(yeni_hedef())
                break
    #Oyun kapatma
    if sure<=0:
        kapatma = True
        while kapatma:
            screen.fill((255,0,0))

            son_yazi = pygame.font.SysFont("Arial",60).render("GAME OVER",True,(255,255,255))
            son_yazi_kucuk = pygame.font.SysFont("Arial",20).render("Tekrar oynamak icin [R] tusuna bas.",True,(255,255,255))
            screen.blit(son_yazi,(WIDTH//2+100,HEIGHT//2+60))
            screen.blit(son_yazi_kucuk, (WIDTH // 2 + 125, HEIGHT // 2 + 150))
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    is_running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        hedefler = []
                        mermiler = []
                        skor = 0
                        sure = 30
                        for _ in range(5):
                            hedefler.append(yeni_hedef())
                        kapatma = False

            pygame.display.update()
        bas = time.time()

    #Skor hesaplama
    skor_yazi_mer =skor_yazi.render(f"Skor: {skor}", True, (255, 255, 255))

    #Süre hesaplama
    sure_yazi_mer = skor_yazi.render(f"Sure: {int(sure)}", True, (255, 255, 255))

    screen.blit(skor_yazi_mer,(10,10))
    screen.blit(sure_yazi_mer,(10,40))

    if durma >0:
        durma -= (time.time()-bas)
        pygame.draw.circle(screen,(255,0,0),pygame.mouse.get_pos(),20)

    pygame.display.flip()
    clock.tick(60)
    sure -= time.time() - bas

pygame.quit()


"""
1 - özel güç süresi ekle,
2 - düşmanlar kovalar ve değerse can azalır,
3 - 
"""