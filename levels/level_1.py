import pygame
import sys


pygame.init()

# Variables para el juego

current_scene = "main_room"
player_sequence = []
correct_sequence = ["clock", "panel"]
discovered_states = []


# Tamaño de la ventana y áreas de juego
WIDTH = 1400
HEIGHT = 800
AUTOMATA_WIDTH = 560
GAME_WIDTH = 840

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Automata Escape")

# Cargar las imagenes de las escenas
room_image = pygame.image.load("assets/level_1/room.png")
room_image = pygame.transform.scale(room_image, (GAME_WIDTH, HEIGHT))

clock_zoom = pygame.image.load("assets/level_1/reloj.png")
clock_zoom = pygame.transform.scale(clock_zoom, (GAME_WIDTH, HEIGHT))

q0_image = pygame.image.load("assets/level_1/q0_encontrado.png")
q0_image = pygame.transform.scale(q0_image, (GAME_WIDTH, HEIGHT))

panel_zoom = pygame.image.load("assets/level_1/panel_zoom.png")
panel_zoom = pygame.transform.scale(panel_zoom, (GAME_WIDTH, HEIGHT))

q1_image = pygame.image.load("assets/level_1/q1_encontrado.png")
q1_image = pygame.transform.scale(q1_image, (GAME_WIDTH, HEIGHT))

palanca_activada = pygame.image.load("assets/level_1/palanca.png")
palanca_activada = pygame.transform.scale(palanca_activada, (GAME_WIDTH, HEIGHT))

room_abierta = pygame.image.load("assets/level_1/room_abierta.png")
room_abierta = pygame.transform.scale(room_abierta, (GAME_WIDTH, HEIGHT))

felicidades = pygame.image.load("assets/level_1/felicidades.png")
felicidades = pygame.transform.scale(felicidades, (GAME_WIDTH, HEIGHT))

# Imagenes de los automatas
tablero_automata_image = pygame.image.load("assets/level_1/automata/tablero_blanco_automata.png")
tablero_automata_image = pygame.transform.scale(tablero_automata_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q0 = pygame.image.load("assets/level_1/automata/tablero_1.png")
automata_q0 = pygame.transform.scale(automata_q0, (AUTOMATA_WIDTH, HEIGHT))

automata_q1 = pygame.image.load("assets/level_1/automata/tablero_2.png")
automata_q1 = pygame.transform.scale(automata_q1, (AUTOMATA_WIDTH, HEIGHT))

automata_q2 = pygame.image.load("assets/level_1/automata/tablero_3.png")
automata_q2 = pygame.transform.scale(automata_q2, (AUTOMATA_WIDTH, HEIGHT))

automata_final = pygame.image.load("assets/level_1/automata/tablero_final.png")
automata_final = pygame.transform.scale(automata_final, (AUTOMATA_WIDTH, HEIGHT))

mal_automata_q0 = pygame.image.load("assets/level_1/automata/mal_tablero_1.png")
mal_automata_q0 = pygame.transform.scale(mal_automata_q0, (AUTOMATA_WIDTH, HEIGHT))

mal_automata_q1 = pygame.image.load("assets/level_1/automata/mal_tablero_2.png")
mal_automata_q1 = pygame.transform.scale(mal_automata_q1, (AUTOMATA_WIDTH, HEIGHT))

# crear zonas interactuables
clock_zone = pygame.Rect(650, 50, 140, 300)  # Zona del reloj en la habitacion principal
q0_zone = pygame.Rect(945, 495, 40, 40) # Zona del estado q0 dentro de reloj
clock_zoom_zone = pygame.Rect(790, 46, 400, 650)  # Zona de zoom del reloj (para detectar clicks fuera del reloj y volver a la escena principal)

panel_zone = pygame.Rect(860, 310, 100, 170) # Zona del panel en la habitacion principal
q1_zone = pygame.Rect(980, 230, 145, 170) # Zona del estado q1 dentro del panel
panel_zoom_zone = pygame.Rect(590, 50, 780, 700)  # Zona de zoom del panel (para detectar clicks fuera del panel y volver a la escena principal)

palanca_zone = pygame.Rect(1170, 525, 30, 110)  # Zona de la palanca en la habitacion principal
q2_zone = pygame.Rect(1185, 665, 30, 40) # Zona del estado q2 (palanca activada)

salida_zone = pygame.Rect(1090, 280, 190, 275) # Zona de la puerta de salida

# Reiniciar nivel
def reset_level():
    global player_sequence
    global discovered_states
    global current_scene

    player_sequence = []
    discovered_states = []
    current_scene = "main_room"

# Ejecutar el nivel
def run_level_1(screen, events):

    global current_scene

    for event in events:
        
        # reconocer click del mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            mouse_x =mouse_pos[0]# para el hover
    
            if mouse_x < AUTOMATA_WIDTH:
                continue # evitar click en el panel del automata
            print(mouse_pos)
            
            if current_scene == "main_room":  
                
                if clock_zone.collidepoint(mouse_pos):
                    current_scene = "clock"
                    
                elif panel_zone.collidepoint(mouse_pos):
                    current_scene = "panel"
                    
                elif palanca_zone.collidepoint(mouse_pos):
                    if correct_sequence == player_sequence:
                        current_scene = "palanca_activada"
                        print("Palanca activada, secuencia completa:", player_sequence)
                    else:
                        print("La palanca no se activa, faltan estados por descubrir")
            
            elif current_scene == "clock":
                if q0_zone.collidepoint(mouse_pos):
                    if "q0" not in discovered_states:
                        discovered_states.append("q0")
                        if "clock" not in player_sequence:    
                            player_sequence.append("clock")
                        
                        print("Estado q0 encontrado")
                #click fuera de q0
                elif clock_zoom_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "main_room"
            
            elif current_scene == "panel":
                if q1_zone.collidepoint(mouse_pos):
                    if "q1" not in discovered_states:
                        discovered_states.append("q1")
                        if "panel" not in player_sequence:    
                            player_sequence.append("panel")
                        
                        print("Estado q1 encontrado")
                #click fuera de q1
                elif panel_zoom_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "main_room"
                    
            elif current_scene == "palanca_activada":
                if q2_zone.collidepoint(mouse_pos):
                    if "q2" not in discovered_states:
                        discovered_states.append("q2")
                        if "palanca" not in player_sequence:    
                            player_sequence.append("palanca")
                        
                        print("Estado q2 encontrado")
                        current_scene = "room_abierta"
                else:
                    pass
            
            elif current_scene == "room_abierta":
                if salida_zone.collidepoint(mouse_pos):
                    if "qf" not in discovered_states:
                        discovered_states.append("qf")
                        if "final" not in player_sequence:    
                            player_sequence.append("final")
                        
                        print("Estado qf encontrado")
                    print("¡Felicidades, has escapado del cuarto!")
                    current_scene = "felicidades"
                else:
                    pass
                
            elif current_scene == "felicidades":
                reset_level() # Reiniciar el nivel después de ganar
                return "menu" # Volver al menu principal después de ganar
                    
        # reconocer teclado 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_level()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                reset_level()
                return "menu"
    
    
    # Dibujar Fondo y escenas
    
    screen.fill((0, 0, 0))
    
    # Pantalla del automata
    pygame.draw.rect(screen, (25, 25, 25), (0, 0, AUTOMATA_WIDTH, HEIGHT))

    # Escenas
    
    mouse_pos = pygame.mouse.get_pos()
    hovering = False
    
    # escena main
    if current_scene == "main_room":
        if clock_zone.collidepoint(mouse_pos):
            hovering = True
        elif panel_zone.collidepoint(mouse_pos):
            hovering = True
        elif palanca_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(room_image, (AUTOMATA_WIDTH, 0))

    # escena del reloj
    elif current_scene == "clock":

        if q0_zone.collidepoint(mouse_pos):
            hovering = True
        elif clock_zoom_zone.collidepoint(mouse_pos):
            hovering = True

        if "q0" in discovered_states:
            screen.blit(q0_image, (AUTOMATA_WIDTH, 0))
        else:
            screen.blit(clock_zoom, (AUTOMATA_WIDTH, 0))
    
    # escena del panel
    elif current_scene == "panel":
        if q1_zone.collidepoint(mouse_pos):
            hovering = True
        elif panel_zoom_zone.collidepoint(mouse_pos):
            hovering = True
        
        if "q1" in discovered_states:
            screen.blit(q1_image, (AUTOMATA_WIDTH, 0))
        else:
            screen.blit(panel_zoom, (AUTOMATA_WIDTH, 0))
            
    # escena palanca activada
    elif current_scene == "palanca_activada":
        
        if q2_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(palanca_activada, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "room_abierta":
        if salida_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(room_abierta, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "felicidades":
        screen.blit(felicidades, (AUTOMATA_WIDTH, 0))
        screen.blit(automata_final, (0, 0))
    
    elif current_scene == "felicidades":
        return "menu" # Volver al menu principal después de ganar
        
        
    # Dibujo del Automata (si se ha descubierto algún estado)
    if len(player_sequence) == 0:
        screen.blit(tablero_automata_image, (0, 0))
        
    if len(player_sequence) == 1 and player_sequence[0] == "clock":
        screen.blit(automata_q0, (0, 0))
        
    if len(player_sequence) == 2 and player_sequence[1] == "panel":
        screen.blit(automata_q1, (0, 0))
        
    if len(player_sequence) == 3 and player_sequence[2] == "palanca":
        screen.blit(automata_q2, (0, 0))
        
    if len(player_sequence) == 4:
        screen.blit(automata_final, (0, 0))
        
    if len(player_sequence) == 1 and player_sequence[0] == "panel":
        screen.blit(mal_automata_q0, (0, 0))
    
    if len(player_sequence) == 2 and player_sequence[1] == "clock":
        screen.blit(mal_automata_q1, (0, 0))
    
    
        
    # Cursor
    if hovering:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW) 
        
        
    # Actualizar Pantalla
    pygame.display.flip()
