import pygame
import random

pygame.init()

class cuerpo:
    def __init__(self, ventana):
        self.x = 0
        self.y = 0
        self.dir = 0
        self.ventana = ventana

    def dibujar(self ):
        pygame.draw.rect(self.ventana, (255, 255, 255), (self.x, self.y, 10, 10))

    def moverse(self):
        if self.dir == 0:
            self.x += 10
        elif self.dir == 1:
            self.x -= 10
        elif self.dir == 2:
            self.y += 10
        elif self.dir == 3:
            self.y -= 10            


class manzanas:
    def __init__(self, ventana):
        self.x = random.randrange(40) * 10
        self.y = random.randrange(40) * 10
        self.ventana = ventana
        self.dir = 0

    def dibujar(self ):
        pygame.draw.rect(self.ventana, (0, 255, 0), (self.x, self.y, 10, 10))
        pygame.draw.rect(self.ventana, (0, 150, 0), (self.x, self.y, 10, 10), 2)

    def nueva_manzana(self):
         self.x = random.randrange(40) * 10
         self.y = random.randrange(40) * 10

def refrescar(ventana):           
    ventana.fill((0, 0, 0))

    for x in range(0, 600, 10):
        pygame.draw.line(ventana, (40,40,40), (x,0), (x,600))

    for y in range(0,600,10):
        pygame.draw.line(ventana, (40,40,40), (0,y), (600,y))   
         
    comida.dibujar()
    puntos = []
    for parte in serpiente:
        puntos.append((parte.x + 5, parte.y + 5))

    if len(puntos) > 1:
       pygame.draw.lines(ventana, (255,105,180), False, puntos, 10)

    for p in puntos:
        pygame.draw.circle(ventana, (255,105,180), p, 5)   

    pygame.draw.circle(ventana, (255,120,190), (serpiente[0].x+5, serpiente[0].y+5), 6)
    pygame.draw.circle(ventana, (255,0,0), (serpiente[0].x+5, serpiente[0].y+5), 5)
    pygame.draw.circle(ventana, (255,255,255), (serpiente[0].x+7, serpiente[0].y+3), 2)

def mostrar_game_over(ventana):
    font = pygame.font.SysFont(None, 60)
    texto = font.render("GAME OVER", True, (255, 0, 0))
    ventana.blit(texto, (120,180))

def colision_pared():
    cabeza = serpiente[0]

    if cabeza.x < 0 or cabeza.x >= 600:
        return True 
    if cabeza.y < 0 or cabeza.y >= 600:
        return True        

    return False  

def colision_cuerpo():
    cabeza = serpiente[0]

    for i in range(1, len(serpiente)):
        if cabeza.x == serpiente[i].x and cabeza.y == serpiente[i].y:
            return True
        
    return False

def seguir_cabeza():
    for i in range(len(serpiente) - 1):
        serpiente[len(serpiente) - i - 1].x = serpiente[len(serpiente) - i - 2].x
        serpiente[len(serpiente) - i - 1].y = serpiente[len(serpiente) - i - 2].y        

def main():
    global serpiente, comida
    ventana = pygame.display.set_mode((600, 600))
    ventana.fill((0, 0, 0))
    comida = manzanas(ventana)
    serpiente = [cuerpo(ventana)]

    run = True
    game_over = False
    animacion_comer = 0
    while run:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RIGHT:
                    serpiente[0].dir = 0  
                if event.key == pygame.K_LEFT:
                    serpiente[0].dir = 1
                if event.key == pygame.K_DOWN:
                    serpiente[0].dir = 2 
                if event.key == pygame.K_UP:
                    serpiente[0].dir = 3          

        if not game_over:
            serpiente[0].moverse()

            if colision_pared() or colision_cuerpo():
                game_over = True

            refrescar(ventana)       

        else:
            mostrar_game_over(ventana)

        pygame.display.update()
        pygame.time.delay(100)
        if serpiente[0].x == comida.x and serpiente[0].y == comida.y:
            comida.nueva_manzana()
            serpiente.append(cuerpo(ventana))
        seguir_cabeza()
        if serpiente[0].x >= 600:
            serpiente[0].x = 0
        elif serpiente[0].x < 0:
            serpiente[0].x = 590
        if serpiente[0].y >= 600:
            serpiente[0].y = 0
        elif serpiente[0].y < 0:
            serpiente[0].y = 590    

if __name__== '__main__':
    main()
    pygame.quit()