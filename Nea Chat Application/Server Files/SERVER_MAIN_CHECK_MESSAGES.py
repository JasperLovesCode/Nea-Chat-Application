def Check(Username):
    path = ('FILES/'+Username+".txt")
    # the path that tell the server where the program is stored 
    counter = 0
    with open(path,"r",encoding="utf-8") as file:
        Data = file.readlines()
        while Data[counter] != "Messages:\n":
            counter += 1
            #counter will tell use wher the phrase
            #Messages:\n is located and then the server
            # can use that positon in other parts of the code 
        On_line = counter
        print(Data[On_line])
        if Data[On_line+1] == "\n":
            return "No Messages"
            #retured when the user has no messages waiting for them 
        else:
            d = ("New_Message" , ("New_Message:"+" "+Data[On_line+1]))
            
            file.close()
            with open(path,"w",encoding="utf-8") as file:
                Data[On_line+1] = ""
                file.writelines(Data)
                #writing all the data to the file 
                file.close()
            return d
        
    
#FAFASDA = Check("Jasper")
#print(FAFASDA)
