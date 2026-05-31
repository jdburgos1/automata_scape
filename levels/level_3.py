import pygame
import sys

pygame.init()
# -----------------------------------------------------
# -------------- Variables para el juego --------------
# -----------------------------------------------------

current_scene = "mainRoom_image"
player_sequence = []
discovered_states = []

pila = []

max_push = 3
min_push_to_win = 3
push_count = 0
reactor_estable = False
target_sequence = ["R", "R", "R", "A", "A", "A"]

# -------------------------------------------------------------------
# -------------- Tamaño de la ventana y áreas de juego --------------
# -------------------------------------------------------------------

WIDTH = 1400
HEIGHT = 800
AUTOMATA_WIDTH = 560
GAME_WIDTH = 840
PILA_WIDTH = 100
PILA_HEIGHT = 100

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Automata Escape")

# ----------------------------------------------------------------
# -------------- Cargar las imagenes de las escenas --------------
# ----------------------------------------------------------------

# ------------------------------- Sala Principal -------------------------------
mainRoom_image = pygame.image.load("assets/level_3/salaPrincipal/reactorAzul.png").convert_alpha()
mainRoom_image = pygame.transform.scale(mainRoom_image, (GAME_WIDTH, HEIGHT))

reactorMorado_image = pygame.image.load("assets/level_3/salaPrincipal/reactorMorado.png").convert_alpha()
reactorMorado_image = pygame.transform.scale(reactorMorado_image, (GAME_WIDTH, HEIGHT))

reactorZoom_image = pygame.image.load("assets/level_3/salaPrincipal/reactorZoom.png").convert_alpha()
reactorZoom_image = pygame.transform.scale(reactorZoom_image, (GAME_WIDTH, HEIGHT)) 

tableroZoom_image = pygame.image.load("assets/level_3/salaPrincipal/tableroZoom.png").convert_alpha()
tableroZoom_image = pygame.transform.scale(tableroZoom_image, (GAME_WIDTH, HEIGHT))

puertaAbierta_image = pygame.image.load("assets/level_3/salaPrincipal/puertaAbierta.png").convert_alpha()
puertaAbierta_image = pygame.transform.scale(puertaAbierta_image, (GAME_WIDTH, HEIGHT))

felicitaciones_image = pygame.image.load("assets/level_3/salaPrincipal/felicitaciones.png").convert_alpha()
felicitaciones_image = pygame.transform.scale(felicitaciones_image, (GAME_WIDTH, HEIGHT))

explosion_image = pygame.image.load("assets/level_3/salaPrincipal/explosion.png").convert_alpha()
explosion_image = pygame.transform.scale(explosion_image, (GAME_WIDTH, HEIGHT))

gameOver_image = pygame.image.load("assets/menu/gameOver.png")
gameOver_image = pygame.transform.scale(gameOver_image, (WIDTH, HEIGHT))


# -------------------------------------------------------
# -------------- Imagenes de los automatas --------------
# -------------------------------------------------------

automata_q0_image = pygame.image.load("assets/level_3/automata/automata_q0.png")
automata_q0_image = pygame.transform.scale(automata_q0_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q1_image = pygame.image.load("assets/level_3/automata/automata_q1.png")
automata_q1_image = pygame.transform.scale(automata_q1_image, (AUTOMATA_WIDTH, HEIGHT)) 

automata_q2_image = pygame.image.load("assets/level_3/automata/automata_q2.png")
automata_q2_image = pygame.transform.scale(automata_q2_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q3_1_image = pygame.image.load("assets/level_3/automata/automata_q3_1.png")
automata_q3_1_image = pygame.transform.scale(automata_q3_1_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q3_2_image = pygame.image.load("assets/level_3/automata/automata_q3_2.png")
automata_q3_2_image = pygame.transform.scale(automata_q3_2_image, (AUTOMATA_WIDTH, HEIGHT))

automataCompleto_image = pygame.image.load("assets/level_3/automata/automataCompleto.png")
automataCompleto_image = pygame.transform.scale(automataCompleto_image, (AUTOMATA_WIDTH, HEIGHT))


# -------------------------------------------------------
# ----------------- Imagenes de la PILA -----------------
# -------------------------------------------------------



# -------------------------------------------------------
# -------------- crear zonas interactuables -------------
# -------------------------------------------------------

tablero_zone = pygame.Rect(990, 135, 200, 240)
reactor_zone = pygame.Rect(890, 330, 110, 260)
valvulaAzul_zone = pygame.Rect(1020, 420, 100, 40)
valvulaRoja_zone = pygame.Rect(1130, 420, 110, 40)
puerta_zone = pygame.Rect(1240, 150, 120, 420)

tableroZoom_zone = pygame.Rect(610, 50, 740, 680)
reactorZoom_zone = pygame.Rect(790, 140, 360, 600)

reintentar_zone = pygame.Rect(560, 355, 880, 80)
backMenu_zone = pygame.Rect(560, 460, 880, 80)

# ---------------------------------------------
# -------------- Reiniciar nivel --------------
# ---------------------------------------------
def reset_level():
    global player_sequence, discovered_states, pila
    global push_count, reactor_estable, current_scene

    player_sequence = []
    discovered_states = []
    pila = []

    push_count = 0
    reactor_estable = False
    current_scene = "mainRoom_image"
    
    
# -------------------------------------------------------
# ------------------ imprimir automata ------------------
# -------------------------------------------------------
def dibujar_automata_actual():
    secuencia = "".join(player_sequence)

    if secuencia == "":
        screen.blit(automata_q0_image, (0, 0))

    elif secuencia == "R":
        screen.blit(automata_q1_image, (0, 0))

    elif secuencia == "RR":
        screen.blit(automata_q2_image, (0, 0))

    elif secuencia == "RRR":
        screen.blit(automata_q3_1_image, (0, 0))

    elif secuencia == "RRRA":
        screen.blit(automata_q3_2_image, (0, 0))

    elif secuencia == "RRRAA":
        screen.blit(automata_q3_2_image, (0, 0))

    elif secuencia == "RRRAAA":
        screen.blit(automataCompleto_image, (0, 0))

    else:
        # Si algo sale raro, al menos muestra q0 o el último seguro
        screen.blit(automata_q0_image, (0, 0))
    
        
        
# -------------------------------------------------------
# -------------- Funcionamiento de la PILA --------------
# -------------------------------------------------------

def registrar_estado(estado):
    if estado not in discovered_states:
        discovered_states.append(estado)
        
def reiniciar_intento_con_roja():
    global player_sequence, pila, push_count, current_state

    # La R que acaba de presionar el usuario se toma como inicio de un nuevo intento
    player_sequence = ["R"]
    pila = ["R"]
    push_count = 1

    current_state = "q1"

    discovered_states.clear()
    registrar_estado("q0")
    registrar_estado("q1")

    print("Se reinició el intento con una nueva R")
    print("Secuencia:", player_sequence)
    print("Pila:", pila)
    print("Estado actual:", current_state)

def validar_secuencia():
    """
    La única respuesta válida es RRRAAA.
    R = valvula roja
    A = valvula azul
    """

    # Si el jugador hizo más movimientos que la respuesta correcta, pierde
    if len(player_sequence) > len(target_sequence):
        return "game_over"

    # Validar que lo que lleva sea exactamente el prefijo correcto de RRRAAA
    for i in range(len(player_sequence)):
        if player_sequence[i] != target_sequence[i]:
            return "game_over"

    # Si completó exactamente RRRAAA, gana
    if player_sequence == target_sequence:
        return "win"

    # Si todavía va bien, continúa
    return "continue"


def usar_valvula_roja():
    global push_count, current_state, current_scene

    posicion_actual = len(player_sequence)

    # Si en esta posición NO correspondía una R,
    # esa R reinicia el intento.
    #
    # Ejemplo:
    # RRRAA + R  =>  R
    if posicion_actual >= len(target_sequence) or target_sequence[posicion_actual] != "R":
        reiniciar_intento_con_roja()
        return "restart_with_R"

    # Si la R sí correspondía, se registra normal
    pila.append("R")
    player_sequence.append("R")
    push_count += 1

    resultado = validar_secuencia()

    if resultado == "game_over":
        print("Secuencia incorrecta, pero se reinicia con R")
        reiniciar_intento_con_roja()
        return "restart_with_R"

    # Estado según la secuencia actual
    if player_sequence == ["R"]:
        current_state = "q1"

    elif player_sequence == ["R", "R"]:
        current_state = "q2"

    elif player_sequence == ["R", "R", "R"]:
        current_state = "q3_1"

    registrar_estado(current_state)

    print("Secuencia:", player_sequence)
    print("Pila:", pila)
    print("Estado actual:", current_state)

    return None


def usar_valvula_azul():
    global reactor_estable, current_scene, current_state

    # Si intenta cerrar sin haber abierto, primero va a explosión
    if len(pila) == 0:
        print("Error: intentó cerrar sin abrir")
        current_scene = "explosion_image"
        return "explosion"

    posicion_actual = len(player_sequence)

    # Si en esta posición no correspondía una A, pierde.
    # Ejemplo:
    # R + A  => incorrecto, porque después de R debía venir otra R.
    if posicion_actual >= len(target_sequence) or target_sequence[posicion_actual] != "A":
        print("Secuencia incorrecta. La única válida es RRRAAA")
        return "game_over"

    # Si la A sí correspondía, hace pop normal
    pila.pop()
    player_sequence.append("A")

    resultado = validar_secuencia()

    if resultado == "game_over":
        print("Secuencia incorrecta. La única válida es RRRAAA")
        return "game_over"

    # Estados visuales según tu diseño
    if player_sequence == ["R", "R", "R", "A"]:
        current_state = "q3_2"

    elif player_sequence == ["R", "R", "R", "A", "A"]:
        current_state = "q3_2"

    elif player_sequence == ["R", "R", "R", "A", "A", "A"]:
        current_state = "qf"

    registrar_estado(current_state)

    if resultado == "win":
        reactor_estable = True
        current_scene = "reactorMorado_image"

        print("Respuesta correcta: RRRAAA")
        print("Reactor estable - Autómata aceptado")
        return "win"

    print("Secuencia:", player_sequence)
    print("Pila:", pila)
    print("Estado actual:", current_state)

    return None


def dibujar_pila_visual():
    # Coordenadas base de la pila
    pila_x = 120
    pila_y_base = 740

    celda_ancho = 96
    celda_alto = 36

    # Como máximo tu pila tendrá 3 elementos
    max_celdas = 3

    # Colores
    color_borde = (255, 255, 255)
    color_fondo = (30, 30, 45)
    color_celda = (65, 105, 225)
    color_texto = (30, 30, 45)
    color_titulo = (30, 30, 45)

    # Fuente
    font_pila_titulo = pygame.font.SysFont("arial", 22, bold=True)
    font_pila_texto = pygame.font.SysFont("arial", 24, bold=True)
    font_pila_info = pygame.font.SysFont("arial", 18)

    # Título
    titulo = font_pila_titulo.render("PILA", True, color_titulo)
    screen.blit(titulo, (pila_x + 22, pila_y_base - 155))

    # Marco exterior de la pila
    pygame.draw.rect(
        screen,
        color_borde,
        (pila_x - 4, pila_y_base - max_celdas * celda_alto - 4, celda_ancho + 8, max_celdas * celda_alto + 8),
        2,
        border_radius=8
    )

    # Fondo interno
    pygame.draw.rect(
        screen,
        color_fondo,
        (pila_x, pila_y_base - max_celdas * celda_alto, celda_ancho, max_celdas * celda_alto),
        border_radius=6
    )

    # Dibujar celdas vacías
    for i in range(max_celdas):
        y = pila_y_base - (i + 1) * celda_alto

        pygame.draw.rect(
            screen,
            (55, 55, 70),
            (pila_x, y, celda_ancho, celda_alto),
            1,
            border_radius=4
        )

    # Dibujar elementos reales de la pila
    for i, simbolo in enumerate(pila):
        y = pila_y_base - (i + 1) * celda_alto

        pygame.draw.rect(
            screen,
            color_celda,
            (pila_x + 3, y + 3, celda_ancho - 6, celda_alto - 6),
            border_radius=6
        )

        texto = font_pila_texto.render(simbolo, True, color_texto)
        texto_rect = texto.get_rect(center=(pila_x + celda_ancho // 2, y + celda_alto // 2))
        screen.blit(texto, texto_rect)

    # Línea de base
    pygame.draw.line(
        screen,
        color_borde,
        (pila_x - 10, pila_y_base + 4),
        (pila_x + celda_ancho + 10, pila_y_base + 4),
        3
    )

    # Mostrar secuencia actual
    secuencia = "".join(player_sequence) if player_sequence else "vacía"
    texto_sec = font_pila_info.render(f"Entrada: {secuencia}", True, color_texto)
    screen.blit(texto_sec, (pila_x - 18, pila_y_base + 14))

# -----------------------------------------------
# -------------- Ejecutar el nivel --------------
# ----------------------------------------------

def run_level_3(screen, events):

    global current_scene

    for event in events:
        
        # -------------- reconocer click del mouse --------------
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            mouse_x =mouse_pos[0] # para el hover

            if mouse_x < AUTOMATA_WIDTH:
                continue # evitar click en el panel del automata
            print(mouse_pos)
            
            # ------------------ click en la sala principal ------------------
            if current_scene == "mainRoom_image":

                if tablero_zone.collidepoint(mouse_pos):
                    current_scene = "tableroZoom_image"

                elif reactor_zone.collidepoint(mouse_pos):
                    current_scene = "reactorZoom_image"

                elif valvulaRoja_zone.collidepoint(mouse_pos):
                    usar_valvula_roja()

                elif valvulaAzul_zone.collidepoint(mouse_pos):
                    resultado = usar_valvula_azul()
                    if resultado == "game_over":
                        current_scene = "explosion_image"

                elif puerta_zone.collidepoint(mouse_pos):
                    print("La puerta sigue bloqueada")
                    
            elif current_scene == "explosion_image":
                current_scene = "gameOver_image"


            elif current_scene == "reactorMorado_image":
                if reactor_zone.collidepoint(mouse_pos):
                    current_scene = "puertaAbierta_image"


            elif current_scene == "puertaAbierta_image":
                if puerta_zone.collidepoint(mouse_pos):
                    current_scene = "felicitaciones_image"
            
            elif current_scene == "tableroZoom_image":
                if tableroZoom_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "mainRoom_image"
                    
            elif current_scene == "reactorZoom_image":
                if reactorZoom_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "mainRoom_image"
                    
            elif current_scene == "gameOver_image":
                if reintentar_zone.collidepoint(mouse_pos):
                    reset_level()
                elif backMenu_zone.collidepoint(mouse_pos):
                    reset_level()
                    return "menu"
            
            elif current_scene == "felicitaciones_image":
                reset_level()
                return "menu" 
                
                
                    
                    
         # -------------- reconocer teclado --------------
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                reset_level()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_m:
                reset_level()
                return "menu"
            
    # -------------------- Dibujar Fondo  --------------------
    screen.fill((0, 0, 0))
    
    # -------------- Pantalla del automata --------------
    dibujar_automata_actual()
    
    dibujar_pila_visual()
    
    
    mouse_pos = pygame.mouse.get_pos()
    hovering = False
    
    # ------------------------------------------------------------
    # ---------------- Dibujar las escenas juego -----------------
    # ------------------------------------------------------------
    
    # ----------------- escena main -----------------
    if current_scene == "mainRoom_image":
        if tablero_zone.collidepoint(mouse_pos):
            hovering = True
            
        if reactor_zone.collidepoint(mouse_pos):
            hovering = True
        
        if puerta_zone.collidepoint(mouse_pos):
            hovering = True
        
        if valvulaAzul_zone.collidepoint(mouse_pos):
            hovering = True
            
        if valvulaRoja_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "reactorZoom_image":
        screen.blit(reactorZoom_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "tableroZoom_image":
        screen.blit(tableroZoom_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "explosion_image":
        screen.blit(explosion_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "reactorMorado_image":
        if reactor_zone.collidepoint(mouse_pos):
            hovering = True
        elif puerta_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(reactorMorado_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "puertaAbierta_image":
        if puerta_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(puertaAbierta_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "felicitaciones_image":
        screen.blit(felicitaciones_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "gameOver_image":
        if reintentar_zone.collidepoint(mouse_pos):
            hovering = True
        if backMenu_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(gameOver_image, (0, 0))

     
    # -----------------------------------------------
    # ------------------- Cursor --------------------
    # -----------------------------------------------
    if hovering:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
    else:
        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW) 
        
        
    # ------------------------------------------------------------
    # ------------------- Actualizar Pantalla --------------------
    # ------------------------------------------------------------
    pygame.display.flip()
    
    
    
    
    
    
    
    
    
    