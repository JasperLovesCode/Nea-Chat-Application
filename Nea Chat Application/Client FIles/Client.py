from tkinter import *
from tkinter import scrolledtext
import socket
import time
import json
from NETWORKING import NetworkingT
from NETWORKING import TO_CONNECT
from NETWORKING import Close_Connection

class BASE():
    def __init__(self,window):
        self.window = window
        self.window.geometry("500x500") # setting the base geometry at 500x500
        self.window.configure(bg = "#6bdcff")#base background colour 
        self.window.resizable(False,False) #making it so all windows are unable to change sizes

class LOGIN_WINDOW(BASE):
    def __init__(self,window):
        BASE.__init__(self,window)# initializing self and window 
        print("WINDOW START")
        window.attributes('-alpha',1)
        self.window.geometry("500x500")
        self.window.title("LOGIN PAGE")
        self.LOGIN_FAIL = Label(text = "Inccorect username or password",font = ("Futura",13),bg = "#6bdcff",fg = "red")
        self.LOGIN_Label = Label(text = "Welcome Please Login",font = ("Futura",26),bg = "#6bdcff",fg = "white")
        self.LOGIN_Label.place(x = 85,y =20)
        self.LOGIN_Label_Username_WHITELIne = Label(relief = "solid",fg = "White",bg = "White",height = 1,width = 25)
        #^^^^ used to create a white line in the window to specify where the user should enter their data
        self.LOGIN_Label_Username_WHITELIne.place(x=150, y = 165)
        self.LOGIN_Label_Password_WHITELIne = Label(relief = "solid",fg = "White",bg = "White",height = 1,width = 25)
        self.LOGIN_Label_Password_WHITELIne.place(x=150, y = 235)
        self.LOGIN_Label_Username = Label(text= "Username",bg = "#6bdcff",fg = "white",font = ("",20))
        self.LOGIN_Label_Username.place(x=150,y =125)
        self.LOGIN_Label_Password = Label(text= "Password",bg = "#6bdcff",fg = "white",font = ("",20))
        self.LOGIN_Label_Password.place(x=150,y =200)
        #labels used to inform the user of certain things 
        #ENTRYS
        self.Entry_Username = Entry(bg = "#6bdcff",fg = "white",width = 30,relief = "flat") 
        self.Entry_Username.place(x = 150,y=164)
        self.Entry_Password = Entry(bg = "#6bdcff",fg = "white",width = 30,relief = "flat")  
        self.Entry_Password.place(x = 150,y=234)
        #BUTTONS
        self.Button_Submit = Button(text= "Submit",command=self.Submit)
        self.Button_Submit.place(x = 250,y=260)
        self.Button_Create_Account = Button(text = "Create Account",command=self.Switch_ACCOUNT_CREATION)
        self.Button_Create_Account.place(x = 152,y=260)

    def Switch_ACCOUNT_CREATION(self):
        self.LOGIN_FAIL.destroy()
        self.LOGIN_Label.destroy()
        self.LOGIN_Label_Username_WHITELIne.destroy()
        self.LOGIN_Label_Password_WHITELIne.destroy()
        try:
            self.LOGIN_Label_Border.destroy()
            #sometimes this varible is not initated so the try is so that if it doesn't exist it will not cause and error in the program 
        except:
            null ="" #place holder as there is no need for it do anything 
        self.LOGIN_Label_Username.destroy()
        self.LOGIN_Label_Password.destroy()
        self.Entry_Username.destroy()
        self.Entry_Password.destroy()
        self.Button_Submit.destroy()
        self.Button_Create_Account.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        CREATE_ACCOUNT(self.window) #this will run the CREATE_ACCOUNT class and pass self.window through

    def Switch_MAIN_MENU(self):
        self.LOGIN_FAIL.destroy()
        time.sleep(2)
        self.LOGIN_Label.destroy()
        self.LOGIN_Label_Username_WHITELIne.destroy()
        self.LOGIN_Label_Password_WHITELIne.destroy()
        try:
            self.LOGIN_Label_Border.destroy()
        except:
            null = ""
        self.LOGIN_Label_Username.destroy()
        self.LOGIN_Label_Password.destroy()
        self.Entry_Username.destroy()
        self.Entry_Password.destroy()
        self.Button_Submit.destroy()
        self.Button_Create_Account.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        MAIN_MENU(self.window,self.Username_DATA)

    def Submit(self):
        self.Username_DATA =  self.Entry_Username.get()
        self.Entry_Username.delete(0,END)
        self.Password_DATA =  self.Entry_Password.get()
        self.Entry_Password.delete(0,END)
        #self.DATA_TO_BE_SENT = ("LOG"+" "+self.Username_DATA+" "+self.Password_DATA)
        self.DATA_TO_BE_SENT = json.dumps({"a": "LOG", "b": self.Username_DATA, "c": self.Password_DATA})
        #self.DATA_TO_BE_SENT = json.dumps({"LOG",self.Username_DATA,self.Password_DATA})
        TO_CONNECT()
        Login_Suc = NetworkingT(self.DATA_TO_BE_SENT)
        if Login_Suc == True:
            self.Switch_MAIN_MENU()
        else:
            self.LOGIN_FAIL.place(x=125,y= 300)
            #placed when the user has inputed incorrect credentials
        
        
class CREATE_ACCOUNT(BASE):
    def __init__(self,window):# initializing self and window 
        BASE.__init__(self,window)
        self.window.configure(bg = "Black")
        self.window.title("Account Creation") # the title will be set to account creation 
        #LABELS
        self.Label_CREATEACCOUNT_Title = Label(window,text=("Sign up page"),bg = "Black", fg = "White" ,font=("Futura",24))
        self.Label_CREATEACCOUNT_Title.place(x=150,y=50)
        self.Label_CREATEACCOUNT_USERNAME = Label(window,text=("Please enter the username you would like to use:"),bg = "black",fg = "white",font=("Futura",13))
        self.Label_CREATEACCOUNT_USERNAME.place(x=25 , y = 100)
        self.Label_CREATEACCOUNT_PASSWORD = Label(window,text=("Please enter the password you would like to use:"),bg = "black",fg = "white",font=("Futura",13))
        self.Label_CREATEACCOUNT_PASSWORD.place(x=25 , y = 160)
        self.Label_CREATEACCOUNT_PASSWORD_CONFIRM = Label(window,text=("Please confirm your password"),bg = "black",fg = "white",font=("Futura",13))
        self.Label_CREATEACCOUNT_PASSWORD_CONFIRM.place(x=25 , y = 215)
        self.Label_CREATEACCOUNT_SuccesorFailure = Label(text = "",bg = "black",fg = "red",font=("Futura",13))
        self.Label_CREATEACCOUNT_SuccesorFailure.place(x = 25, y = 300)
        #labels used to inform the user of certain things
        #ENTRYS
        self.ENTRY_CREATEACCOUNT_USERNAME_ENTRY = Entry(width = 59,)
        self.ENTRY_CREATEACCOUNT_USERNAME_ENTRY.place(x=26 , y = 125)
        self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY = Entry(width = 59,)
        self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY.place(x=26 , y = 185 )
        self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY = Entry(width = 59,)
        self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY.place(x=26 , y = 240 )
        #Entries used to allow the user to enter information
        #BUTTONS
        self.Button_Submit = Button(text="Submit ", width = 13,height = 1,bg="black",fg = "white",command = self.SUBMIT)
        self.Button_Submit.place(x = 150,y=400)
        self.Button_Cancel = Button(text="Cancel! ", width = 13,height = 1,bg="black",fg = "white",command = self.CANCEL)
        self.Button_Cancel.place(x= 50,y=400)
        #buttons so the user can interact with certain modules that are required to
        #move along in the program


    def SUBMIT_CON(self):
        self.window.title("Confirm Account")
        self.Button_Submit.destroy()
        self.Button_Cancel.destroy()
        self.Label_CREATEACCOUNT_Title.destroy()
        self.Label_CREATEACCOUNT_USERNAME.destroy()
        self.Label_CREATEACCOUNT_PASSWORD.destroy()
        self.Label_CREATEACCOUNT_PASSWORD_CONFIRM.destroy()
        self.ENTRY_CREATEACCOUNT_USERNAME_ENTRY.destroy()
        self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY.destroy()
        self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        self.window.configure(bg = "#6bdcff")
        #used to set the background colour
        self.window.geometry("300x250")
        #used to change the geometry 
        self.SC_CON = Label(text = "Please Confirm Account creation",font = ("Futura",13),bg = "#6bdcff",fg = "black")
        self.SC_CON.place(x=40,y=10)
        self.SC_User = Label(text = ("Username:",self.Username_DATA),font = ("Futura",13),bg = "#6bdcff",fg = "black")
        self.SC_User.place(x= 50,y = 75)
        star = ""
        #star is used in order to hide the users password when they are confirming account creation 
        for i in range(0,len(self.Password_DATA)):
            star = (star+("*"))
        self.SC_pass = Label(text = self.Password_DATA,font = ("Futura",13),bg = "#6bdcff",fg = "black")
        self.SC_User.place(x= 50,y = 75)
        self.SC_HIDE_PASS = Label(text = ("Password:",star),font = ("Futura",13),bg = "#6bdcff",fg = "black")
        self.SC_HIDE_PASS.place(x= 50,y = 125)
        self.SC_SHOW_PASS = Label(text = ("Password:",self.Password_DATA),font = ("Futura",13),bg = "#6bdcff",fg = "black")
        #BUTTONS
        self.SC_SHOW_PASS_B = Button(text = "Show Password",command = self.SHOW_PASS)
        self.SC_SHOW_PASS_B.place(x = 50,y = 150)
        self.SC_HIDE_PASS_B = Button(text = "Hide Password",command = self.HIDE_PASS)

        self.Button_Submit = Button(text="Confirm ", width = 13,height = 1,bg="black",fg = "white",command = self.Confirm)
        self.Button_Submit.place(x = 150,y=200)
        self.Button_Create_Account = Button(text="back ", width = 13,height = 1,bg="black",fg = "white",command = self.BACK)
        self.Button_Create_Account.place(x= 50,y=200)
    def BACK(self):
        self.SC_pass.destroy()
        self.SC_User.destroy()
        self.SC_HIDE_PASS.destroy()
        self.SC_SHOW_PASS.destroy()
        self.SC_SHOW_PASS_B.destroy()
        self.SC_HIDE_PASS_B.destroy()
        self.Button_Submit.destroy()
        self.Button_Create_Account.destroy()
        self.SC_CON.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        CREATE_ACCOUNT(window)

    def Confirm(self):
        self.DATA_TO_BE_SENT = json.dumps({"a": "ACC", "b": self.Username_DATA, "c": self.Password_DATA})
        NetworkingT(self.DATA_TO_BE_SENT) #use the self.DATA_TO_BE_SENT in the NeworkingT module 
        self.SWITCH_MENU() #run the SWITCH_MENU module 
        
    def SWITCH_MENU(self):
        self.Label_CREATEACCOUNT_SuccesorFailure.destroy()
        self.SC_pass.destroy()
        self.SC_User.destroy()
        self.SC_HIDE_PASS.destroy()
        self.SC_SHOW_PASS.destroy()
        self.SC_SHOW_PASS_B.destroy()
        self.SC_HIDE_PASS_B.destroy()
        self.Button_Submit.destroy()
        self.Button_Create_Account.destroy()
        self.SC_CON.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        LOGIN_WINDOW(window)

    def SHOW_PASS(self):
        self.SC_HIDE_PASS.place_forget()
        self.SC_HIDE_PASS_B.place(x = 50,y = 150)
        self.SC_SHOW_PASS_B.place_forget()
        self.SC_SHOW_PASS.place(x= 50,y = 125)
        #used to switch the displayed data from the hidden asterix to the real password
    def HIDE_PASS(self):
        self.SC_SHOW_PASS.place_forget()
        self.SC_SHOW_PASS_B.place(x = 50,y = 150)
        self.SC_HIDE_PASS_B.place_forget()
        self.SC_HIDE_PASS.place(x= 50,y = 125)
        #used to switch the displayed data from the shown password to the hidden asterix
    def CANCEL(self):
        self.Label_CREATEACCOUNT_SuccesorFailure.destroy()
        self.Label_CREATEACCOUNT_Title.destroy()
        self.Label_CREATEACCOUNT_USERNAME.destroy()
        self.Label_CREATEACCOUNT_PASSWORD.destroy()
        self.Label_CREATEACCOUNT_PASSWORD_CONFIRM.destroy()
        self.ENTRY_CREATEACCOUNT_USERNAME_ENTRY.destroy()
        self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY.destroy()
        self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY.destroy()
        self.Button_Submit.destroy()
        self.Button_Cancel.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        LOGIN_WINDOW(self.window)
        #used to run the class login window 
        
    def SUBMIT(self):
        Pass_Match = False
        self.Username_DATA = self.ENTRY_CREATEACCOUNT_USERNAME_ENTRY.get()
        self.Password_DATA = self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY.get()
        self.ENTRY_CREATEACCOUNT_PASSWORD_ENTRY.delete(0,END)
        self.Password_Confirm_DATA = self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY.get()
        self.ENTRY_CREATEACCOUNT_PASSWORD_CONFIRM_ENTRY.delete(0,END)
        if self.Password_Confirm_DATA == self.Password_DATA:
            Pass_Match = True
        if Pass_Match == True:
            TO_CONNECT()
            self.SUBMIT_CON()
        if Pass_Match == False:
            self.Label_CREATEACCOUNT_SuccesorFailure.configure(text ="Passwords do not match")
            #update to show the user that the passwords they entered does not match 
    

class MAIN_MENU(BASE):
    def __init__(self,window,Username_DATA):
        self.Username_DATA = Username_DATA
        BASE.__init__(self,window)
        self.window.title("Main Menu")
        self.window.geometry("750x500")
        #Dropdown
 
        self.st = scr=scrolledtext.ScrolledText(height = 23,width = 63)
        self.st.place(x=225,y=45)
        self.st.config(state = "disabled")
        self.st.yview("end")
        self.clicked = StringVar()
        self.clicked.set("Friends List")
        #Labels
        self.LABEL_Recipipent = Label(text="Please select a friend",font = ("Futura",13),bg = "#6bdcff",fg = "white")
        self.LABEL_Recipipent.place(x=275,y=20)
        self.LABEL_Menu_WELCOME = Label(text = ("Welcome",self.Username_DATA),relief='flat',font = ("Futura",20),bg = "#6bdcff",fg = "white")
        self.LABEL_Menu_WELCOME.place(x = 10,y = 10)
        
        #ENTRYS
        self.ENTRY_Message = Entry(width = 45,font = 20)
        self.ENTRY_Message.place(y = 415,x = 225,height = 55)
        #BUTTON
        self.BUTTON_GET_REFRESH = Button(text = "Refresh",width = 7,height = 2,command=self.Refresh,bg = "#6bdcff",fg = "white")
        self.BUTTON_GET_REFRESH.place(x=580,y=4)
        self.BUTTON_LOG_OUT = Button(text = "Log Out",width = 14,height = 2,command=self.LOG_OUT,bg = "#6bdcff",fg = "white")
        self.BUTTON_LOG_OUT.place(x=640,y=4)
        self.BUTTON_Send = Button(text = "Send",width = 14,height = 3,command = self.SEND)
        self.BUTTON_Send.place(y = 415,x = 634)
        self.BUTTON_ADD_FRIEND = Button(text = "Add New Friends",width = 20, height = 1, command = self.switch_to_add_friends)
        self.BUTTON_ADD_FRIEND.place(x = 25, y = 450)
        self.BUTTON_GET_FRIENDS_LIST = Button(text = "Get Friends list",width = 20, height = 1, command = self.GFL)
        self.BUTTON_GET_FRIENDS_LIST.place(x=5,y=50)

    def GFL(self): # this function is to get the friend list when the user clicks the button
        self.DATA_F = (json.dumps({"a": "GFL", "b": self.Username_DATA, "c": ""}))
        #Friends_List = ["Admin","Erin"]
        self.Friends_List = NetworkingT(self.DATA_F)
        self.BUTTON_GET_RECIPIENT = Button(text = "Select",width = 7,height = 1,command=self.Drop_Get,bg = "#6bdcff",fg = "white")
        self.DROP_Friend = OptionMenu(window,self.clicked,*self.Friends_List)
        self.BUTTON_GET_FRIENDS_LIST.place_forget()
        self.BUTTON_GET_RECIPIENT.place(x=110,y=50)
        self.DROP_Friend.configure(activeforeground = "#6bdcff")
        self.DROP_Friend.place(x=5,y=50)
        


        
    def Refresh(self):
        self.DATA_R = (json.dumps({"a": "GFL", "b": self.Username_DATA, "c": ""}))
        self.DATA_M = (json.dumps({"a": "CHK", "b": self.clicked.get(), "c": ""}))
        self.Friend_List = NetworkingT(self.DATA_R)
        self.New_message = NetworkingT(self.DATA_M)
        if self.New_message == "No Message":
            print("No New Messages")
        else:        
            Split = self.New_message.split()
            temp = Split[1]
            temp_Array = []
            self.string = ""
            for i in range(0,len(temp)):
                temp_Array.append(temp[i].replace("_", " "))
            #used to replace all the _ with space as the way the file is worked with in the server
            #replaces all the space with _ and now the client need that proccessed to be reversed 
            for i in range(0,len(temp_Array)):
                self.string = self.string+temp_Array[i]
            #^used to reform the correct string 
            self.st.config(state = "normal") # enable the scrolltext box to be edited 
            self.st.insert("end",("\n"))
            self.st.insert("end",(Split[0]+":",self.string))
            self.st.config(state = "disabled")# disable the scrolltext box to be edited 

    def Drop_Get(self):
        self.LABEL_Recipipent.configure(text = ("Messaging",str(self.clicked.get())))
        #collect data from the drop down menu and store in the variable 

    def LOG_OUT(self):
        self.DATA_L = (json.dumps({"a": "LGO", "b": self.Username_DATA, "c": ""}))
        LOG_SUC = NetworkingT(self.DATA_L)
        Close_Connection("Close Connection")
        if LOG_SUC == True:
        #if the message recieved from the server is that the user has been
        #successfully logged out the the program should attempt to quit
            quit()
        

    def switch_to_add_friends(self):
        self.LABEL_Recipipent.destroy()
        self.BUTTON_GET_FRIENDS_LIST.destroy()
        try:
            self.DROP_Friend.destroy()
            self.BUTTON_GET_RECIPIENT.destroy()
        except:
            null = ""
        self.st.destroy()
        self.LABEL_Menu_WELCOME.destroy()
        self.ENTRY_Message.destroy()
        self.BUTTON_Send.destroy()
        self.BUTTON_ADD_FRIEND.destroy()
        #destory all useless widgets 
        self.ADD_FRIENDS()

    def ADD_FRIENDS(self):
        self.window.title("Add Friends")
        self.window.geometry("300x150")
        self.LABEL_F_OUTCOME = Label(text = "",font = ("Futura",13),bg = "#6bdcff",fg = "white")
        self.LABEL_F_Username = Label(text = "Please enter the username",font = ("Futura",13),bg = "#6bdcff",fg = "white")
        self.LABEL_F_Username.place(x = 20,y =10) 
        self.ENTRY_F_Username = Entry(width = 25,font = 20)
        self.ENTRY_F_Username.place(x = 20 , y = 40)
        self.BUTTON_F_Submit = Button(text = "Submit",width = 10, height = 1, command = self.F_Submit)
        self.BUTTON_F_Submit.place(x= 100, y = 65)
        self.BUTTON_F_Cancel = Button(text = "Cancel",width = 10, height = 1, command = self.F_Cancel)
        self.BUTTON_F_Cancel.place(x = 20, y = 65)
        self.BUTTON_F_Return = Button(text = "Return",width = 10, height = 1, command = self.Return)
        
        
    def F_Cancel(self):
        self.LABEL_F_OUTCOME.destroy()
        self.LABEL_F_Username.destroy()
        self.ENTRY_F_Username.destroy()
        self.BUTTON_F_Submit.destroy()
        self.BUTTON_F_Cancel.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        MAIN_MENU(window,self.Username_DATA)
    def Return(self):
        self.BUTTON_F_Return.destroy()
        self.LABEL_F_OUTCOME.destroy()
        self.LABEL_F_Username.destroy()
        self.ENTRY_F_Username.destroy()
        self.BUTTON_F_Submit.destroy()
        self.BUTTON_F_Cancel.destroy()
        #^^^^^will destroy all the specifed widgets in the window
        MAIN_MENU(window,self.Username_DATA)
        
    def F_Submit(self):
        self.Friend_Username = self.ENTRY_F_Username.get() #takes the data from the entry and stores it in the variable 
        print(self.Friend_Username)
         # please remove this and make it so the User is the one the user logged in with 
        self.ADD_FRIEND = json.dumps({"a": "ADF", "b": str(self.Username_DATA), "c": str(self.Friend_Username)})
        print("JSON STUFF DID WORK BUT\n",self.ADD_FRIEND)
        ADDED = NetworkingT(self.ADD_FRIEND)
        if ADDED == True:
            self.BUTTON_F_Cancel.destroy()
            self.BUTTON_F_Cancel.destroy()
            self.LABEL_F_OUTCOME.configure(text = "Friend Added")
            self.LABEL_F_OUTCOME.place(x = 20,y = 100)
            self.BUTTON_F_Return.place(x= 100, y = 65)
        if ADDED == False:
            self.LABEL_F_OUTCOME.configure(text = "User Does not exist please try again")
            #^^^^ will change the label to inform the user that the entered usernames does not exit 
            self.LABEL_F_OUTCOME.place(x = 20,y = 100)


    def SEND(self):
        Recipient = "FIX THIS" # this will be to the friend the user has selected to send the message too 
        Message_Sent = True # this will be delete as this varible will only be set to true if the message is sent off to the server 
        self.Message = self.ENTRY_Message.get()
        #self.MESSAGE_TO_BE_SENT = json.dumps({"a": "MSG", "b": str(self.clicked), "c": str(self.Message)})
        #Message = (Sender+" "+mes)
        self.Full_Message = (self.Username_DATA+" "+self.Message)
        self.MESSAGE_TO_BE_SENT = json.dumps({"a": "MSG", "b": self.clicked.get(), "c": str(self.Full_Message)})
        self.ENTRY_Message.delete(0,END)
        print(self.MESSAGE_TO_BE_SENT)
        SNT = NetworkingT(self.MESSAGE_TO_BE_SENT)
        if SNT == "Message Sent":
            self.st.config(state = "normal")
            self.st.insert("end",("\n"))
            self.st.insert("end",("YOU:",self.Message))
            self.st.config(state = "disabled")
            print("Message Sent")
        
#############MAIN#################
window = Tk()

#CONNECTING(window)
login_window = LOGIN_WINDOW(window)
#AIN_MENU(window,"pizza")
#CREATE_ACCOUNT(window)
window.mainloop()
