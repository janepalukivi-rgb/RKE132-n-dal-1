#kirjuta programm, mis kusib kasutajalt eesnime ja tervitab teda

#algus
#Kusi kasutajalt eesnimi
#salvesta vaartus muutujasse first_name 
# valjasta tervitus: "Hello, <eesnimi>"
#lopp

#first_name= input("Enter your first name")
#print("Hello,"+ first_name+"!")

#f-string 

#print(f"Hello,{first_name}!")

first_name= input("Enter your first name")
sur_name= input("and surname")
print (f"Hello, {first_name}{sur_name}!")
#print("Hello,"+ first_name+sur_name+"!")
