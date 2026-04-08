import board
from ideaboard import IdeaBoard
from time import sleep
from hcsr04 import HCSR04

# Inicialización
ib = IdeaBoard()
sonar = HCSR04(board.IO26, board.IO25)

# Configuración de sensores IR
sen1 = ib.AnalogIn(board.IO36)  # Sensor frontal izquierdo
sen2 = ib.AnalogIn(board.IO39)  # Sensor frontal derecho
sen3 = ib.AnalogIn(board.IO34)  # Sensor trasero izquierdo
sen4 = ib.AnalogIn(board.IO35)  # Sensor trasero derecho
infrarrojos = [sen1, sen2, sen3, sen4]

# Umbrales (ajustar según pruebas)
UMBRAL_LINEA =3500   # Valor para diferenciar negro (mayor) de blanco (menor)

#def leer_sensores():
#    """Lee los sensores IR y devuelve valores crudos"""
#    return [sen1.value, sen2.value, sen3.value, sen4.value]
def stop():
    ib.pixel = (0, 0, 0)
    ib.motor_1.throttle = 0
    ib.motor_2.throttle = 0

def leer_sensores(infrarrojos):
    # 1 = negro, 0 = blanco (línea)
    return [int(sen.value < UMBRAL_LINEA) for sen in infrarrojos]

def detectar_linea_blanca():
    """True si detecta blanco en cualquier sensor"""
    return any(val < UMBRAL_LINEA for val in leer_sensores())

def movimiento_agresivo():
    """Ataque frontal a máxima velocidad"""
    ib.pixel = (255, 0, 0)  # Rojo = ataque
    ib.motor_1.throttle = 1.0
    ib.motor_2.throttle = 1.0

def escape_borde():
    """Secuencia para alejarse del borde"""
    ib.pixel = (0, 0, 255)  # Azul = escape
    # Retroceso fuerte
    ib.motor_1.throttle = -0.8
    ib.motor_2.throttle = 1
    sleep(1)
    # Giro aleatorio
    #giro = 0.5 if leer_sensores()[0] < leer_sensores()[1] else -0.5
    #ib.motor_1.throttle = giro
    #ib.motor_2.throttle = -giro
    # sleep(0.5)
def girar(num):
    ib.pixel = (0, 255, 0) # Verde buscar
    if num % 2 == 0:
        ib.motor_1.throttle = 0.8
        ib.motor_2.throttle = 0.7
    else:
        ib.motor_1.throttle = -0.7
        ib.motor_2.throttle = -0.8
    sleep(0.55)
    

def buscar_oponente():
    """Movimiento de búsqueda con giros alternados"""
    ib.pixel = (0, 255, 0)  # Verde = buscar
    for _ in range(3):
        tiempo = 0.2   
        ib.motor_1.throttle = 0.8
        ib.motor_2.throttle = 0.7
        sleep(tiempo)
        ib.motor_1.throttle = 0.7
        ib.motor_2.throttle = 0.8
        sleep(0.3)


print

num = 1
while True:
    estudiantes = sonar.dist_cm()
    pipe = leer_sensores(infrarrojos)
    suma = pipe[0] + pipe[1] + pipe[2] + pipe[3]
    #print(pipe)
    #if pipe[0] == 1 and pipe[1] == 1 and pipe[2] == 1 and pipe[3] == 1:
    if pipe[0] == 1 and pipe[1] == 1:
        movimiento_agresivo()
    elif suma > 2:
        movimiento_agresivo()
    elif suma == 2:
        pipe = leer_sensores(infrarrojos)
        #print(pipe)
        #print(suma)
        if pipe[0] == 1 and pipe[2] == 1:
            girar(2)
            #print("derecha")
        elif pipe[1] == 1 and pipe[3] == 1:
            girar(1)
            #print("izquierda")
            #hacerse de lado
    if estudiantes <= 45 and estudiantes > 0:
        num += 1
        escape_borde()
        #print("avanzo")
    else:
        girar(num)
        #print("giro")
        stop()
        
    sleep(0.2)
        
       
    
# Bucle principal
while True:
    distancia = sonar.dist_cm() or 50 # Distancia o 100cm si es None
    
    # 1. Prioridad: Evitar salir del dohyo
    if detectar_linea_blanca():
        
        escape_borde()
        continue
        
    # 2. Atacar si hay oponente cerca
    if 0 < distancia < 45:  # Rango de ataque
        movimiento_agresivo()
        continue
        
    # 3. Movimiento de búsqueda por defecto
    buscar_oponente()
