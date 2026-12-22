d={}
while True:
    print("Please Select an Option :")
    print(" 1.Add \n 2.Search \n 3.Delete \n 4.Show \n 5.Exit")
    o=input("Enter Choice :")
    if o=='1':
        k=input("Enter Key :")
        v=input("Enter Value :")
        d[k]=v
        print("Record Added")
    elif o=='2':
        k=input("Enter key of value to search :")
        if k in d:
            print("Value:",d[k])
        else:
            print("Key not present")
    elif o=='3':
        k=input("Enter key of value to delete :")
        if k in d:
            del d[k]
            print("Record Deleted")
        else:
            print("Key not present")
    elif o=='4':
        if len(d) == 0:
            print("Dictionary is empty")
        else:
            print("Key\tValue")
            for k in d:
                print(k, "\t", d[k])
    elif o=='5':
        break
    else:
        print("Enter Valid Option")
