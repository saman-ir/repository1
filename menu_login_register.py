from guizero import *
import os.path
import random

def register():

    if os.path.exists("e:\\"+tbox3.value+".txt") == True:
        text4.value = "you are already registered"
    else:
        file_register = open("e:\\"+tbox3.value+".txt","w")
        file_register.write(" name :"+str(tbox1.value)+" lastname:"+str(tbox2.value)+" username:" +str(tbox3.value))
        file_register_password = open("e:\\"+tbox3.value+"password"+".txt","w")
        file_register_password.write(str(tbox4.value))
        file_register.close()
        text4.value = "successfully registered"
        app1.visible = False
        app3.visible = True

def open_login():
    app1.visible = False
    app2.visible = True

def open_register():
        app1.visible = True
        app2.visible = False
def login():
    while True:
        if os.path.exists("e:\\"+tbox_log1.value+".txt") == True:
            file_password = open("e:\\"+tbox_log1.value+"password"+".txt","r")
            userpassword = file_password.read()
            file_password.close()
        else:
            text_log.value = "username not found"
            break
        if userpassword == tbox_log2.value:
            text_log.value = "welcome"
            app2.visible = False
            app3.visible = True
            break
        else:
            text_log.value = "password incorrect"
            break
#_____________________________________
app4 = App(title = "حدس عدد",layout = "grid",visible = False)
textg4= Text(app4,"                                                         ",grid = [0,1])
tboxg4 = TextBox(app4,grid = [5,3],height = 10,width = 10)
num = random.randint(0,100)
def changenum():
    global num
    num = random.randint(0,100)
def play_game():
    if not 0<=int(tboxg4.value)<=100:
        textg3.value = "The number must be between 0 and 100"
    elif int(tboxg4.value) == num:
        textg3.value ="correct"
    elif int(tboxg4.value) > num:
        textg3.value = "number is smaller"
    elif int(tboxg4.value )< num:
        textg3.value = "number is biger"

buttong1 = PushButton(app4,text = "restart",command= changenum,grid  =[5,0])
buttong1.bg = "green"
textg2 = Text(app4,"                                                         ",grid = [0,6])
buttong2 =PushButton(app4,text = "Enter",grid = [5,7],command = play_game)
buttong2.bg = "red"
textg3 = Text(app4,text = "None",grid = [5,8])
#________________________________________________________________
app5 = App(title = "odd or even",layout = "grid",visible = False)
def odd_or_even():
    numo1 = int(tboxo1.value)
    if (numo1%2)==0:
        texto1.value = "even"
    else:
        texto1.value = "odd"

tboxo1 = TextBox(app5,grid =[2,0])
buttono1 = PushButton(app5,text = "Enter",command = odd_or_even,grid = [2,1])
buttono1.bg = "yellow"
texto1 = Text(app5,text = "",grid =[2,2])
#_______________________________________________________________________________________________
#__________________________________________________________________________________________________________________
app6 = App(title = "سنگ;کاغذ;قیچی",layout = "grid",visible = False)

num_robot = random.randint(1,3)
player = ""
def rock():
    print(num_robot)
    global player
    player = "rock"
    if player == "rock" and robot == "rock":
        textrsp.value = "equal"
    elif player == "rock" and robot == "scissor":
        textrsp.value = "player win"
    elif player == "rock" and robot == "paper":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "rock":
        textrsp.value = "player win"
    elif player == "paper" and robot == "scissor":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "paper":
        textrsp.value = "equal"
    elif player == "scissor" and robot == "rock":
        textrsp.value = "robot win"
    elif player == "scissor" and robot == "paper":
        textrsp.value = "player win"
    elif player == "scissor" and robot == "scissor":
        textrsp.value = "robot win"


def paper():
    print(num_robot)
    global player
    player = "paper"
    if player == "rock" and robot == "rock":
        textrsp.value = "equal"
    elif player == "rock" and robot == "scissor":
        textrsp.value = "player win"
    elif player == "rock" and robot == "paper":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "rock":
        textrsp.value = "player win"
    elif player == "paper" and robot == "scissor":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "paper":
        textrsp.value = "equal"
    elif player == "scissor" and robot == "rock":
        textrsp.value = "robot win"
    elif player == "scissor" and robot == "paper":
        textrsp.value = "player win"
    elif player == "scissor" and robot == "scissor":
        textrsp.value = "robot win"


def scissor():
    print(num_robot)
    global player
    player = "scissor"
    if player == "rock" and robot == "rock":
        textrsp.value = "equal"
    elif player == "rock" and robot == "scissor":
        textrsp.value = "player win"
    elif player == "rock" and robot == "paper":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "rock":
        textrsp.value = "player win"
    elif player == "paper" and robot == "scissor":
        textrsp.value = "robot win"
    elif player == "paper" and robot == "paper":
        textrsp.value = "equal"
    elif player == "scissor" and robot == "rock":
        textrsp.value = "robot win"
    elif player == "scissor" and robot == "paper":
        textrsp.value = "player win"
    elif player == "scissor" and robot == "scissor":
        textrsp.value = "equal"


buttonrsp1 = PushButton(app6,text = "rock",grid = [0,1],command = rock)
buttonrsp1.bg = "red"
buttonrsp2 = PushButton(app6,text = "paper",grid = [2,1],command = paper)
buttonrsp3 = PushButton(app6,text = "scissor",grid = [4,1],command = scissor)
buttonrsp3.bg = "green"
if num_robot == 1:
    robot = "rock"
elif num_robot == 2:
    robot = "paper"
elif num_robot == 3:
    robot = "scissor"
textrsp = Text(app6,text = "None",grid = [2,3])

#----------------------------------------------------------------
app1 = App(title = "register",layout = "grid")
app2 = App(title = "login",layout = "grid",visible=False)
app3 = App(title = "menu",layout = "grid",visible = False )
#_________________________________
text_name1 = Text(app1,text = "name",grid = [0,1])
tbox1 = TextBox(app1,grid = [1,1],width = 20)
text_lname = Text(app1,text = "lastname",grid = [2,1])
tbox2 = TextBox(app1,grid = [3,1],width = 20)
user_name = Text(app1,text = "        user name",grid = [0,2])
tbox3 = TextBox(app1,grid = [1,2],width = 20)
password = Text(app1,text = "password",grid = [2,2])
tbox4 = TextBox(app1,grid = [3,2],width = 20)
text2 = Text(app1,text = "                     ",grid = [1,5])
button1 = PushButton(app1,text = "register",grid = [1,6],width = 15,command = register)
button1.bg = "green"
text3 = Text(app1,text = "             iran             ",grid = [1,7])
text3.text_color = "red"
button2 = PushButton(app1,text = "login",grid = [1,8],width = 15,command = open_login)
button2.bg = "red"
text4 = Text(app1,text = "  ",grid = [1,9])
#login window
text_username = Text(app2,text = "username",grid = [0,1])
tbox_log1= TextBox(app2,grid = [1,1],width = 20)
password_log = Text(app2,text = "password",grid = [2,1])
tbox_log2 = TextBox(app2,grid = [3,1],width = 20)
text_log = Text(app2,text = "",grid = [1,3])
button3 = PushButton(app2,text = "login",grid = [1,4],width = 15,command = login)
button3.bg = "green"
text5 = Text(app2,text = "             iran             ",grid = [1,5])
text5.text_color = "red"
button4 = PushButton(app2,text = "register",grid = [1,6],width = 15,command = open_register)
button4.bg = "red"
txt = Text(app3,text = "                   ",grid = [0,2])
txt1 = Text(app3,text = "  welcome    ",grid = [2,0])
def open_numberguessing():
    app4.visible = True
    app3.visible = False


button_numberguessing = PushButton(app3,text = "number guessing",grid = [1,2],command =  open_numberguessing)
button_numberguessing.bg = "green"
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def open_odd_or_even ():
    app3.visible = False
    app5.visible = True
button_odd_or_even = PushButton(app3,text = "odd or even",grid = [2,2],command = open_odd_or_even)
#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
def open_rick_scissor_paper():
    app3.visible = False
    app6.visible = True
button_rock_scissor_paper = PushButton(app3,text = "rock paper scissor",grid = [3,2],command = open_rick_scissor_paper)
button_rock_scissor_paper.bg = "red"




app1.display()
app2.display()
app3.display()
app6.display()