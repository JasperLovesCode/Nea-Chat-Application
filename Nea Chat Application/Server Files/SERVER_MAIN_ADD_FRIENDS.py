import os 
def ADD_FRIENDS(Username,Friend_Name):
    path_F = ('FILES/'+Friend_Name+".txt")#this is the path for the 
    if os.path.isfile(path_F) == True:# this part checks if there is already a file with that Username 
        FileExists = True
    else:
        FileExists = False
        return "User does not exist"
    if FileExists == True:
        path = ('FILES/'+Username+".txt")
        counter = 1
        with open(path,"r",encoding="utf-8") as file:
            Data = file.readlines()
            for line in file:
                if "Friends:" in line:
                    break
                counter += 1
        file.close()
        file = open(path,"w",encoding="utf-8")
        Data[counter+1] = str("Friends:"+"\n"+Friend_Name+"\n")
        file.writelines(Data)
        file.close()
        return "Friend Added"
    else:
        return "User does not exist"

