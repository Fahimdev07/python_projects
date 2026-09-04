print("Welcome to the student grade analyzer !")
data={}
sections=int(input("Enter the number of sections :"))
for i in range(sections):
    students =int(input("Enter the number of students :"))
    data[i+1]={}
    for y in range(students):
        data[i+1][y+1]={}
        name=input("Enter the name :") 
        maths=int(input("Eneter the maths marks :"))
        phy=int(input("Eneter the phy marks :"))
        chem=int(input("Eneter the chem marks :"))
        com=int(input("Eneter the computer marks :"))
        eng=int(input("Eneter the eng marks :"))
        data[i+1][y+1].update({"name":name,"maths":maths,"phy":phy,"chem":chem,
                         "com":com,"eng":eng})
 
class details:
    def __init__(self,name,maths,phy,chem,com,eng):
        self.name =name
        self.maths =maths
        self.phy = phy
        self.chem = chem
        self.com = com
        self.eng =eng

