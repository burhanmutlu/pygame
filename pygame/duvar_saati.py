import datetime
import pygame
import math

pygame.init()

WIDTH, HEIGHT = 800, 600
BACKGROUND_COLOR = (225, 215, 215)
CLOCK_COLOR = (0, 0, 0)
CLOCK_SECOND_COLOR = (255, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wall Clock")

clock = pygame.time.Clock()
center = (WIDTH //2 , HEIGHT // 2)

# Saatin merkez noktasından başlayarak saat, dakika ve saniye ibrelerini çizen fonksiyon
def point(angle, length):
    r= math.radians(angle-90)
    x = center[0] + math.cos(r) * length
    y = center[1] + math.sin(r) * length
    return (x, y)

is_running = True
while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False

    screen.fill(BACKGROUND_COLOR)

    # Saat çerçevisi
    pygame.draw.circle(screen, CLOCK_COLOR, center, 180, 5)
    pygame.draw.circle(screen, (150,200,150), center, 175)

    pygame.draw.circle(screen, (129, 133, 137), (center[0],center[1]-230), 7)
    pygame.draw.ellipse(screen, (215,255,0), (center[0]-15,center[1]-240, 30, 60), 2)

    # Saat noktaları
    for i in range(60):
        is_long = i % 5 == 0
        pygame.draw.line(screen, 
                         CLOCK_COLOR, 
                         point(i * 6, 155 if is_long else 163),
                         point(i * 6 ,172),
                         4 if is_long else 1)

    # Rakamlar
    for i in range(1, 13):
        text = pygame.font.SysFont("Segoe UI", 30).render(str(i), True, CLOCK_COLOR)
        screen.blit(text, text.get_rect(center=point(i * 30, 130)))

    # Şuanki zaman
    now = datetime.datetime.now()
    hour = now.hour % 12
    minute = now.minute
    second = now.second + now.microsecond / 1_000_000

    # Dijital saat
    text2 = pygame.font.SysFont("Arial", 30).render(str(now.hour) + ":" + str(now.minute) + ":" + str(now.second), True, CLOCK_COLOR)
    screen.blit(text2, text2.get_rect(center=(WIDTH-50, HEIGHT-50)))

    # İbreler
    pygame.draw.line(screen, CLOCK_SECOND_COLOR, center, point(second * 6, 145), 2)
    pygame.draw.line(screen, CLOCK_COLOR, center, point(minute * 6 + second * 0.1, 115), 5)
    pygame.draw.line(screen, CLOCK_COLOR, center, point(hour * 30 + minute * 0.5, 85), 7)

    # Merkez noktası 
    pygame.draw.circle(screen, CLOCK_COLOR, center, 4.5)

    pygame.display.flip()
    clock.tick(60)
    
pygame.quit()

"""
1- saat sesi eklenecek
2- alarm kurma modu olsun
3- alarm çaldığında alarm sesi çalsın ve alarm moduna geçsin
ve yanda iki kulak gibi şey olsun
4- gün ay ve yıl bilgisi eklenebilir
(2024-06-05) şeklinde gelecek ama sen 06 yerine haziran yazdır dizi mantığı gibi düşün liste oluştur 
indekse göre ocak şubat mart diye yaz 01 ise ocak gelecek 02 ise şubat...
5- namaz vakitleri eklenebilir

"""
