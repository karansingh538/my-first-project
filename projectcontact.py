contacts= {}
 
def add_contact():
    name = input("enter name:")
    number=input("enter number:")
    contacts[name] = number
    print("contact added")

def show_contacts():
    for name in contacts:
        print(name,":",contacts[name])

while True:
    print("\n1 add contact")
    print("2 show contacts")
    print("3 exit")

    choice=input("enter choice:")

    if choice=="1":
        add_contact()
    elif choice=='2':
        show_contacts()
    elif choice=="3":
        break        


