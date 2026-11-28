#This program is design to display a card with information on it

#question for the user
name=input("Please enter your name:")
print()
programme=input("please enter the programme you offer : ")
print()
hometown=input("Please enter your hometown : ")
print()
hobby=input("Please enter your hooby : ")
print()
favourite_number=int(input("Please enter your favourite number : "))
print()
number=favourite_number**2
print(number)
print()

#The making of the card
border="+"+"-"*30 +"+"
print(border)
print(f'|{'Name :' + name:<30}| ')
print(f'|{' Programme :' + programme:<30}| ')
print(f'| { ' Hometown :' + hometown:<30} | ')
print(f'| {' Hobby :'+ hobby:<30}| ')
print(f'| {'Favourite Number :'+ favourite_number:<30}| ')
print(f'| { (favourite_number) +" squared is" (number):<30 }|')
print(border)
