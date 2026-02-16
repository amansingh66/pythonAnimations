import pygame
import math
import random

# ---------- INITIAL SETUP ----------
pygame.init()
WIDTH, HEIGHT = 1400, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Simulation by Aman Singh")
clock = pygame.time.Clock()

# ---------- COLORS ----------
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
YELLOW = (255, 200, 0)
ORANGE = (255, 140, 0)
BLUE = (100, 150, 255)
RED = (255, 80, 80)
GRAY = (180, 180, 180)
CYAN = (120, 255, 255)

# ---------- PLANET DATA ----------
# radius, orbit_distance, speed, color, has_ring
planets = [
    (5, 70, 2.2, GRAY, False),     # Mercury
    (8, 110, 1.6, ORANGE, False),  # Venus
    (9, 150, 1.2, BLUE, False),    # Earth
    (7, 190, 1.0, RED, False),     # Mars
    (18, 250, 0.6, YELLOW, False), # Jupiter
    (15, 310, 0.45, CYAN, True),   # Saturn
    (13, 360, 0.35, WHITE, False), # Uranus
    (12, 420, 0.25, BLUE, False)   # Neptune
]

sun_radius = 35
angle = 0

# ---------- STARS ----------
stars = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(180)]

# ---------- TEXT FUNCTION ----------
def draw_text(text, x, y, size=20):
    font = pygame.font.SysFont("consolas", size)
    label = font.render(text, True, WHITE)
    screen.blit(label, (x, y))

# ---------- MAIN LOOP ----------
running = True
while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BLACK)

    # ---------- DRAW STARS ----------
    for star in stars:
        pygame.draw.circle(screen, WHITE, star, 1)

    # ---------- SUN GLOW (PULSE EFFECT) ----------
    glow = int(8 * abs(math.sin(angle * 0.02)))
    pygame.draw.circle(screen, ORANGE, (WIDTH//2, HEIGHT//2), sun_radius + 12 + glow)
    pygame.draw.circle(screen, YELLOW, (WIDTH//2, HEIGHT//2), sun_radius)

    # ---------- DRAW PLANETS ----------
    for radius, orbit, speed, color, has_ring in planets:
        # Orbit path
        pygame.draw.ellipse(
            screen, (50, 50, 50),
            (WIDTH//2 - orbit, HEIGHT//2 - orbit,
             orbit * 2, orbit * 2), 1
        )

        # Position
        x = WIDTH//2 + math.cos(angle * speed * 0.01) * orbit
        y = HEIGHT//2 + math.sin(angle * speed * 0.01) * orbit

        # Saturn Ring
        if has_ring:
            pygame.draw.ellipse(
                screen, (160, 160, 160),
                (x - radius*2, y - radius//2,
                 radius*4, radius), 2
            )

        pygame.draw.circle(screen, color, (int(x), int(y)), radius)

    # ---------- UI TEXT ----------
    draw_text("Solar System Simulation by Aman Singh", 20, 20)
    draw_text("Python • Pygame • Animation", 20, 48, 16)
    draw_text("By Aman Singh", WIDTH - 200, HEIGHT - 30, 16)

    angle += 1
    pygame.display.flip()

pygame.quit()
