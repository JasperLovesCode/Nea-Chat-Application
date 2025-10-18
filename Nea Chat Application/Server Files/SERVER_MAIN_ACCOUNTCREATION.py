import os 
def CREATEFILE(Username,Password):
    path = ('FILES/'+Username+".txt")
    if os.path.isfile(path) == True:# this part checks if there is already a file with that Username 
        FileExists = True
    else:
        with open(path,'w') as file: # this line is to create the file 
            for x in range(0,100):
                file.write("\n")
            file.close # to close the file making it avavible to be used later in different opperations 
        
    file = open(path,"r")
    Data = file.readlines()
    Data[0] = str(Username+":"+Password+"\n")
    Data[1] = str("\nFriends:")
    Data[2] = str("\nMessages:")
    file.close
    file = open(path,"w")
    file.writelines(Data)
    file.close()

#CREATEFILE("ogle=boleg","WOLAHAN")
