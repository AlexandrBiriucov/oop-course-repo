from alien import Alien

class Universe:
    def __init__(self,name):
        self.name=name
        self.entities=[]
    def add_alien(self,alien:Alien):
        self.entities.append(alien)


    def print_aliens(self):
        for alien in self.entities:
            print(f"Origin: {alien.originPlanet}, Humanoid: {alien.is_humanoid}, age: {alien.age},PhysicalTraits:{alien.physicalTraits}")
            
    



    