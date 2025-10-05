from guizero import *
app =App(title  = "تبدیل سلسیوس به فارنهایت",layout = "grid")
tboxs = TextBox(app,grid = [0,1])
tboxs.bg = "gray"
text = Text(app,grid = [1,1] ,text = ":درجه بر حسب سلسیوس")
text.bg = "red"
text1 = Text(app,grid = [1,2],text = "")
def s_to_f():
    c = (float(tboxs.value)*1.8)+32
    text1.value = str(c)
buttons = PushButton(app,grid = [0,2],command = s_to_f)
app.display()