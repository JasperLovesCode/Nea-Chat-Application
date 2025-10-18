from SERVER_MAIN_CHECK_MESSAGES import Check
def LOGIN(Username,Password):
    path = ('FILES/'+Username+".txt") # this is to search for the username file inside the folder Files
    try:
        file = open(path,"r")
        FileExists = True
        #data = file.readliens()
        if FileExists == True:
            for line in file:
                if Username in line: # searches for the username in the file 
                    if Password in line: # searches for the password in the file 
                        return True
                    else:
                        return "Username or Password is incorrect"
    except:
        FileExists = False
        return False



