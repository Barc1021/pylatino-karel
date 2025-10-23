"""Crear un damero en cualquier mundo."""
from karel.stanfordkarel import *


def main():
    if frente_bloqueado():
        perform_single_cycle()
        
    else:
        while frente_despejado():
            ascend()
            descend()
        go_back()         
        

def ascend():
    #pre: mirando al este
    
    
    if conos_presentes():
        if rumbo_este():
            girar_izquierda()
            moverse()
    else:
        poner_cono()
        girar_izquierda()
        if rumbo_norte():
            moverse()
        else:
            girar_derecha()
            moverse()
   
    while frente_despejado():
        moverse()
        if conos_ausentes():
            poner_cono()
        if frente_despejado():
            moverse()
    #vamos a poner a karel mirando al sur
    girar_derecha()
    if frente_despejado():
        moverse()
        girar_derecha()



# pre: mirando al sur
def descend():
    while frente_despejado():
        moverse()

    if rumbo_sur():
        girar_derecha()
        moverse()
    # condicion para subir
        if conos_presentes():
            girar_180()
            moverse()
            girar_izquierda()
            moverse()
            girar_derecha()
            if frente_bloqueado():
                girar_izquierda()
                poner_cono()
                moverse()
                while frente_despejado():
                    moverse()
                    if conos_ausentes():
                        poner_cono()
                    if frente_despejado():
                        moverse()
        else:
            girar_180()
            moverse()
        
        if frente_bloqueado():
            if rumbo_norte():
                girar_derecha()
            else:
                girar_izquierda()
    if izquierda_bloqueada():
        girar_derecha()
        while frente_despejado():
            moverse()




# para volver al punto inicial
def go_back():
    if frente_bloqueado():
        girar_derecha()
        while frente_despejado():
            moverse()
        girar_180()
      
def girar_derecha():
    for i in range(3):
        girar_izquierda()
def girar_180():
    girar_izquierda()
    girar_izquierda()
def perform_single_cycle():
       ascend()
       descend()
       stop()

def stop():
    girar_izquierda()
# No te preocupes por este código, no debe modificarse.
if __name__ == '__main__':
    main()