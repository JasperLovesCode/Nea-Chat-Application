def Get_List(Username):
    Friend_List = []
    path = ('FILES/'+Username+".txt")
    counter = 1
    with open(path,"r",encoding="utf-8") as file:
        Data = file.readlines()
        while Data[counter] != "Friends:\n": # to stop once it reaches the friend list
            counter = counter + 1
        starting = counter + 1
        # the plus one it to make sure Friends:\n is not included in the friendlist
    x = 0
    while Data[starting] != "\n":
        
        if Data[starting] == "Messages:\n":
        #^^^ to make sure the string Messages is not included in the friend list
            break
        x = x + 1
        Friend_List.append(Data[starting])
        starting = starting + 1 
    file.close() #to close the file 
    i = 0
    List = [] # to be used as the correct list without the chr "\n"
    for i in range(0,len(Friend_List)):
        List.append(Friend_List[i].replace("\n", ""))
    string = ""
    for i in range(0,len(List)):
        string = (string+List[i]+" ")
    if string == "":
        return "Has no friends"
    return string 
