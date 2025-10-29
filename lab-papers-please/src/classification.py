# from main import aliens
from alien import Alien

class Classification:
    def __init__(self, alien):
        self.alien = alien

    def classify(self):
        is_humanoid = self.alien.isHumanoid
        origin = self.alien.originPlanet
        age = self.alien.age
        traits = self.alien.physicalTraits

        
    #     if self.check_Wookie(is_humanoid, origin, age, traits):
    #         return "Wookie", "Star_Wars"

        
   
    # def check_Wookie(self, is_humanoid, origin, age, traits) -> bool:
    #     if (is_humanoid == False and origin == "KASHYYYK" and age > 0 and age < 400):
    #         return True
    #     return False


        # species_info = {
        #     "Wookie": {"is_humanoid": False,"origin": "KASHYYYK",  "age": (0,400),"traits": ["HAIRY","TALL"]},
        #     "Ewok": {"is_humanoid": False,"origin": "ENDOR",  "age": (0,60),"traits": ["SHORT","HAIRY"]},
        #     "Asgardian": {"is_humanoid": True,"origin": "ASGARD",  "age": (0,5000),"traits": ["BLONDE","TALL"] },
        #     "Betelgeusian":{"is_humanoid":True,"origin":"BETELGEUSE","age":(0,100),"traits":["EXTRA_ARMS", "EXTRA_HEAD"]},
        #     "Vogon":{"is_humanoid":False,"origin":"VOGSPHERE","age":(0,200),"traits":["GREEN", "BULKY"]},
        #     "Elf":{"is_humanoid":True,"origin":"EARTH","age":(0,100000),"traits":["BLONDE", "POINTY_EARS"]},
        #     "Dwarf":{"is_humanoid":True,"origin":"EARTH","age":(0,200),"traits":["SHORT", "BULKY"]}
        #     }



        # Wookie_score=0
        # Ewok_score=0
        # Asgardian_score=0
        # Betelgeusian_score=0
        # Vogon_score=0
        # Elf_score=0
        # Dwarf_score=0


def score_alien(alien:Alien):
            species_info = {
                "Wookie": {"is_humanoid": False,"origin": "KASHYYYK",  "age": (0,400),"traits": ["HAIRY","TALL"]},
                "Ewok": {"is_humanoid": False,"origin": "ENDOR",  "age": (0,60),"traits": ["SHORT","HAIRY"]},
                "Asgardian": {"is_humanoid": True,"origin": "ASGARD",  "age": (0,5000),"traits": ["BLONDE","TALL"] },
                "Betelgeusian":{"is_humanoid":True,"origin":"BETELGEUSE","age":(0,100),"traits":["EXTRA_ARMS", "EXTRA_HEAD"]},
                "Vogon":{"is_humanoid":False,"origin":"VOGSPHERE","age":(0,200),"traits":["GREEN", "BULKY"]},
                "Elf":{"is_humanoid":True,"origin":"EARTH","age":(0,100000),"traits":["BLONDE", "POINTY_EARS"]},
                "Dwarf":{"is_humanoid":True,"origin":"EARTH","age":(0,200),"traits":["SHORT", "BULKY"]}
            }

            scores = {}

            for species, info in species_info.items():
                score = 0

                # Humanoid check
                if alien.isHumanoid is not None and alien.isHumanoid == info["is_humanoid"]:
                    score += 1

                # Origin check
                if alien.originPlanet is not None and alien.originPlanet.upper() == info["origin"]:
                    score += 1

                # Age check
                if alien.age is not None:
                    min_age, max_age = info["age"]
                    if min_age <= alien.age <= max_age:
                        score += 1

                # Traits check
                if alien.physicalTraits is not None:
                    matching_traits = sum(1 for t in alien.physicalTraits if t.upper() in info["traits"])
                    score += matching_traits

                scores[species] = score

            # return max(scores)      
            # score_values=list(scores.values())
            # if len(score_values) != len(set(score_values)):
            #     return "Undefined" 
            # else:
            # return  max(scores, key=scores.get)



                #make so if  two are equal then unsure
            # return (scores)
            # return  max(scores, key=scores.get)




            score_values = list(scores.values())
            max_score = max(score_values)

            # count how many species have the max score
            top_count = sum(1 for s in score_values if s == max_score)

            if top_count > 1:
                result = "Undefined"
                return result  # tie at the top, unsure
            else:
                # find the species with the max score
                for species, s in scores.items():
                    if s == max_score:
                        result = species
                        return result
                        break



