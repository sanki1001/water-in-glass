import pygame
import random

class Drop:
    def __init__(self, cloud, glass):
        self.screen = cloud.screen

        self.x = cloud.x + cloud.width//2
        self.y = cloud.y
        self.rad = 3
        self.color = (255, 255, 255)
        
        self.hit = False

    def update(self,cloud, glass):
        if self.y <= self.screen.get_height():
            self.y +=1
        self.x = cloud.x + cloud.width//2

        if self.y >= glass.water and self.x > glass.x and self.x < glass.x + glass.width:
            self.hit = True



    def draw(self):
        pygame.draw.circle(self.screen ,self.color, (self.x, self.y), self.rad )

class Cloud:
    def __init__(self, screen):
        self.screen = screen

        self.width = 45
        self.height = 19
        self.x = (self.screen.get_width() - self.width)//2
        self.y = 20
    
        self.color = (255,255,255)

    def draw(self):
        pygame.draw.rect(self.screen ,self.color, (self.x, self.y, self.width, self.height), width=3, border_radius=8)

class Glass:
    def __init__(self, x, y, width, height, screen):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen = screen
        self.drager = Drager(self)

        self.water = self.y + self.height -3 

    def handleEvent(self, event):
        self.drager.handleEvent(event)
        
    
    def draw(self):
        color = (255, 255, 255)
        pygame.draw.rect(self.screen ,color, (self.x, self.y, self.width, self.height), width=3, border_radius=8)
        pygame.draw.line(self.screen, (255, 255, 255), (self.x,self.water), (self.x + self.width, self.water) )
        self.drager.draw()

class Drager:
    def __init__(self, glass:Glass):
        self.color = (128, 128, 0)
        self.glass = glass
        self.screen = glass.screen

        self.width = glass.width // 2
        self.height = glass.height // 4

        # Position mittig unter dem Glas
        self.x = glass.x + (glass.width - self.width) // 2
        self.y = glass.y + glass.height + 10 
        
        self.dragging = False

    def handleEvent(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            dx, dy = event.pos
            if self.x <= dx <= self.x + self.width and self.y <= dy <= self.y + self.height:
                self.dragging = True
                self.mouse_offset_x = dx - self.glass.x
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION and self.dragging:
            dx,dy = event.pos
            
            new_glass_x = dx - self.mouse_offset_x 

            new_glass_x = max(0, min(new_glass_x, self.screen.get_width() - self.glass.width))
            self.glass.x = new_glass_x
            self.x = self.glass.x + (self.glass.width - self.width) // 2


        
    def draw(self):
        pygame.draw.rect(self.screen, self.color, (self.x, self.y, self.width, self.height), border_radius=8)
        

class Game: 
    def __init__(self, sizeX:int , sizeY:int):
        pygame.init()
        self.screen = pygame.display.set_mode((sizeX,sizeY))
        pygame.display.set_caption("Water in Glass")

        #glass
        glass_width = 100
        glass_height = 150
        glass_y = (sizeY - glass_height) - 20
        glass_x = (sizeX - glass_width) // 2

        self.glass = Glass(glass_x, glass_y, glass_width, glass_height, self.screen)
        self.cloud = Cloud(self.screen)

        self.clock = pygame.time.Clock()

        self.drops = []
        
    
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                self.glass.handleEvent(event)
            if random.random() < 0.02:
                newDrop = Drop(self.cloud, self.glass)
                self.drops.append(newDrop)

            self.screen.fill((30,30,30))
            
            pop_list = []

            for i,drop in enumerate(self.drops):
                drop.update(self.cloud, self.glass)
                drop.draw()

                if drop.hit:
                    self.glass.water = max(self.glass.water-3, self.glass.y +4)
                    pop_list.append(i)

            for i in sorted(pop_list, reverse=True):
                self.drops.pop(i)


            self.glass.draw()
            self.cloud.draw()
            pygame.display.flip()
            self.clock.tick(60)
        pygame.quit()

        

def main():
    game = Game(600,400)
    game.run()


if __name__ == "__main__":
    main()