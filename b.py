class parrot:
    species="bird"
    def __init__(self,n,a):
        self.name=n
        self.age=a


    def sing(self,song):
        print(self.name,"sings",song)
    
    def dance(self):
        print("Iam a",self.species,"my name is",self.name,",I like to dance at the age",self.age)

o1=parrot("Jojo",6)
o2=parrot("Mitu",8)

o1.sing("Happy")
o1.dance()

o2.sing("Hurrey")
o2.dance()
