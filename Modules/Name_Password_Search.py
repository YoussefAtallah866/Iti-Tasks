def Np_Search(l,name):
    for i in l:
        if i["name"]==name:
            print("ok "+name)
            password=input("Enre your password :")
            if i["password"]==password:
                print("Ok you will pass")
                break
            else:
                print("wrong password")   
                break 
        else:
            print("wrong name")  
            break  