from universe import Universe
from alien import Alien
from read_file import FileReader
from classification import Classification,score_alien
    
# a1 = Alien(1, False, "KASHYYYK", 400, ["HAIRY", "TALL"])
# a2=Alien(2,True,"ASGARDIAN",2000,["BLONDE","TALL"])
# a3=Alien(3,False,"None",17,["HAIRY"])
# c1 = Classification(a1)

# # print(c1.classify())       # Optional



# print(score_alien(a1))     # Work
# print(score_alien(a2))
# print (score_alien(a3))


# #add an alien
# a1 = Alien(2,True, "Earth",12,"Tall")
# u1 = Universe("Star Wars")
# u1.add_alien(a1)

# u1.print_aliens()

# #read and print input file's contents
read= FileReader("../input.json")
# read.print_input_file()

data=read.read_file()

aliens=[] #container for classes
counter=0
for entry in data:
    a=Alien(entry["id"],entry["isHumanoid"],entry["originPlanet"],entry["age"], entry["physicalTraits"])
    aliens.append(a)

    print(counter,score_alien(a))
    counter+=1

# #print some features
# for alien in aliens:
#     print(alien.id,alien.originPlanet)


# #spacing
# for i  in range(3):
#     print("\n")

# #print every alien 
# for alien in aliens:
#     print (alien.id,alien.isHumanoid,alien.originPlanet,alien.age,alien.physicalTraits)


# #spacing
# for i in range(3):
#     print("\n")


# #filtering by even numbers
# for alien in aliens:
#     if alien.id % 2 ==0:
#         print((alien.id,alien.isHumanoid,alien.originPlanet,alien.age,alien.physicalTraits))




# create universes :

