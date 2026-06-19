import tkinter as tk
import numpy as np
from tkinter import messagebox

root = tk.Tk()

class Quiz:
    
    def __init__(self,root):
        self.root = root
        self.root.title("Quiz App")
        self.root.geometry('500x500')
        self.questions = [
            {'Question':'What is 2 + 2 ?','options':['3','4','5'],'Answer': 1},
            {'Question':'Capital of France?','options':["London", "Paris", "Berlin"],'Answer':1},
            {'Question':'Which is a programming language?','options':["Snake", "Python", "Lion"],'Answer':1},
            {'Question':'Sun rises in the?','options':["East", "West", "North"],'Answer':0},
            {'Question': "5 * 3 = ?",'options':["8", "10",'15'],'Answer':2}
        ]
        self.total_Q = len(self.questions)
        self.scores = np.zeros(self.total_Q)
        self.current_q = 0
        self.user_ans = tk.IntVar()

    # GUI Label:
        self.question_label = tk.Label(root,text='',font=('Arial',12),wraplength=300)
        self.question_label.pack()

    # Radio Button
        self.radio_buttons = []
        for i in range(3):
            rb = tk.Radiobutton(root,text='',variable=self.user_ans,value=i,font=('Arial',10))
            rb.pack(anchor='w',padx=50)
            self.radio_buttons.append(rb)

        self.next_btn = tk.Button(root, text="Next", command=self.next_question,width=10)
        self.next_btn.pack(pady=20)

        self.load_question()

    def load_question(self):
         q_data = self.questions[self.current_q]
         self.question_label.config(text=f"Q{self.current_q + 1}: {q_data['Question']}")
         for i,option in enumerate(q_data['options']):
              self.radio_buttons[i].config(text=option)
         self.user_ans.set(-1)

    def next_question(self):
          selected = self.user_ans.get()
          if selected == -1:
             messagebox.showwarning("Warning", "Please select an option!")
             return
          
          correct = self.questions[self.current_q]['Answer']
          if selected == correct:
               self.scores[self.current_q] = 1

          self.current_q += 1

          if self.current_q < self.total_Q:
               self.load_question()
          else:
               self.show_result()
    def show_result(self):
         total_correct = int(np.sum(self.scores))
         percent = (total_correct/self.total_Q)*100

         if percent >= 80:
              feedback = 'Excellent!'
         elif percent >= 50:
              feedback = 'Good job!'
         else:
            feedback = "Keep practicing!"
            

         result_msg = f'Total Questions: {self.total_Q}\nCorrect: {total_correct}\nPercentage: {percent:.1f}%\n\nFeedback: {feedback}'
         messagebox.showinfo("Quiz Result", result_msg)
         self.root.destroy()

app = Quiz(root)
root.mainloop()
