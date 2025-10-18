import socket
import json
from datetime import datetime
#from SERVER_MAIN_LOGIN import
from SERVER_MAIN_ACCOUNTCREATION import CREATEFILE #
from SERVER_MAIN_LOGIN import LOGIN
from SERVER_MAIN_ADD_FRIENDS import ADD_FRIENDS
from SERVER_MAIN_FRIENDS_GET import Get_List
from SERVER_SEND_MESSAGE import Send_Message
from SERVER_MAIN_CHECK_MESSAGES import Check
#import every module specified in each file 
def Login(ARRAY_D,clientsocket):
    print("GOT TO LOG")
    Login_Suc= LOGIN(ARRAY_D[1],ARRAY_D[2])
    if Login_Suc == "Username or Password is incorrect":
        clientsocket.send(bytes("Login Unsuccessfull","utf-8"))
        #^ to inform the user that the connection was Unsuccessfull 
    if Login_Suc == True:
        print("SENDINGNOW")
        clientsocket.send(bytes("Login Successfull","utf-8"))
        #^ to inform the user that the connection was successfull
    else:
        print("NOTSENDINGNOW")
        clientsocket.send(bytes("Login Unsuccessfull","utf-8"))
        #^ to inform the user that the connection was Unsuccessfull
def Add_Friend(ARRAY_D,clientsocket):
    P2 = ARRAY_D[1]
    P3 = ARRAY_D[2]
    returned = ADD_FRIENDS(P2,P3)
    print("RETURNING IS", returned)
    if returned == "User does not exist":
        clientsocket.send(bytes("User does not exist","utf-8"))
    if returned == "Friend Added":
        clientsocket.send(bytes("Friend Added successfully","utf-8"))
        #sent to inform the user that the friend has been added 

def MESSAGE_HANDELLING(Message,clientsocket):
    P1 = Message.get("a") # split array of Message into its three data sets
    P2 = Message.get("b") # in order to be used in different functions
    P3 = Message.get("c")
    ARRAY_D = [P1,P2,P3] # recombind the input as is needed in some functions
    
    if P1 == "LOG": # check to see the code is equal to LOG
        Login(ARRAY_D,clientsocket)
        
    if P1 == "ACC":# check to see the code is equal to ACC
        CREATEFILE(P2,P3)
        clientsocket.send(bytes("Account Created Please Login","utf-8"))
        
    if P1 == "ADF":# check to see the code is equal to ADF
        Add_Friend(ARRAY_D,clientsocket)
        
    if P1 == "GFL":# check to see the code is equal to GFL
        print("GFL has started")
        List = Get_List(P2)
        if List == "Has no friends":
            clientsocket.send(bytes("User has no friends","utf-8"))
        else:
            print(List)
            clientsocket.send(bytes("SENDING_FRIEND_LIST","utf-8"))
            clientsocket.send(bytes(List,"utf-8"))
            
    if P1 == "MSG":# check to see the code is equal to MSG
        Returned = Send_Message(P2,P3)
        print(Returned)
        if Returned == "User does not exist":
            clientsocket.send(bytes("User does not exist","utf-8"))
            #used to inform the user that the user they inputted
            # does not exist 
        if Returned == "Message Sent":
            print("Sending")
            clientsocket.send(bytes("Message Sent","utf-8"))
            print("SENT")
        
    if P1 == "CHK":# check to see the code is equal to CHK
        Returned = Check(P2)
        print("Returned is",Returned)
        if Returned == "No Messages":
            print("Sending No Messages")
            clientsocket.send(bytes("No Message","utf-8"))
        if Returned[0] == "New_Message":
            clientsocket.send(bytes("SENDING MESSAGE","utf-8"))
            clientsocket.send(bytes(Returned[1],"utf-8"))
            
    if P1 == "LGO":# check to see the code is equal to LGO
        return True #this it break the while loop so the user can log out 
    
def DATA_MANAGEMENT(clientsocket):
    msg = clientsocket.recv(1024)
    print(msg.decode("utf-8"))
    DATA = json.loads(msg.decode("utf-8"))
    VARIBLE = MESSAGE_HANDELLING(DATA,clientsocket)
    if VARIBLE == True: # this is for when the user wants to log out
        return True
    
def MAIN():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #af_inet = ipv4, sock_stream
    s.bind(("136.244.69.25",49705))
    #^bind the ip and port so that all connections
    #^ can be sent towards this program 
    s.listen(5)
    print("Has Started to listen")
    msg = ""# an empty string ready to accept the data that will be sent by the client 
    now = datetime.now()
    DT = now.strftime("%H:%M:%S") #%d/%m/%Y 
    clientsocket, IPaddress = s.accept()
    #^ accept the income connection and store the variables
    print(f"Connection from {IPaddress}","-",DT)
    #print the connecting ip address along with the
    #^date and time 
    clientsocket.send(bytes("78HD*&£H(HDF(*AWSHRQ","utf-8")) #Conformation code to check
    while True:
        VARIBLE_2 = DATA_MANAGEMENT(clientsocket)
        if VARIBLE_2 == True:
            clientsocket.send(bytes("Log out Successfull","utf-8"))
            break #used when the client wnats  disconnect the client
    print("Active User Has Logged Out")
    s.close()
    #^close the connection making it open for a different connection
    MAIN()#restart the function 
MAIN()
