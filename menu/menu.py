import pygame
import sys

pygame.init()

# =========================
# IMAGEN MENU
# =========================

current_scene = "menu_background"

# Tamaño de la ventana y áreas de juego
WIDTH = 1400
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Automata Escape")


# Cargar las imagenes de las escenas
menu_background = pygame.image.load("assets/menu/menu_inicial.png")
menu_background = pygame.transform.scale(menu_background,(WIDTH, HEIGHT))

menu_niveles = pygame.image.load("assets/menu/menu_niveles.png")
menu_niveles = pygame.transform.scale(menu_niveles,(WIDTH, HEIGHT))

creditos_image = pygame.image.load("assets/menu/creditos.png")
creditos_image = pygame.transform.scale(creditos_image,(WIDTH, HEIGHT))

# Crear zonas interactivas para los botones
jugar_zone = pygame.Rect(580, 290, 240, 60)
salir_zone = pygame.Rect(580, 380, 240, 60)

nivel1_zone = pygame.Rect(580, 290, 240, 60)
nivel2_zone = pygame.Rect(580, 380, 240, 60)
nivel3_zone = pygame.Rect(580, 470, 240, 60)

creditos_zone = pygame.Rect(580, 560, 240, 60)


# ejecutar el MENU
def run_menu(screen, events):

    global current_scene

    # EVENTOS
    for event in events:
        
        # Reconocer click del mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            mouse_x =mouse_pos[0] # para el hover
            
            print(mouse_pos)

            # INICIAR
            if current_scene == "menu_background": 
                
                if jugar_zone.collidepoint(mouse_pos):
                    current_scene = "menu_niveles"
                
                # SALIR
                elif salir_zone.collidepoint(mouse_pos):
                    pygame.quit()
                    exit()
                    
            elif current_scene == "menu_niveles":
                if nivel1_zone.collidepoint(mouse_pos):
                    return "level_1"
                
                elif nivel2_zone.collidepoint(mouse_pos):
                    return "level_2"  
                
                elif nivel3_zone.collidepoint(mouse_pos):
                    return "level_3"
                
                elif creditos_zone.collidepoint(mouse_pos):
                    current_scene = "creditos_image"
                    
            elif current_scene == "creditos_image":
                current_scene = "menu_niveles"


    # =====================
    # DIBUJAR FONDO
    # =====================
    
    screen.fill((0, 0, 0))
    
    mouse_pos = pygame.mouse.get_pos()
    hovering = False

    # Escena 
    if current_scene == "menu_background":
        if jugar_zone.collidepoint(mouse_pos):
            hovering = True
        elif salir_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(menu_background, (0, 0))
        
        
    elif current_scene == "menu_niveles":
        if nivel1_zone.collidepoint(mouse_pos):
            hovering = True
        elif nivel2_zone.collidepoint(mouse_pos):
            hovering = True
        elif nivel3_zone.collidepoint(mouse_pos):
            hovering = True
        if creditos_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(menu_niveles, (0, 0))
        
    elif current_scene == "creditos_image":
        screen.blit(creditos_image, (0, 0))

    # Cursor
    if hovering:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW) 
        
        
    # Actualizar Pantalla
    #pygame.display.flip()
  

