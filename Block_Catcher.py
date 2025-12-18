# Import pygame și random pentru funcționalitățile jocului
import pygame
import random

# Definirea unor culori în format RGB
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (160, 32, 240)
ORANGE = (255, 165, 0)

# Listă de culori posibile pentru blocurile normale
BLOCK_COLORS = [BLACK, GREEN, BLUE, YELLOW, PURPLE, ORANGE]

# Definirea clasei Block (bloc ce cade)
class Block(pygame.sprite.Sprite):
    def __init__(self, color, width, height, block_type="normal"):
        super().__init__()  # Inițializează clasa Sprite
        self.image = pygame.Surface([width, height])  # Creează dreptunghiul blocului
        self.image.fill(color)  # Umple blocul cu culoarea dată
        self.rect = self.image.get_rect()  # Obține limitele dreptunghiului
        self.type = block_type  # Tipul blocului: normal, bonus, bad

        # Setează poziția inițială aleatorie deasupra ecranului
        self.rect.y = random.randrange(-300, -20)
        self.rect.x = random.randrange(0, screen_width)

    # Resetare poziție când blocul cade sub ecran
    def reset_pos(self):
        self.rect.y = random.randrange(-300, -20)  # Se pune din nou deasupra ecranului
        self.rect.x = random.randrange(0, screen_width)  # Poziție orizontală aleatorie

    # Actualizare poziție (mișcarea în jos)
    def update(self):
        self.rect.y += random.randint(1, 3)  # Blocul cade cu viteză random

        # Dacă depășește marginea de jos a ecranului
        if self.rect.y > screen_height:
            self.reset_pos()  # Se resetează deasupra
            global lives  # Folosește variabila globală lives
            if self.type == "normal":  # Numai blocul normal scade vieți dacă e ratat
                lives -= 1

# Clasa Player, moștenește Block dar are comportament diferit
class Player(Block):
    def update(self):
        pos = pygame.mouse.get_pos()  # Preia poziția mouse-ului
        self.rect.x = pos[0]  # Player-ul urmează coordonata X a mouse-ului
        self.rect.y = pos[1]  # Player-ul urmează coordonata Y a mouse-ului

# Inițializarea modulului Pygame
pygame.init()

# Dimensiunile ecranului
screen_width = 700
screen_height = 400

# Crearea ferestrei jocului
screen = pygame.display.set_mode([screen_width, screen_height])

# Titlul ferestrei
pygame.display.set_caption("Catch the Blocks (Start Above Screen)")

# Grupuri de sprite-uri
block_list = pygame.sprite.Group()  # Doar blocurile
all_sprites_list = pygame.sprite.Group()  # Toate sprite-urile

# Crearea blocurilor normale
for i in range(8):
    color = random.choice(BLOCK_COLORS)  # Culoare aleatorie
    size = random.randint(15, 25)  # Dimensiune aleatorie
    block = Block(color, size, size)  # Creează bloc normal
    block_list.add(block)  # Adaugă în grupul de blocuri
    all_sprites_list.add(block)  # Adaugă în toate sprite-urile

# Crearea blocurilor bonus (verzi)
for i in range(2):
    block = Block(GREEN, 25, 25, block_type="bonus")  # Culoare verde, tip bonus
    block_list.add(block)
    all_sprites_list.add(block)

# Crearea blocurilor rele (roșii)
for i in range(1):
    block = Block(RED, 25, 25, block_type="bad")  # Culoare roșie, tip bad
    block_list.add(block)
    all_sprites_list.add(block)

# Crearea jucătorului (player)
player = Player(BLUE, 30, 20)  # Culoare albastră
all_sprites_list.add(player)

# Variabile de joc
done = False  # Controlează bucla principală
clock = pygame.time.Clock()  # Controlează viteza jocului
score = 0  # Scorul inițial
lives = 50  # Numărul inițial de vieți
font = pygame.font.SysFont('Arial', 25)  # Font pentru text

# Bucla principală a jocului
while not done:
    for event in pygame.event.get():  # Verifică evenimentele
        if event.type == pygame.QUIT:  # Dacă se apasă pe X (închidere)
            done = True

    # Dacă jucătorul nu mai are vieți
    if lives <= 0:
        screen.fill(WHITE)  # Curăță ecranul
        text = font.render("GAME OVER! Final Score: " + str(score), True, RED)
        screen.blit(text, [screen_width / 2 - 150, screen_height / 2 - 20])  # Afișează textul
        pygame.display.flip()  # Actualizează ecranul
        pygame.time.wait(3000)  # Așteaptă 3 secunde
        done = True  # Oprește jocul
        continue  # Salt înainte

    all_sprites_list.update()  # Actualizează toate sprite-urile

    # Verifică coliziunea între player și blocuri
    blocks_hit_list = pygame.sprite.spritecollide(player, block_list, False)

    # Pentru fiecare bloc lovit
    for block in blocks_hit_list:
        if block.type == "bonus":  # Bloc bonus
            score += 5
        elif block.type == "bad":  # Bloc rău
            score -= 3
            lives -= 2
        else:  # Bloc normal
            score += 1

        block.reset_pos()  # Resetează blocul deasupra ecranului

    screen.fill(WHITE)  # Curăță ecranul

    all_sprites_list.draw(screen)  # Desenează toate sprite-urile

    # Afișează scorul
    score_text = font.render("Score: " + str(score), True, BLUE)
    # Afișează viețile
    lives_text = font.render("Lives: " + str(lives), True, RED)
    screen.blit(score_text, [10, 10])  # Poziția scorului
    screen.blit(lives_text, [10, 40])  # Poziția vieților

    clock.tick(60)  # Limitează jocul la 60 FPS
    pygame.display.flip()  # Actualizează ecranul

# Închide Pygame la final
pygame.quit()
