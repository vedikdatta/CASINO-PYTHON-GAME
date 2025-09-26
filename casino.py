from cgitb import text
from tkinter import *  # tkinter is from game's GUI * means everything
import pygame # for the music used in the game.
import time   # for importing time in the game
import random
pygame.mixer.init()
root=Tk() # the name of the default screen is created which is root
root.title("casino") # title of the screen
root.geometry("1000x500") # dimension of the screen
root.configure(background="black") # any properties of the screen
balence=1000
#######################################################################################################################################


def destroy_call_seven():
    global Congo,num_label,Play_again_btn,Current_balence_seven,Try,Bet,Back_Btn,start_btn
    for widget in [num_label, Congo, Play_again_btn, Current_balence_seven, e, Try, Bet, Back_Btn,start_btn1,Current_balence_seven1]:
        try:
            widget.destroy()
        except:
            pass
    SEVEN()

def destroy_to_main_seven():
    global Congo,num_label,Play_again_btn,Current_balence_seven,Try,Bet,Back_Btn,start_btn
    for widget in [num_label, Congo, Play_again_btn, Current_balence_seven, e, Try, Bet, Back_Btn, start_btn1,Current_balence_seven1]:
        try:
            widget.destroy()
        except:
            pass 
    main()


def bet_try_seven():
    global balence,num_label,Congo,Play_again_btn,Current_balence_seven1,bet_try,Current_balence_seven
    time.sleep(1)
    try:
      bet_try=int(e.get())
    except ValueError:
        bet_try=100
    if(bet_try<=balence):
       num_list=[0,1,2,3,4,5,6,7,8,9]
       num1=random.choice(num_list)
       num2=random.choice(num_list)
       num3=random.choice(num_list)
       num_label=Label(root,text=f"{num1}   {num2}   {num3}",background="black",foreground="green")
       num_label_tuple=("Arial",60,"bold")
       num_label.configure(font=num_label_tuple)
       num_label.grid(row=6,column=4,columnspan=10,padx=10,pady=10)
       if(num1==7 and num2==7 and num3==7):
        Congo=Label(root,text=f"YOU WON  Rs{bet_try*8}",background="black",foreground="blue")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=7,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_seven.destroy()
        balence=balence+bet_try*7
        Current_balence_seven=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_seven1.configure(font=tuple)
        Current_balence_seven1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
       elif(num1==num2 and num2==num3 and num3==num1):
        Congo=Label(root,text=f"YOU WON  Rs{bet_try*4}",background="black",foreground="blue")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=7,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_seven.destroy()
        balence=balence+bet_try*3
        Current_balence_seven1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_seven1.configure(font=tuple)
        Current_balence_seven1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
       elif(num1%2==0 and num2%2==0 and num3%2==0):
        Congo=Label(root,text=f"YOU WON  Rs{bet_try*2}",background="black",foreground="blue")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=7,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_seven.destroy()
        balence=balence+bet_try
        Current_balence_seven1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_seven1.configure(font=tuple)
        Current_balence_seven1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
       elif(num1%2 !=0 and num2%2 !=0 and num3%2 !=0):
        Congo=Label(root,text=f"YOU WON  Rs{bet_try*2}",background="black",foreground="blue")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=7,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_seven.destroy()
        balence=balence+bet_try
        Current_balence_seven1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_seven1.configure(font=tuple)
        Current_balence_seven1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
       else:
        Congo=Label(root,text=f"OOPS! YOU LOOSE Rs{bet_try}",background="black",foreground="red")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=7,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Lost.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_seven.destroy()
        balence=balence-bet_try
        Current_balence_seven1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_seven1.configure(font=tuple)
        Current_balence_seven1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
       Play_tuple=("Arial",20,"bold")
       Play_again_btn=Button(root,text="Play Again",background="blue",foreground="light pink",font=Play_tuple,command=destroy_call_seven) 
       Play_again_btn.grid(row=8,column=4,columnspan=10,padx=10)


    


def SEVEN():
    global e,Current_balence_guess,Welcome,rules_btn,seven_btn,guess_btn,roulette_btn,Back_Btn,Current_balence_seven,Try,Bet,e,start_btn,start_btn1,Congo
    Current_balence_main.destroy()
    Welcome.destroy()
    rules_btn.destroy()
    seven_btn.destroy()
    guess_btn.destroy()
    roulette_btn.destroy()
    Back_Btn=Button(root,text="back",background="yellow",foreground="red",width=5,height=1,command=destroy_to_main_seven)
    Back_Btn_tuple=("Arial",20)
    Back_Btn.configure(font=Back_Btn_tuple)
    Back_Btn.grid(row=0,column=0,padx=10,pady=10)
    Current_balence_seven=Label(root,text=f"Your current balence is :- Rs{balence}",bg="black",fg="red")
    Balence_tuple=("Arial",25)
    Current_balence_seven.configure(font=Balence_tuple)
    Current_balence_seven.grid(row=0,column=1,padx=0,pady=5,columnspan=5,rowspan=2)
    Try=Label(root,text="HIT THE JACKPOT!!!",bg="black",fg="yellow")
    Try_tuple=("Arial",50,"bold")
    Try.configure(font=Try_tuple)
    Try.grid(row=2,column=1,padx=63,pady=5,columnspan=30,rowspan=2)
    Bet=Label(root,text="Place your bet: -- ",bg="black",fg="pink")
    Bet_tuple=("Arial",20,"bold")
    Bet.configure(font=Bet_tuple)
    Bet.grid(row=5,column=1,pady=5,columnspan=10)
    e=Entry(root,background="light blue",foreground="black",width=15)
    e.grid(row=5,column=5,columnspan=10,pady=5)
    start_btn1_tuple=("Arial",15,"bold")
    start_btn1=Button(root,text="PLACE",background="yellow",foreground="black",font=start_btn1_tuple,bd=5,command=bet_try_seven)
    start_btn1.grid(column=12,row=5,columnspan=10)






###############################################################################################################################################
def destroy_call_guess():
    global etry,Choose,Congo,num_label,Current_balence_guess1,Play_again_btn,Current_balence_guess,Back_Btn,Try,Bet,e,start_btn,start_btn1
    Choose.destroy()
    Congo.destroy()
    num_label.destroy()
    Current_balence_guess1.destroy()
    Play_again_btn.destroy()
    Current_balence_guess.destroy()
    Back_Btn.destroy()
    Try.destroy()
    Bet.destroy()
    etry.destroy()
    e.destroy()
    start_btn.destroy()
    start_btn1.destroy()
    GUESS()
def destroy_call_main():
    global etry,Choose,Congo,num_label,Current_balence_guess1,Play_again_btn,Current_balence_guess,Back_Btn,Try,Bet,e,start_btn,start_btn1
    etry.destroy()
    Choose.destroy()
    Congo.destroy()
    num_label.destroy()
    Current_balence_guess1.destroy()
    Play_again_btn.destroy()
    Current_balence_guess.destroy()
    Back_Btn.destroy()
    Try.destroy()
    Bet.destroy()
    e.destroy()
    etry.destroy()
    start_btn.destroy()
    start_btn1.destroy()
    main()


def bet_choosed():
    global balence,Congo,Current_balence_guess1,num_label,Play_again_btn
    try:
        choosen_num=int(etry.get())
    except ValueError:
         choosen_num=0
    num_list=[1,2,3,4,5,6,7,8,9,10]
    num=random.choice(num_list)
    num_label=Label(root,text=f"Computer choosed {num}",background="black",foreground="light blue")
    num_label_tuple=("Arial",35,"bold")
    num_label.configure(font=num_label_tuple)
    num_label.grid(row=7,column=1,padx=10,pady=10,columnspan=30)
    time.sleep(2)
    if(num==choosen_num):
        Congo=Label(root,text=f"YOU WON  Rs{bet_try*2}",background="black",foreground="blue")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=8,column=2,padx=10,pady=10,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_guess.destroy()
        balence=balence+bet_try
        Current_balence_guess1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_guess1.configure(font=tuple)
        Current_balence_guess1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
    else:
        Congo=Label(root,text=f"OOPS! YOU LOOSE Rs{bet_try}",background="black",foreground="red")
        Congo_tuple=("Arial",40,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=8,column=2,padx=10,pady=10,columnspan=35)
        pygame.mixer.music.load("songs/Lost.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_guess.destroy()
        balence=balence-bet_try
        Current_balence_guess1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_guess1.configure(font=tuple)
        Current_balence_guess1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
    Play_tuple=("Arial",20,"bold")
    Play_again_btn=Button(root,text="Play Again",background="blue",foreground="light pink",font=Play_tuple,command=destroy_call_guess) 
    Play_again_btn.grid(row=9,column=4,columnspan=10,padx=10)



def bet_try_guess():
    global etry,bet_try,Choose,start_btn
    try:
        bet_try=int(e.get())
        
    except ValueError:
        bet_try=100
    if(bet_try<=balence):
        Choose=Label(root,text="Choose a no btw :- [1-10]",bg="black",fg="yellow")
        Choose_tuple=("Arial",20,"bold")
        Choose.configure(font=Choose_tuple)
        Choose.grid(row=6,column=1,pady=5,columnspan=10)


        etry=Entry(root,width=8,background="light blue",foreground="black")
        etry.grid(row=6,column=6,pady=7,columnspan=5)
        start_btn1_tuple=("Arial",15,"bold")
        start_btn=Button(root,text="DONE",background="yellow",foreground="purple",font=start_btn1_tuple,command=bet_choosed,width=10)
        start_btn.grid(row=6,column=12,columnspan=5,padx=15)

def GUESS():

    global Current_balence_guess,start_btn1,e,Try,Bet,Back_Btn,balence
    Current_balence_main.destroy()
    Welcome.destroy()
    rules_btn.destroy()
    seven_btn.destroy()
    guess_btn.destroy()
    roulette_btn.destroy()
    Back_Btn=Button(root,text="back",background="yellow",foreground="red",width=5,height=1,command=destroy_call_main)
    Back_Btn_tuple=("Arial",20)
    Back_Btn.configure(font=Back_Btn_tuple)
    Back_Btn.grid(row=0,column=0,padx=10,pady=10)
    Current_balence_guess=Label(root,text=f"Your current balence is :- Rs{balence}",bg="black",fg="red")
    Balence_tuple=("Arial",25)
    Current_balence_guess.configure(font=Balence_tuple)
    Current_balence_guess.grid(row=0,column=1,padx=0,pady=5,columnspan=5,rowspan=2)
    Try=Label(root,text="HIT THE JACKPOT!!!",bg="black",fg="yellow")
    Try_tuple=("Arial",50,"bold")
    Try.configure(font=Try_tuple)
    Try.grid(row=2,column=1,padx=63,pady=5,columnspan=30,rowspan=2)
    Bet=Label(root,text="Place your bet: -- ",bg="black",fg="pink")
    Bet_tuple=("Arial",20,"bold")
    Bet.configure(font=Bet_tuple)
    Bet.grid(row=5,column=1,pady=5,columnspan=10)
    e=Entry(root,background="light blue",foreground="black",width=15)
    e.grid(row=5,column=5,columnspan=10,pady=5)
    start_btn1_tuple=("Arial",15,"bold")
    start_btn1=Button(root,text="PLACE",background="yellow",foreground="black",font=start_btn1_tuple,bd=5,command=bet_try_guess)
    start_btn1.grid(column=12,row=5,columnspan=10)
################################################################################
def destroy_rl1():
   num_label.destroy()
   Choose.destroy()
   Congo.destroy()
   my_entry.destroy()
   Current_balence_rl.destroy()
   Current_balence_rl1.destroy()
   start_btn.destroy()
   Choose1.destroy()
   Choose2.destroy()
   e.destroy()
   Bet.destroy()
   Try.destroy()
   start_btn1.destroy()
   Start_Btn_rl.destroy()
   Back_Btn.destroy()
   main()
def bet_try_rl():
    global etry,bet_try,balence,Choose,etry,start_btn1,start_btn
    try:
      bet_try=int(e.get())
    except ValueError:
      bet_try=100 
    if(bet_try<=balence):
      Choose=Label(root,text="On How Many No Do You Want To Bet [1-36]:-",bg="black",fg="green")
      Choose_tuple=("Arial",20,"bold")
      Choose.configure(font=Choose_tuple)
      Choose.grid(row=6,column=1,pady=5,columnspan=10)


      etry=Entry(root,width=5,background="light blue",foreground="black")
      etry.grid(row=6,column=13,pady=5,columnspan=5)
      start_btn1_tuple=("Arial",10,"bold")
      start_btn=Button(root,text="DONE",background="yellow",foreground="purple",font=start_btn1_tuple,command=bet_input,width=10)
      start_btn.grid(row=6,column=19,columnspan=5)
def bet_input():
    global my_entry,choosen_num,moneynum,Choose1,Choose2,Start_Btn_rl
    try:
      choosen_num=int(etry.get())
    except  ValueError:
       choosen_num=0
    moneynum=int(bet_try/choosen_num)
    Choose1=Label(root,text=f"Bet on each number :- Rs{moneynum}",background="black",foreground="yellow")
    Choose1_tuple=("Arial",20,"bold")
    Choose1.configure(font=Choose1_tuple)
    Choose1.grid(row=7,column=1,padx=0,pady=5,columnspan=10)
    Choose2=Label(root,text="Enter no Separated by Comma :-          ",background="black",foreground="yellow")
    Choose2_tuple=("Arial",20,"bold")
    Choose2.configure(font=Choose1_tuple)
    Choose2.grid(row=8,column=1,padx=0,pady=5,columnspan=10)
    my_entry=Entry(root,width=15,bg="light pink",fg="blue")
    my_entry.grid(row=8,column=10,pady=10,padx=5)
    Start_tuple=("Arial",9,"bold")
    Start_Btn_rl=Button(root,text="Done",background="yellow",foreground="red",font=Start_tuple,command=final_check,width=8)
    Start_Btn_rl.grid(column=12,row=8,columnspan=5,padx=5,pady=10)
def final_check():
   global rl_list,num_rl,Congo,num_label,Current_balence_rl1,Current_balence_rl,balence
   my_entry_rl=(my_entry.get())
   rl_list=my_entry_rl.split(",")
   try:
      for i in range (0,len(rl_list)):
          rl_list[i]=int(rl_list[i])
   except:
      print("")
   num_list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36]
   num_rl=random.choice(num_list)
   num_label=Label(root,text=f"Computer choosed {num_rl}",background="black",foreground="light blue")
   num_tuple=("Arial",35,"bold")
   num_label.configure(font=num_tuple)
   num_label.grid(row=9,column=2,columnspan=10)
   for i in range(choosen_num):
      if(rl_list[i]==num_rl):
        Congo=Label(root,text=f"YOU WON  Rs{moneynum*10}",background="black",foreground="blue")
        Congo_tuple=("Arial",30,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=10,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Winning.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_rl.destroy()
        balence=(balence-bet_try)+moneynum*10
        Current_balence_rl1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_rl1.configure(font=tuple)
        Current_balence_rl1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
        break
      elif((i==choosen_num-1)and rl_list[i] != num_rl):
        Congo=Label(root,text=f"OOPS! YOU LOOSE Rs{bet_try}",background="black",foreground="red")
        Congo_tuple=("Arial",30,"bold")
        Congo.configure(font=Congo_tuple)
        Congo.grid(row=10,column=2,padx=10,pady=25,columnspan=35)
        pygame.mixer.music.load("songs/Lost.wav")
        pygame.mixer.music.play(loops=0)
        Current_balence_rl.destroy()
        balence=balence-bet_try
        Current_balence_rl1=Label(root,text=f"Your current balence is :- ${balence}",bg="black",fg="yellow")
        tuple=("Arial",25)
        Current_balence_rl1.configure(font=tuple)
        Current_balence_rl1.grid(row=0,column=1,pady=5,rowspan=2,columnspan=5)
        break
        


         
    
         
    

      
def  ROULETTE():
    global  Current_balence_rl,e,Bet,Back_Btn,Try,start_btn1
    Current_balence_main.destroy()
    Welcome.destroy()
    rules_btn.destroy()
    seven_btn.destroy()
    guess_btn.destroy()
    roulette_btn.destroy()
    Back_Btn=Button(root,text="back",background="yellow",foreground="red",width=5,height=1,command=destroy_rl1)
    Back_Btn_tuple=("Arial",20)
    Back_Btn.configure(font=Back_Btn_tuple)
    Back_Btn.grid(row=0,column=0,padx=10,pady=10)
    Current_balence_rl=Label(root,text=f"Your current balence is :- Rs{balence}",bg="black",fg="red")
    Balence_tuple=("Arial",25)
    Current_balence_rl.configure(font=Balence_tuple)
    Current_balence_rl.grid(row=0,column=1,padx=0,pady=5,columnspan=5,rowspan=2)
    Try=Label(root,text="HIT THE JACKPOT!!!",bg="black",fg="yellow")
    Try_tuple=("Arial",50,"bold")
    Try.configure(font=Try_tuple)
    Try.grid(row=2,column=1,padx=63,pady=5,columnspan=30,rowspan=2)
    Bet=Label(root,text="Place your bet: -- ",bg="black",fg="pink")
    Bet_tuple=("Arial",20,"bold")
    Bet.configure(font=Bet_tuple)
    Bet.grid(row=5,column=1,pady=5,columnspan=10)
    e=Entry(root,background="light blue",foreground="black",width=15)
    e.grid(row=5,column=5,columnspan=10,pady=5)
    start_btn1_tuple=("Arial",15,"bold")
    start_btn1=Button(root,text="PLACE",background="yellow",foreground="black",font=start_btn1_tuple,bd=5,command=bet_try_rl)
    start_btn1.grid(column=12,row=5,columnspan=10)


def main(): # main screen of the game.
    #hello=Label(root,text="HELLO",bg="black",fg="yellow") # to write anything on the screen root
    #hello.grid(row=0,column=0) # grid allows the row and column where the text is placed.
    global Current_balence_main,Welcome,rules_btn,roulette_btn,guess_btn,seven_btn
    Current_balence_main=Label(root,text=f"Your current balence is :- Rs{balence}",bg="black",fg="white")
    Balence_tuple=("Arial",25)
    Current_balence_main.configure(font=Balence_tuple)
    Current_balence_main.grid(row=0,column=0,padx=60,pady=15,columnspan=8,rowspan=2) # columnsapn and rowspan is used to make the size of the rows and column even or equal size,padx,pady=the distance between text from x & y coordinates.

    Welcome=Label(root,text="THE JACKPOT RUSH GAME",bg="black",fg="yellow")
    Welcome_tuple=("Arial",40,"bold")
    Welcome.configure(font=Welcome_tuple)
    Welcome.grid(row=2,column=1,rowspan=2,columnspan=40,padx=110)
# BUTTONS
    guess_btn=Button(root,text="GUESS",background="pink",foreground="black",height=1,width=6,bd=10,command=GUESS)
    guess_btn_tuple=("Arial","30","bold")
    guess_btn.configure(font=guess_btn_tuple)
    guess_btn.grid(row=4,column=6,padx=130,columnspan=1)
    seven_btn=Button(root,text="SEVEN",background="sky blue",foreground="black",height=1,width=7,bd=10,command=SEVEN )
    seven_btn.configure(font=guess_btn_tuple)
    seven_btn.grid(row=4,column=8,padx=150,columnspan=1,pady=10)
    roulette_btn=Button(root,text="ROULETTE",background="orange",foreground="black",height=1,width=9,bd=10,command=ROULETTE)
    
    roulette_btn.configure(font=guess_btn_tuple)
    roulette_btn.grid(row=5,column=6,padx=150,columnspan=1)
    rules_btn=Button(root,text="RULES",background="purple",foreground="black",height=1,width=6,bd=10)

    
    rules_btn.configure(font=guess_btn_tuple)
    rules_btn.grid(row=5,column=8,padx=20,pady=20)
    









main()
root.mainloop()                            
