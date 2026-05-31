import pygame
import sys

from levels.level_2 import run_level_2
from levels.level_3 import run_level_3
from menu.menu import run_menu
from levels.level_1 import run_level_1

pygame.init()

WIDTH = 1400
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Automata Escape")

clock = pygame.time.Clock()

# =========================
# ESTADO GENERAL
# =========================

current_game_state = "menu"

# =========================
# LOOP PRINCIPAL
# =========================

running = True

while running:

    events = pygame.event.get()
    # EVENTOS GENERALES
    for event in events:

        if event.type == pygame.QUIT:
            running = False

    # =========================
    # MENU  
    # =========================
    if current_game_state == "menu":
        new_state = run_menu(screen, events)
        if new_state is not None:
            current_game_state = new_state

    # =========================
    # EJECUTAR NIVEL
    # =========================

    elif current_game_state == "level_1":

        new_state = run_level_1(screen, events)
        
        if new_state is not None:
            current_game_state = new_state
            
    elif current_game_state == "level_2":

        new_state = run_level_2(screen, events)
        
        if new_state is not None:
            current_game_state = new_state
    
    elif current_game_state == "level_3":

        new_state = run_level_3(screen, events)
        
        if new_state is not None:
            current_game_state = new_state
        
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()



# RECTIFICAR EL AUTOMATA PORQUE LA LLAVE ROJA LO MATA, ADEMAS  REVISAR LAS SECUENCIAS PARA LA GENERACION DEL AUTOMATA