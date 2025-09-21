from enum import Enum
from typing_extensions import Self

import pygame
from pygame import Vector2,Color

from os import listdir,remove,makedirs
import sys


class Charge(Enum):
    RED =  1
    GREY = 2
    BLUE = 3
    SAP =  4

def charge_table(a:Charge,b:Charge) -> float:
    if a == b and a == Charge.RED:
        return 0
    
    if a == b and a == Charge.GREY:
        return -0.5

    if (a == b) and (a == Charge.BLUE or a == Charge.SAP):
        return 2
    
    if (a == Charge.BLUE and b == Charge.SAP) or (b == Charge.BLUE and a == Charge.SAP):
        return -2
    
    if (a == Charge.RED and b == Charge.GREY) or (b == Charge.RED and a == Charge.GREY):
        return -1
    
    if ((a == Charge.RED or a == Charge.GREY) and (b == Charge.BLUE or b == Charge.SAP)) or (b == Charge.RED or b == Charge.GREY) and (a == Charge.BLUE or a == Charge.SAP):
        return -1
    
    print(f"Unacounted pair: {a}, {b}")
    return 0

class Particle:
    charge:Charge

    force:Vector2
    velocity:Vector2
    position:Vector2

    color:Color

    def __init__(self, charge:Charge, position:Vector2) -> None:
        self.charge = charge
        self.position = position
        self.velocity = Vector2(0,0)
        self.force = Vector2(0,0)
        self.color = self.select_color()

    def select_color(self) -> Color:

        if self.charge == Charge.RED:
            return Color(221,77,96)
        
        elif self.charge == Charge.GREY:
            return Color(203,203,203)

        elif self.charge == Charge.BLUE:
            return Color(100,132,199)
        
        elif self.charge == Charge.SAP:
            return Color(0x50,0x7d,0x2a)

        return Color(0,0,0)
    
    def display(self,surface:pygame.Surface):
        pygame.draw.circle(surface,self.color,self.position,100)

    def distance(self,other:Self):
        pos_o = other.position
        pos_s = self.position
        return ((pos_s[0]-pos_o[0])**2 + (pos_s[1]-pos_o[1])**2)**0.5
    
    def update(self):
        self.velocity+=self.force
        self.position+=self.velocity
        self.force = Vector2(0,0)


def update_particles(particle_list:list[Particle]):
    for i in range (len(particle_list)):
        for j in range(i+1,len(particle_list)):
            distance = particle_list[i].distance(particle_list[j])
            force_i = charge_table(particle_list[i].charge,particle_list[j].charge)*(particle_list[i].position-particle_list[j].position)/(distance)
            force_j = force_i*-1
            particle_list[i].force+=force_i
            particle_list[j].force+=force_j

    for particle in particle_list:
        particle.update()

def string_to_charge(s:str,line:int) -> Charge:
    if s == "r":
        return Charge.RED
    if s == "g":
        return Charge.GREY
    if s == "b":
        return Charge.BLUE
    if s == "s":
        return Charge.SAP
    print(f"Error: Invalid charge ({s}) in line {line+1}")
    sys.exit(2)


def create_particle_list(file_name:str)->list[Particle]:
    file=open(file_name,"r")
    lines=file.read().lower().splitlines()
    particle_list: list[Particle] = []
    for i in range(len(lines)):
        line = lines[i]
        if line:
            line = line.strip()
            line=line.split(" ")
            charge=string_to_charge(line[0],i)
            pos = Vector2(float(line[1]),float(line[2]))
            particle_list.append(Particle(charge,pos))
    return particle_list



if len(sys.argv) > 1:
    file = sys.argv[1]
    particle_list:list[Particle] = create_particle_list(file)
else :
    print("Error: No file name in arguments")
    sys.exit(1)


#particle_list:list[Particle] = [red,grey,blue,sap,blue2,red2]

save_to_image = False

if len(sys.argv) >= 3:
    if sys.argv[2] == "-i":
        save_to_image = True



# pygame setup
pygame.init()
screen = pygame.display.set_mode((1920, 1080))
clock = pygame.time.Clock()
running = True

file_num:int = 0

if save_to_image:
    try:
        for file in listdir("./images"):
            if "image_" in file:
                    remove("./images/"+file)
    except:
        makedirs("./images")

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(Color(0xfc,0xfc,0xfc))


    update_particles(particle_list)

    for particle in particle_list:
        particle.display(screen)

    # flip() the display to put your work on screen
    pygame.display.flip()
    if save_to_image:
        pygame.image.save(screen,f"images/image_{file_num:05d}.png")

    clock.tick(24)  # limits FPS to 24

    file_num+=1

pygame.quit()