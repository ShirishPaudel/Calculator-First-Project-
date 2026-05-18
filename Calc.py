
from tkinter import *
root = Tk()
root.title("Calculator")

#global variables
res = 0
Calculation =""
operators_used = []
equations= []


# fuction to help identify numbers and operators
def print_this(a):
    global Calculation
    print(Calculation)
    if(a == "cls"):
        text_update("Waiting...")
        equations.clear()
        operators.clear()
    else:
        if(a == "back"):
            Calculation = Calculation[:len(Calculation)-1]
            text_update(Calculation)
        else:
            Calculation = Calculation + a
            text_update(Calculation)

#Display Update function
def text_update(a):
    textvar.set(a)

#Choose operators
def choose_op(x):
    match x:
        case 1:
            return "+"
        case 2:
            return "-"
        case 3:
            return "X"
        case 4:
            return "/"
        case 5:
            return "("
        case 6:
            return ")"
        case 7:
            return "^"
        case 8:
            return "back"

#Syntax Error
def error():
    global Calculation
    error = False
    prev_index = -1
    for x in Calculation:
        prev_index +=1
        if(x not in numbers and x not in operators[5:7]):
            if(x == Calculation[-1]):
                error = True
            else:
                #print(prev_index)
                next_str = Calculation[prev_index + 1]
                if((next_str not in numbers and next_str not in operators[5:7])):
                    error = True
    return error
        
def for_bracket(string):
    string = str(string)
    opn_index = 0
    counter = 0
    cls_index = 0
    next = ""
    final_string=string
    if("(" not in string):
        final_string = separate_and_calculate(string)
    else:
        while(counter<len(string)):
            i = string[counter]
            if(i == "("):
                open_c = 0
                opn_index = counter
                found = False
                for cls_exp in range(opn_index, len(string)):
                    if string[cls_exp] == "(":
                        open_c += 1
                    elif string[cls_exp] == ")":
                        if open_c > 1:
                            open_c -= 1
                        else:
                            cls_index = cls_exp
                            break
                next=string[opn_index+1:cls_index]
                break
            counter += 1
        if(next != ""):
            final_string = separate_and_calculate(string[0:opn_index]+str(for_bracket(next))+ string[cls_index+1:])
        else:
            final_string = separate_and_calculate(string)
    return positify_and_finalize(final_string)

def separate_and_calculate(string):
    local_string = string
    i = 0
    while i < len(local_string):
            if (local_string[i] == "^"):
                opn_base = i - 1
                while(opn_base>=0 and local_string[opn_base] not in operators ):
                    opn_base -=1
                opn_base+=1
                base = float(local_string[opn_base:i])
                cls_exp = i+1
                while(cls_exp<len(local_string) and local_string[cls_exp] not in operators ):
                    cls_exp +=1
                exp = float(local_string[i+1:cls_exp])
                result = base ** exp
                local_string = local_string[:opn_base] + str(result) + local_string[cls_exp:]
                i = 0
                continue
            i +=1
    i = 0
    while i < len(local_string):
            if (local_string[i] == "/"):
                opn_base = i - 1
                while(opn_base>=0 and local_string[opn_base] not in operators ):
                    opn_base -=1
                opn_base+=1
                base = float(local_string[opn_base:i])
                cls_exp = i+1
                while(cls_exp<len(local_string) and local_string[cls_exp] not in operators ):
                    cls_exp +=1
                exp = float(local_string[i+1:cls_exp])
                result = base/exp
                local_string = local_string[:opn_base] + str(result) + local_string[cls_exp:]
                i = 0
                continue
            i +=1
    i = 0
    while i < len(local_string):
            if (local_string[i] == "X"):
                opn_base = i - 1
                while(opn_base>=0 and local_string[opn_base] not in operators ):
                    opn_base -=1
                opn_base+=1
                base = float(local_string[opn_base:i])
                cls_exp = i+1
                while(cls_exp<len(local_string) and local_string[cls_exp] not in operators ):
                    cls_exp +=1
                exp = float(local_string[i+1:cls_exp])
                result = base*exp
                local_string = local_string[:opn_base] + str(result) + local_string[cls_exp:]
                i = 0
                continue
            i +=1
    return local_string


def positify_and_finalize(string):
    counter= 0
    final_result = 0.0
    #print(list1)
    if(len(string)<1):
         return 0.0
    for i in range(len(string)):
        if(string[i] in operators[0:2] and i>0):
            add = float(string[counter:i])
            final_result += add
            counter = i
    final_result += float(string[counter:])
                #print(list1[cc])
    return final_result

#Generate Output
def output():
    global Calculation
    global res
    if (error()):
        text_update("Syntax Error!")
        return
    if(res != 1):
        global Calculation
        Calculation = str(for_bracket(Calculation))
        text_update(Calculation)
        equations.clear()
        operators_used.clear()

    res = 0



#MAIN UI#
#Major Variables#
operators = ["+","-","X","/","^",")","("]
numbers=["1","2","3","4","5","6","7","8","9","0"]
x_cords = 500
normal_width=50
normal_height=90
y_cords=200
display_height=60
op_per_row = (len(operators)+1)/2
num_per_row = 3
display_width_factor = op_per_row + num_per_row + 1

#Display Frame UI
Display = Frame(root,bg = "lightgrey",bd=3,relief = "sunken",)
Display.place(x= (x_cords+normal_width),y=(y_cords-display_height),width=normal_width*display_width_factor, height=display_height,)
textvar = StringVar(value="Waiting...")
Dis = Label(Display, text="",textvariable=textvar, bg="lightgrey")
Dis.pack(pady=10)

#NumbersUI

for i in range(10):
    a = Button(root,text=i,font=("",15,"bold"),)
    c = Button(root, text="CLS",font=("",15,"bold"),command= lambda x="cls": print_this(x))
    dot = Button(root,text=".",font=("",15,"bold"),command= lambda x=".":print_this(x))
    a.config( command= lambda x=i: print_this(str(x)))
    deter = 0
    if(i==0):
        a.config(font=("",15,"bold"))
        a.place(x=x_cords+normal_width*4,y=y_cords,height=normal_height,width=normal_width)
        c.place(x=x_cords+normal_width*4,y=y_cords+normal_height*2,height=normal_height,width=normal_width)
        dot.place(x=x_cords+normal_width*4,y=y_cords+normal_height,height=normal_height,width=normal_width)
    else:
        if(i%3==0):
            deter = 3
        a.place(x=(x_cords+(i%3)*normal_width + normal_width*deter),y=(y_cords + normal_height*(int(i/3)- deter*1/3 )),height=90, width=normal_width)


#OperatorsUI
for i in range(1,9):
        deter=0
        op= choose_op(i)
        a = Button(root,font=("",15,"bold"),text=op)
        a.config( command= lambda x=op: print_this(str(x)))
        if(i%4==0):
            deter = 4
        a.place(x=((x_cords + normal_width*op_per_row)+ (i%4) * normal_width + normal_width*deter),y=(y_cords + normal_height*(int(i/4)-deter*1/4)),height=normal_height, width=normal_width)


#Equals_to Opetator UI
equals_to = Button(root,text="=",font=("",20,"bold"),command = output)
equals_to.place(x=x_cords + normal_width*5, y=y_cords+normal_height*2, height=normal_height, width=normal_width*4)
      
root.mainloop()