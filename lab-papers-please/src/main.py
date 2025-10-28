from universe import Universe
from alien import Alien
from read_file import FileReader
a1 = Alien(2,True, "Earth",12,"Tall")
u1 = Universe("Star Wars")
u1.add_alien(a1)

u1.print_aliens()


read= FileReader("../input.json")
read.print_input_file()


