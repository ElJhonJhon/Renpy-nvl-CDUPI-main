###################################################
# TRANSICIONES Y ANIMACIONES BY EROZ
###################################################

# NIVEL BASICO

transform default_character: ## ANIMACION POR DEFECTO PARA LOS PERSONAJES
    yalign 1.0
    xoffset 0
    yoffset 0
    zoom 1.0
    alpha 1.0

transform left_to_right: # DE IZQUIERDA A DERECHA
    yalign 1.0
    xalign -0.5
    linear 0.5 xalign 0.0

transform right_to_left: # DE DERECHA A IZQUIERDA
    yalign 1.0
    xalign 1.5
    linear 0.5 xalign 1.0

transform top_to_bottom: # DE ARRIBA HACIA ABAJO
    yalign -0.5
    linear 0.5 yalign 0.0

transform buttom_to_top: # DE ABAJO HACIA ARRIBA
    yalign 1.5
    linear 0.5 yalign 0.0

# Nivel Basico - 2

transform bob: ## ANIMACION DE BOBEO PARA LOS PERSONAJES
    yoffset 0
    easein 1.0 yoffset -10
    easeout 1.0 yoffset 0

transform zoom_in: ## ANIMACION DE ZOOM IN PARA LOS PERSONAJES
    zoom 0.0 alpha 0.0
    linear 0.5 zoom 1.0 alpha 1.0

transform zoom_out: ## ANIMACION DE ZOOM OUT PARA LOS PERSONAJES
    zoom 1.0 alpha 1.0
    linear 0.5 zoom 0.0 alpha 0.0

transform fade_out_move: ## ANIMACION DE DESVANECIMIENTO CON MOVIMIENTO PARA LOS PERSONAJES
    alpha 1.0
    linear 0.3 alpha 0.0 xoffset -50

transform shake: ## ANIMACION DE TEMBLOR PARA LOS PERSONAJES
    yalign 1.0
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.05 xoffset -3
    linear 0.05 xoffset 3
    linear 0.05 xoffset 0

transform shake2: ## ANIMACION DE TEMBLOR PARA LOS PERSONAJES
    yalign 1.0
    linear 0.05 xoffset -5
    linear 0.05 xoffset 5
    linear 0.05 xoffset -3
    linear 0.05 xoffset 3
    linear 0.05 xoffset 0
    repeat ## Experimental no se si se usa repeat o no, pero se puede usar para que el temblor dure más tiempo.

transform attention: ## ANIMACION DE ATENCION PARA LOS PERSONAJES
    yalign 1.0
    zoom 1.0
    easein 0.2 zoom 1.05
    easeout 0.2 zoom 1.0
    repeat

transform inactive: ## ANIMACION DE INACTIVIDAD PARA LOS PERSONAJES
    yalign 1.0
    zoom 1.0
    alpha 0.9
    zoom 0.98

transform left_right: ## ANIMACION DE DESLIZAMIENTO DE SALIDA PARA LOS PERSONAJES (IZQ-DIR)
    yalign 1.0
    xalign 0.0
    linear 0.6 xalign -0.5

transform right_left: ## ANIMACION DE DESLIZAMIENTO DE SALIDA PARA LOS PERSONAJES (DIR-IZQ)
    yalign 1.0
    xalign 1.0
    linear 0.6 xalign 1.5

transform center_left: ## ANIMACION DE DESLIZAMIENTO PARA LOS PERSONAJES (CENTRO-IZQ)
    yalign 1.0
    xalign 0.0
    linear 0.6 xalign -0.5

transform center_right: ## ANIMACION DE DESLIZAMIENTO PARA LOS PERSONAJES (CENTRO-DIR)
    yalign 1.0
    xalign 1.0
    linear 0.6 xalign 0.5

transform right_center:
    yalign 1.0
    xalign 0.5
    linear 0.6 xalign 1.0

transform left_center: ## ANIMACION DE DESLIZAMIENTO PARA LOS PERSONAJES (IZQ-CENTRO)
    yalign 1.0
    xalign 0.0
    linear 0.6 xalign 0.5


