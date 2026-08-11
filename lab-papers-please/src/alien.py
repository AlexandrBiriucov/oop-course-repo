class Alien:
    def __init__(self,  id:int,  isHumanoid:bool,    originPlanet:str, age:int, physicalTraits:list[str]):
        self.id=id
        self.isHumanoid=isHumanoid
        self.originPlanet=originPlanet
        self.age=age
        self.physicalTraits=physicalTraits



    def to_dict(self):
        data = {"id": self.id}
        if self.isHumanoid is not None:
            data["isHumanoid"] = self.isHumanoid
        if self.originPlanet is not None:
            data["planet"]=self.originPlanet
        if self.age is not None:
            data["age"] = self.age
        if self.physicalTraits:
            data["traits"] = self.physicalTraits
        return data