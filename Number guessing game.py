from guizero import *
import random
app = App(title = "حدس عدد",layout = "grid")
x = 8
text1 = Text(app,text = "chance:"+ str(x),grid = [0,1])
tbox1 = TextBox(app,grid = [5,3],height = 10,width = 10)
num = random.randint(0,100)
def changenum():
    global num
    global x
    x = 8
    text1.value = "chance:"+ str(x)
    num = random.randint(0,100)
def play_game():
    global x
    if x<0:
        text1.value = "chance: 0"
        text3.value = "you lost"
    elif not 0<=int(tbox1.value)<=100:
        text3.value = "The number must be between 0 and 100"
    elif int(tbox1.value) == num:
        text3.value ="correct"
    elif int(tbox1.value) > num:
        x = x-1
        if x == 0 :
            text1.value = "chance:" + str(x)
            text3.value ="you lost"
        else:
             text1.value = "chance:" + str(x)
             text3.value = "number is smaller"
    elif int(tbox1.value )< num:
        x = x-1
        if x == 0 :
            text1.value = "chance:" + str(x)
            text3.value = "you lost"
        else:
            text1.value = "chance:" + str(x)
            text3.value = "number is biger"

button1 = PushButton(app,text = "restart",command= changenum,grid  =[5,0])
button1.bg = "green"
text2 = Text(app,"                                                         ",grid = [0,6])
button2 =PushButton(app,text = "Enter",grid = [5,7],command = play_game)
button2.bg = "red"
text3 = Text(app,text = "None",grid = [5,8])




app.display()