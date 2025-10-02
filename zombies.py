print ("You need to find out how many Zombies are out there, is it safe to go outside?")

num = int(input("How many zombies are there?"))
slope = int(input("How many people get infected by one zombie everyday?"))
time = int(input("How much time, in days has passed sense your teacher was infected?"))

zom = (num + (slope * time)) 
print ("The number of Zombies in alive.. or i mean dead is", zom,)