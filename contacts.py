contacts={}
while True:
    print("\n1.Add Contact")
    print("2.View contact")
    print("3.Search contact")
    print("4.Delete contact")
    print("5.Exit contact")
    choice=input("Enter Your Choice: ")
    if choice=="1":
        name=input("Name: ")
        phone=input("phone No: ")
        contacts[name]=phone
        print("Contact added!")
    elif choice=="2":
        for n,p in contacts.items1():
            print(n,"->",p)
    elif choice=="3":
        n=input("Name to search: ")
        print(contacts.get(n,"Not found"))
    elif choice=="4":
        n=input("Name to delete:")
        if n in contacts:
            del contacts[n]
            print("Deleted")
        else:
            print("Not found")
    elif choice=="5":
        break
