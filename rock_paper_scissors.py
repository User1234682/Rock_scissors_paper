from tkinter import *
import random

class RockPaperScissors:
    def __init__(self, root):
        root.geometry('500x500')
        root.title("Камень-Ножницы-Бумага")

        #Score
        self.user_score = 0
        self.computer_score = 0 

        #Vidgets 
        self.label = Label(text="Выберите камень, ножницы или бумагу:")
        self.label.pack()

        self.button_frame = Frame(root)
        self.button_frame.pack(pady=10)
        
        self.winner_label = Label(text='')
        self.winner_label.pack(pady=30)  
        
        self.choices = Label(text='')
        self.choices.pack(pady=40)

        #Buttons to choose
        self.rock_btn = Button(self.button_frame,text='Камень', command=lambda:self.play("Камень"))
        self.rock_btn.pack(side=LEFT, padx=10)

        self.scissors_btn = Button(self.button_frame, text = "Ножницы", command=lambda: self.play("Ножницы"))
        self.scissors_btn.pack(side=LEFT, padx=10)

        self.paper_btn = Button(self.button_frame, text = "Бумага", command=lambda: self.play("Бумага"))
        self.paper_btn.pack(side=LEFT, padx=10)


        #Results
        self.result_label = Label(text=f"Вы: 0    Соперник: 0")
        self.result_label.pack(pady=50) 

    def play(self, user_choice):
        choices = ['Камень', 'Ножницы', 'Бумага']
        computer_choice = random.choice(choices)

        if computer_choice == user_choice:
            result = "НИЧЬЯ!"
            
        if (user_choice == 'Ножницы' and computer_choice == 'Бумага') or \
            (user_choice == "Бумага" and computer_choice == "Каменнь") or \
            (user_choice == "Камень" and computer_choice == "Ножницы"):
            result = "ВЫ ВЫИГРАЛИ!"
            self.user_score += 1 
            
        else:
            result = "СОПЕРНИК ВЫИГРЫЛ"
            self.computer_score += 1 

         
        self.winner_label.config(text=result) 

        self.choices.config(text=f"Вы: {user_choice}  Соперник: {computer_choice}")
        self.result_label.config(text=f"Вы: {self.user_score}  Соперник: {self.computer_score}")
        

root = Tk()
game = RockPaperScissors(root)
root.mainloop()