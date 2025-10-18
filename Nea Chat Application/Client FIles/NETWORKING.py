import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
def TO_CONNECT():
    try:
        print("Has started to connect")
        s.connect(("136.244.69.25",49705))
        #^the IP address and port number of the server
        Connected = True
        msg = s.recv(1024) #the 1024 is the buffer
        print(msg.decode("utf-8"))
        return msg
    except:
        Connected = False
        #will return if the connection is establised 
def NetworkingT(DATA_A):
    try:
        Data = ""
        s.send(bytes(DATA_A,"utf-8"))
        #^ 
        print("SENT",DATA_A)
        while Data == "":
            Message = s.recv(1024)
            #^waiting for the server to send a response
            Data = Message.decode("utf-8")
            #^Used to decode the message
            if Data == "Login Successfull":
                return True
            if Data == "Login Unsuccessfull":
                return False
            #used to inform the user that the
            #credentials are incorrect
            if Data == "Log out Successfull":
                return True
            #used to tell the client program
            #that the server has logged the account out 
            if Data == "Friend Added successfully":
                return True
            if Data == "User does not exist":
                return False
                #used when the user does not exist
                # in the folder FILES on the server
            if Data == "SENDING_FRIEND_LIST":
                print("Waiting for list")
                list = s.recv(1024)
                Friend_L = list.decode("utf-8")
                Friend_List = Friend_L.split()
                print(Friend_List)
                return Friend_List
                #friends list will be in the format of an array
                #as it will be use in the dropdown menu
                #and those use arrays as a input
            if Data == "SENDING MESSAGE":
                print("Waiting for Message")
                list = s.recv(1024)
                #^waiting for the users message
                Message_L = list.decode("utf-8")
                if Message_L == "No Messages":
                    return "No Messages"
                    #^ Used to return when there
                    #^ are no new messages
                Message = Message_L.split()
                MSG = (Message[1]+" "+Message[2])
                #^ the message has to reconstructed as the
                #^ Underscores need to be replaced with spaces 
                return MSG
            if Data == "No Message":
                return "No Message"
                #^ Used to return when there
                    #^ is no message
            if Data == "User has no friends":
                return "User has no friends"
            #^Used when the user has no Friends in there
            #friends list
            if Data == "Message Sent":
                return "Message Sent"
            #confirming to the GUI that the message hase been sent
            #and that is can update the scroll textbox
            print(Data)
            #^prined to show what data has been recieved 
    except:
        NetworkingT(DATA_A)
def Close_Connection(DATA_C):
    #^this code is used when the user wishes to logout
    if DATA_C == "Close Connection":
        print("attempting to close")
        s.close()
