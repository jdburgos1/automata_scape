import pygame
import sys

pygame.init()
# -----------------------------------------------------
# -------------- Variables para el juego --------------
# -----------------------------------------------------

current_scene = "mainRoom_image"
player_sequence = []
correct_sequence = ["llaveAzul", "llaveRoja"]
discovered_states = []
interruptoresOrden = ["rojo", "azul", "verde"]
interruptoresUsuario = []



# -------------------------------------------------------------------
# -------------- Tamaño de la ventana y áreas de juego --------------
# -------------------------------------------------------------------

WIDTH = 1400
HEIGHT = 800
AUTOMATA_WIDTH = 560
GAME_WIDTH = 840

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Automata Escape")

# ----------------------------------------------------------------
# -------------- Cargar las imagenes de las escenas --------------
# ----------------------------------------------------------------

# ------------------------------- Sala Principal -------------------------------
mainRoom_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_escena1.png")
mainRoom_image = pygame.transform.scale(mainRoom_image, (GAME_WIDTH, HEIGHT))

mainRoom_sobreConTarjeta_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_sobreConTarjeta.png")
mainRoom_sobreConTarjeta_image = pygame.transform.scale(mainRoom_sobreConTarjeta_image, (GAME_WIDTH, HEIGHT))

mainRoom_sobreSinTarjeta_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_sobreSinTarjeta.png")
mainRoom_sobreSinTarjeta_image = pygame.transform.scale(mainRoom_sobreSinTarjeta_image, (GAME_WIDTH, HEIGHT))

mainRoom_2Llaves_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_dosLlaves.png")
mainRoom_2Llaves_image = pygame.transform.scale(mainRoom_2Llaves_image, (GAME_WIDTH, HEIGHT))

mainRoom_cofreAbierto_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_cofreAbierto.png")
mainRoom_cofreAbierto_image = pygame.transform.scale(mainRoom_cofreAbierto_image, (GAME_WIDTH, HEIGHT))

mainRoom_puertaFinal_image = pygame.image.load("assets/level_2/mainRoom/mainRoom_puertaFinal.png")
mainRoom_puertaFinal_image = pygame.transform.scale(mainRoom_puertaFinal_image, (GAME_WIDTH, HEIGHT))

felicidades_image = pygame.image.load("assets/level_2/mainRoom/felicidades.png")
felicidades_image = pygame.transform.scale(felicidades_image, (GAME_WIDTH, HEIGHT))


# ------------------------------- Sala 1 -------------------------------

sala1_escena1_image = pygame.image.load("assets/level_2/sala1/sala1_escena1.png")
sala1_escena1_image = pygame.transform.scale(sala1_escena1_image, (GAME_WIDTH, HEIGHT))

sala1_escena2_image = pygame.image.load("assets/level_2/sala1/sala1_escena2.png")
sala1_escena2_image = pygame.transform.scale(sala1_escena2_image, (GAME_WIDTH, HEIGHT))

sala1_escena3_image = pygame.image.load("assets/level_2/sala1/sala1_escena3.png")
sala1_escena3_image = pygame.transform.scale(sala1_escena3_image, (GAME_WIDTH, HEIGHT))

sala1_llave_image = pygame.image.load("assets/level_2/sala1/sala1_llave.png")
sala1_llave_image = pygame.transform.scale(sala1_llave_image, (GAME_WIDTH, HEIGHT))

sala1_veneno_image = pygame.image.load("assets/level_2/sala1/sala1_veneno.png")
sala1_veneno_image = pygame.transform.scale(sala1_veneno_image, (GAME_WIDTH, HEIGHT))

gameOver_image = pygame.image.load("assets/menu/gameOver.png")
gameOver_image = pygame.transform.scale(gameOver_image, (WIDTH, HEIGHT))

sala1_final_image = pygame.image.load("assets/level_2/sala1/sala1_final.png")
sala1_final_image = pygame.transform.scale(sala1_final_image, (GAME_WIDTH, HEIGHT))

# ------------------------------- Sala 2 -------------------------------

sala2_principal_image = pygame.image.load("assets/level_2/sala2/sala2_principal.png")
sala2_principal_image = pygame.transform.scale(sala2_principal_image, (GAME_WIDTH, HEIGHT))


        # ------------ 1 interruptor ----------------
sala2_azul_image = pygame.image.load("assets/level_2/sala2/sala2_azul.png")
sala2_azul_image = pygame.transform.scale(sala2_azul_image, (GAME_WIDTH, HEIGHT))

sala2_rojo_image = pygame.image.load("assets/level_2/sala2/sala2_rojo.png")
sala2_rojo_image = pygame.transform.scale(sala2_rojo_image, (GAME_WIDTH, HEIGHT))

sala2_verde_image = pygame.image.load("assets/level_2/sala2/sala2_verde.png")
sala2_verde_image = pygame.transform.scale(sala2_verde_image, (GAME_WIDTH, HEIGHT))

        # ------------ 2 interruptores ----------------
sala2_rojoAzul_image = pygame.image.load("assets/level_2/sala2/sala2_rojo_azul.png")
sala2_rojoAzul_image = pygame.transform.scale(sala2_rojoAzul_image, (GAME_WIDTH, HEIGHT))

sala2_rojoVerde_image = pygame.image.load("assets/level_2/sala2/sala2_rojo_verde.png")
sala2_rojoVerde_image = pygame.transform.scale(sala2_rojoVerde_image, (GAME_WIDTH, HEIGHT))

sala2_verdeAzul_image = pygame.image.load("assets/level_2/sala2/sala2_verde_azul.png")
sala2_verdeAzul_image = pygame.transform.scale(sala2_verdeAzul_image, (GAME_WIDTH, HEIGHT))

        # ------------ todos los interruptores ----------------
sala2_todosMal_image = pygame.image.load("assets/level_2/sala2/sala2_todos_mal.png")
sala2_todosMal_image = pygame.transform.scale(sala2_todosMal_image, (GAME_WIDTH, HEIGHT))

sala2_todosBien_image = pygame.image.load("assets/level_2/sala2/sala2_todos_bien.png")
sala2_todosBien_image = pygame.transform.scale(sala2_todosBien_image, (GAME_WIDTH, HEIGHT))

sala2_final_image = pygame.image.load("assets/level_2/sala2/sala2_ultima.png")
sala2_final_image = pygame.transform.scale(sala2_final_image, (GAME_WIDTH, HEIGHT))



# -------------------------------------------------------
# -------------- Imagenes de los automatas --------------
# -------------------------------------------------------

tablero_automata_image = pygame.image.load("assets/level_1/automata/tablero_blanco_automata.png")
tablero_automata_image = pygame.transform.scale(tablero_automata_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q0_image = pygame.image.load("assets/level_2/automata/automata_q0.png")
automata_q0_image = pygame.transform.scale(automata_q0_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q1_image = pygame.image.load("assets/level_2/automata/automata_q1.png")
automata_q1_image = pygame.transform.scale(automata_q1_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q2_image = pygame.image.load("assets/level_2/automata/automata_q2.jpg")
automata_q2_image = pygame.transform.scale(automata_q2_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q3_image = pygame.image.load("assets/level_2/automata/automata_q3.png")
automata_q3_image = pygame.transform.scale(automata_q3_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q4_image = pygame.image.load("assets/level_2/automata/automata_q4.png")
automata_q4_image = pygame.transform.scale(automata_q4_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q5_image = pygame.image.load("assets/level_2/automata/automata_q5.jpg")
automata_q5_image = pygame.transform.scale(automata_q5_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q6_image = pygame.image.load("assets/level_2/automata/automata_q6.png")
automata_q6_image = pygame.transform.scale(automata_q6_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q7_image = pygame.image.load("assets/level_2/automata/automata_q7.png")
automata_q7_image = pygame.transform.scale(automata_q7_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q42_image = pygame.image.load("assets/level_2/automata/automata_q42.png")
automata_q42_image = pygame.transform.scale(automata_q42_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q45_image = pygame.image.load("assets/level_2/automata/automata_q45.png")
automata_q45_image = pygame.transform.scale(automata_q45_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q51_image = pygame.image.load("assets/level_2/automata/automata_q51.jpg")
automata_q51_image = pygame.transform.scale(automata_q51_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q53_image = pygame.image.load("assets/level_2/automata/automata_q53.jpg")
automata_q53_image = pygame.transform.scale(automata_q53_image, (AUTOMATA_WIDTH, HEIGHT))

automata_q56_image = pygame.image.load("assets/level_2/automata/automata_q56.jpg")
automata_q56_image = pygame.transform.scale(automata_q56_image, (AUTOMATA_WIDTH, HEIGHT))

solucion_automata_image = pygame.image.load("assets/level_2/automata/solucionCompleta.png")
solucion_automata_image = pygame.transform.scale(solucion_automata_image, (AUTOMATA_WIDTH, HEIGHT))


# -------------------------------------------------------
# -------------- crear zonas interactuables -------------
# -------------------------------------------------------

# ------------------------------- Sala Principal -------------------------------
carta_zone = pygame.Rect(920, 580, 120, 100)
puerta1_zone = pygame.Rect(710, 260, 60, 140)
puerta2_zone = pygame.Rect(1210, 260, 60, 130)
cofrePrincipal_zone = pygame.Rect(930, 450, 110, 110)
puertaFinal_zone = pygame.Rect(930, 210, 1110, 190)
tarjetaAcceso_zone = pygame.Rect(1050, 300, 100, 220)
cartaAbierta_zone = pygame.Rect(880, 185, 193, 375)
llaveFinal_zone = pygame.Rect(940, 410, 90, 85)

# ------------------------------------ Sala 1 ------------------------------------
libro_zone = pygame.Rect(1190, 450, 140, 100)
vitrinaVeneno_zone = pygame.Rect(880, 300, 90, 210)
vitrinCorrecta_zone = pygame.Rect(1000, 315,60, 185)
volverDesdeSala1_zone = pygame.Rect(561, 0, 125, 800)
llaveLibro_zone = pygame.Rect(1190, 450, 140, 100)
reintentar_zone = pygame.Rect(560, 355, 880, 80)
backMenu_zone = pygame.Rect(560, 460, 880, 80)
sala1_llaveAzul_zone = pygame.Rect(1000, 460, 50, 30)

# ------------------------------------ Sala 2 ------------------------------------
interruptorAzul_zone = pygame.Rect(950, 510, 25, 75)
interruptorVerde_zone = pygame.Rect(1010, 510,25, 60)
interruptorRojo_zone = pygame.Rect(1070, 510,25, 60)
volverDesdeSala2_zone = pygame.Rect(561, 0, 125, 800)
llaveRoja_zone = pygame.Rect(1030, 355, 30, 80)


# ---------------------------------------------
# -------------- Reiniciar nivel --------------
# ---------------------------------------------
def reset_level():
    global player_sequence
    global discovered_states
    global current_scene

    player_sequence = []
    discovered_states = []
    current_scene = "mainRoom_image"
    interruptoresOrden = []
    interruptoresUsuario = []

    
# -----------------------------------------------
# -------------- Ejecutar el nivel --------------
# -----------------------------------------------

def run_level_2(screen, events):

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
                
                if carta_zone.collidepoint(mouse_pos):
                    if "tarjetaAcceso" not in player_sequence:
                        current_scene = "mainRoom_sobreConTarjeta_image"
                    else:
                        current_scene = "mainRoom_sobreSinTarjeta_image"
                     
                elif puerta1_zone.collidepoint(mouse_pos) and "q0" in discovered_states:
                    if "llaveAzul" not in player_sequence:
                        current_scene = "sala1_escena1_image"
                        if "q1" not in discovered_states:
                            discovered_states.append("q1")
                        player_sequence.append("puerta1")
                    else:
                        current_scene = "sala1_final_image"
                    
                    
                elif puerta2_zone.collidepoint(mouse_pos) and "q0" in discovered_states:
                    if "q2" not in discovered_states:
                        discovered_states.append("q2")
                    if "puerta2" not in player_sequence:
                        player_sequence.append("puerta2")
                    interruptoresUsuario.clear()

                    if "llaveRoja" in player_sequence:
                        current_scene = "sala2_final_image"
                    else:
                        current_scene = "sala2_principal_image"
                
                elif cofrePrincipal_zone.collidepoint(mouse_pos) and "q4" in discovered_states and "q5" in discovered_states:
                    current_scene = "mainRoom_2Llaves_image"
             
            # ------------------ Cofre Abierto ------------------   
            elif current_scene == "mainRoom_2Llaves_image":
                if cofrePrincipal_zone.collidepoint(mouse_pos):
                    current_scene = "mainRoom_cofreAbierto_image"
            
            elif current_scene == "mainRoom_cofreAbierto_image":
                if llaveFinal_zone.collidepoint(mouse_pos):
                    if "q7" not in discovered_states:
                        discovered_states.append("q7")
                    if "llaveMaestra" not in player_sequence:
                        player_sequence.append("llaveMaestra")
                    current_scene = "mainRoom_puertaFinal_image"
            
            elif current_scene == "mainRoom_puertaFinal_image":
                if puertaFinal_zone.collidepoint(mouse_pos):
                    if "qf" not in discovered_states:
                        discovered_states.append("qf")
                        print (discovered_states)
                    current_scene = "felicidades_image"
                
            elif current_scene == "felicidades_image":
                reset_level()
                return "menu" 
            
            # ------------------ Sobre con tarjeta ------------------
            elif current_scene == "mainRoom_sobreConTarjeta_image":
                if tarjetaAcceso_zone.collidepoint(mouse_pos):
                    if "q0" not in discovered_states:
                        discovered_states.append("q0")
                    if "tarjetaAcceso" not in player_sequence:
                        player_sequence.append("tarjetaAcceso")
                    current_scene = "mainRoom_sobreSinTarjeta_image"
                elif cartaAbierta_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "mainRoom_image"
                    
            # ------------------ Sobre sin tarjeta ------------------
            elif current_scene == "mainRoom_sobreSinTarjeta_image":
                if cartaAbierta_zone.collidepoint(mouse_pos):
                    pass
                else:
                    current_scene = "mainRoom_image"
                    
        # --------------------------------------------------------------
        # --------------------------- SALA 1 ---------------------------
            
            elif current_scene == "sala1_escena1_image":
                if libro_zone.collidepoint(mouse_pos):
                    current_scene = "sala1_escena2_image"
                elif volverDesdeSala1_zone.collidepoint(mouse_pos):
                    discovered_states.pop() # quitar q1
                    player_sequence.pop() # quitar puerta1
                    current_scene = "mainRoom_image"
                
            elif current_scene == "sala1_escena2_image":
                if llaveLibro_zone.collidepoint(mouse_pos):
                    if "llaveLibro" not in player_sequence:
                        player_sequence.append("llaveLibro")
                    if "q3" not in discovered_states:
                        discovered_states.append("q3")
                    current_scene = "sala1_escena3_image"
                
                elif volverDesdeSala1_zone.collidepoint(mouse_pos):
                    discovered_states.pop() # quitar q1
                    player_sequence.pop() # quitar puerta1
                    current_scene = "mainRoom_image"
                    
            elif current_scene == "sala1_escena3_image":
                if vitrinaVeneno_zone.collidepoint(mouse_pos):
                    current_scene = "sala1_veneno_image"
                    if "q6" not in discovered_states:
                        discovered_states.append("q6")
                elif vitrinCorrecta_zone.collidepoint(mouse_pos):
                    current_scene = "sala1_llave_image"
                elif volverDesdeSala1_zone.collidepoint(mouse_pos):
                    discovered_states.pop() # quitar q3
                    discovered_states.pop() # quitar q1
                    player_sequence.pop() # quitar puerta1
                    player_sequence.pop() # quitar llaveLibro
                    current_scene = "mainRoom_image"
            
            elif current_scene == "sala1_veneno_image":
                current_scene = "gameOver_image"
                
            elif current_scene == "gameOver_image":
                if reintentar_zone.collidepoint(mouse_pos):
                    reset_level()
                elif backMenu_zone.collidepoint(mouse_pos):
                    reset_level()
                    return "menu"

            elif current_scene == "sala1_llave_image":
                if sala1_llaveAzul_zone.collidepoint(mouse_pos):
                    if "q4" not in discovered_states:
                        discovered_states.append("q4")
                    if "llaveAzul" not in player_sequence:
                        player_sequence.append("llaveAzul")
                    current_scene = "sala1_final_image"
                elif volverDesdeSala1_zone.collidepoint(mouse_pos):
                    #discovered_states.pop() # quitar q6
                    discovered_states.pop() # quitar q3
                    discovered_states.pop() # quitar q1
                    player_sequence.pop() # quitar puerta1
                    player_sequence.pop() # quitar llaveLibro
                    current_scene = "mainRoom_image"
            elif current_scene == "sala1_final_image":
                if volverDesdeSala1_zone.collidepoint(mouse_pos):
                    current_scene = "mainRoom_image"
                else: pass
                
        # --------------------------------------------------------------
        # --------------------------- SALA 2 ---------------------------
            
            elif current_scene in [
                "sala2_principal_image", "sala2_azul_image", "sala2_rojo_image", "sala2_verde_image",
                "sala2_rojoAzul_image", "sala2_rojoVerde_image", "sala2_verdeAzul_image", "sala2_todosMal_image"
            ]:
                if volverDesdeSala2_zone.collidepoint(mouse_pos):
                    interruptoresUsuario.clear()
                    discovered_states.pop() # quitar q5
                    current_scene = "mainRoom_image"
                else:
                    interruptor = None
                    if interruptorAzul_zone.collidepoint(mouse_pos):
                        interruptor = "azul"
                    elif interruptorVerde_zone.collidepoint(mouse_pos):
                        interruptor = "verde"
                    elif interruptorRojo_zone.collidepoint(mouse_pos):
                        interruptor = "rojo"

                    if interruptor is not None and interruptor not in interruptoresUsuario:
                        interruptoresUsuario.append(interruptor)

                        if interruptoresUsuario == interruptoresOrden:
                            current_scene = "sala2_todosBien_image"
                        elif len(interruptoresUsuario) == 3:
                            current_scene = "sala2_todosMal_image"
                        elif interruptoresUsuario == ["azul"]:
                            current_scene = "sala2_azul_image"
                        elif interruptoresUsuario == ["verde"]:
                            current_scene = "sala2_verde_image"
                        elif interruptoresUsuario == ["rojo"]:
                            current_scene = "sala2_rojo_image"
                        elif set(interruptoresUsuario) == {"rojo", "azul"}:
                            current_scene = "sala2_rojoAzul_image"
                        elif set(interruptoresUsuario) == {"rojo", "verde"}:
                            current_scene = "sala2_rojoVerde_image"
                        elif set(interruptoresUsuario) == {"verde", "azul"}:
                            current_scene = "sala2_verdeAzul_image"
            
            # ------------------ Sala 2: llave roja ------------------
            elif current_scene == "sala2_todosBien_image":
                if volverDesdeSala2_zone.collidepoint(mouse_pos):
                    interruptoresUsuario.clear()
                    current_scene = "mainRoom_image"
                elif llaveRoja_zone.collidepoint(mouse_pos):
                    if "q5" not in discovered_states:
                        discovered_states.append("q5")
                    if "llaveRoja" not in player_sequence:
                        player_sequence.append("llaveRoja")
                    current_scene = "sala2_final_image"
                    
            elif current_scene == "sala2_final_image":
                if volverDesdeSala2_zone.collidepoint(mouse_pos):
                    current_scene = "mainRoom_image"
                        
                        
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
    pygame.draw.rect(screen, (25, 25, 25), (0, 0, AUTOMATA_WIDTH, HEIGHT))
    
    mouse_pos = pygame.mouse.get_pos()
    hovering = False
    
    # ------------------------------------------------------------
    # ---------------- Dibujar las escenas juego -----------------
    # ------------------------------------------------------------
    
    # ----------------- escena main -----------------
    if current_scene == "mainRoom_image":
        if carta_zone.collidepoint(mouse_pos):
            hovering = True
        
        if puerta1_zone.collidepoint(mouse_pos):
            hovering = True
            
        if puerta2_zone.collidepoint(mouse_pos):
            hovering = True
            
        if cofrePrincipal_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "mainRoom_2Llaves_image":
        if cofrePrincipal_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_2Llaves_image, (AUTOMATA_WIDTH, 0))
    
    elif current_scene == "mainRoom_cofreAbierto_image":
        if llaveFinal_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_cofreAbierto_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "mainRoom_puertaFinal_image":
        if puertaFinal_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_puertaFinal_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "felicidades_image":
        screen.blit(felicidades_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "mainRoom_sobreConTarjeta_image":
        if tarjetaAcceso_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(mainRoom_sobreConTarjeta_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "mainRoom_sobreSinTarjeta_image":
        screen.blit(mainRoom_sobreSinTarjeta_image, (AUTOMATA_WIDTH, 0))
        
      
    # escena puerta abierta, cofres, fin
    
    # ------------------------ escena sala 1 ------------------------
    elif current_scene == "sala1_escena1_image":
        if libro_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(sala1_escena1_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "sala1_escena2_image":
        if llaveLibro_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(sala1_escena2_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "sala1_escena3_image":
        if vitrinaVeneno_zone.collidepoint(mouse_pos):
            hovering = True
        elif vitrinCorrecta_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(sala1_escena3_image, (AUTOMATA_WIDTH, 0))
    
    elif current_scene == "sala1_llave_image":
        if sala1_llaveAzul_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(sala1_llave_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "sala1_veneno_image":
        screen.blit(sala1_veneno_image, (AUTOMATA_WIDTH, 0))
        
    elif current_scene == "gameOver_image":
        if reintentar_zone.collidepoint(mouse_pos):
            hovering = True
        if backMenu_zone.collidepoint(mouse_pos):
            hovering = True
        screen.blit(gameOver_image, (0, 0))
        
    elif current_scene == "sala1_final_image":
        screen.blit(sala1_final_image, (AUTOMATA_WIDTH, 0))
        
    
    # ------------------------ escena sala 2 ------------------------
    elif current_scene == "sala2_principal_image":
        if interruptorAzul_zone.collidepoint(mouse_pos):
            hovering = True
        elif interruptorVerde_zone.collidepoint(mouse_pos):
            hovering = True
        elif interruptorRojo_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_principal_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_azul_image":
        if interruptorVerde_zone.collidepoint(mouse_pos):
            hovering = True
        elif interruptorRojo_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_azul_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_verde_image":
        if interruptorAzul_zone.collidepoint(mouse_pos):
            hovering = True
        elif interruptorRojo_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_verde_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_rojo_image":
        if interruptorAzul_zone.collidepoint(mouse_pos):
            hovering = True
        elif interruptorVerde_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_rojo_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_rojoAzul_image":
        if interruptorVerde_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_rojoAzul_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_rojoVerde_image":
        if interruptorAzul_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_rojoVerde_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_verdeAzul_image":
        if interruptorRojo_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_verdeAzul_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_todosBien_image":
        if llaveRoja_zone.collidepoint(mouse_pos):
            hovering = True

        screen.blit(sala2_todosBien_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_todosMal_image":
        screen.blit(sala2_todosMal_image, (AUTOMATA_WIDTH, 0))


    elif current_scene == "sala2_final_image":
        screen.blit(sala2_final_image, (AUTOMATA_WIDTH, 0))
    
    
    
    
    # ------------------------------------------------------------
    # ------------------- Dibujar el automata --------------------
    # ------------------------------------------------------------
    if current_scene != "gameOver_image":
        if len(discovered_states) == 0:
            screen.blit(tablero_automata_image, (0, 0))
        elif set(discovered_states) == {"q0"}:
            screen.blit(automata_q0_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1"}:
            screen.blit(automata_q1_image, (0, 0))
        elif set(discovered_states) == {"q0", "q2"}:
            screen.blit(automata_q2_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q3"}:
            screen.blit(automata_q3_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q3", "q4"}:
            screen.blit(automata_q4_image, (0, 0))
        elif set(discovered_states) == {"q0", "q2","q5"}:
            screen.blit(automata_q5_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q3", "q6"}:
            screen.blit(automata_q6_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q2", "q3", "q4", "q5", "q7"}:
            screen.blit(automata_q7_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q3", "q4", "q2"}:
            screen.blit(automata_q42_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q3", "q4", "q2", "q5"}:
            screen.blit(automata_q45_image, (0, 0))
        elif set(discovered_states) == {"q0", "q2","q5", "q1"}:
            screen.blit(automata_q51_image, (0, 0))
        elif set(discovered_states) == {"q0", "q2","q5", "q1", "q3"}:
            screen.blit(automata_q53_image, (0, 0))
        elif set(discovered_states) == {"q0", "q2","q5", "q1", "q3", "q6"}:
            screen.blit(automata_q56_image, (0, 0))
        elif set(discovered_states) == {"q0", "q1", "q2", "q3", "q4", "q5", "q7", "qf"}:
            screen.blit(solucion_automata_image, (0, 0))
        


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