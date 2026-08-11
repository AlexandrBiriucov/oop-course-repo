from alien import Alien

class Universe:
    def __init__(self,name):
        self.name=name
        self.entities=[]
    def add_alien(self,alien:Alien):
        self.entities.append(alien)


    def print_aliens(self):
        for alien in self.entities:
            print(f"Id: {alien.id}, Origin:{alien.originPlanet}, Humanoid: {alien.isHumanoid}, age: {alien.age},PhysicalTraits:{alien.physicalTraits}")

    

    def to_dict(self):
        return {
            "name": self.name.lower(),  
            "individuals": [alien.to_dict() for alien in self.entities]
        }


    




    