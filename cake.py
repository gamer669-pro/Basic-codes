while True:
     flour_count= int(input("please tell the number of flour available."))
     sugar_count= int(input("please tell the number of sugar available."))
     if flour_count and sugar_count >0 :
        break
     else:
        print("please enter an appropriate value.")
        continue
FLOUR_PER_CAKE = 2
SUGAR_PER_CAKE = 1
flour= flour_count//FLOUR_PER_CAKE
sugar= sugar_count//SUGAR_PER_CAKE


cake= min(flour, sugar)

flour_left= flour_count- (cake*FLOUR_PER_CAKE)
sugar_left= sugar_count- (cake*SUGAR_PER_CAKE)
 
print(f"cake {cake} flour left {flour_left} sugar left {sugar_left} ")

 





