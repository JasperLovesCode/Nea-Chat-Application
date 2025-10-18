import os
def Send_Message(Recipient,Message):
    path_F = ('FILES/'+Recipient+".txt")#this is the path for the files
    if os.path.isfile(path_F) == True:
        # this part checks if there is already a file with that Username 
        FileExists = True
    else:
        FileExists = False
        return "User does not exist"
    #used to return when the user does have a file
    if FileExists == True:
        file = open(path_F,"r")
        Content = file.readlines()
    # content is equal to all the data in the file
    # and will convert it into an array with each
    #line being a new data set 
        x = 0
        while Content[x] != "Messages:\n":
            x = x + 1
        #x is used to find which line the messages is on 
        file.close()
        file = open(path_F,"w",encoding="utf-8")
        Mess_Man = []
        string = ""
        count = 0
        print(Mess_Man)
        for i in range(0,len(Message)):
            if count == 0 and Message[i] == " ":
                count = count + 1
                Mess_Man.append(Message[i])
            else:
                Mess_Man.append(Message[i].replace(" ", "_"))
#^ replaces all the spaces with _ as in later string manipulation
# the program will split the data and will see any space as a new
#array input, the underscore is to prevent this 
        for i in range(0,len(Mess_Man)):
            string = (string+Mess_Man[i])
        #used to bring the data back into a useable 
        print(string)
        try:
            if Content[x+1] == "\n" or "":
                       Content[x+1] = str(string)
            else:
                Content[x+1] = (Content[x+1]+string)
        except:
            Content.append(string)
        file.writelines(Content)
        file.close()
        return "Message Sent"

