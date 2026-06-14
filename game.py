import tkinter as tk
from tkinter import messagebox

class ConnectFour:  
    def __init__(self):
        self.root = tk.Tk() # This line means create the window
        self.playerTurn = True
        self.win = False
        self.rows=6
        self.cols = 7 
        self.board = [] 
        self.redScore = 0
        self.blueScore = 0
        self.redLabel = tk.Label(self.root, text=str(self.redScore),font=30,fg="black",bg="red")   
        self.blueLabel = tk.Label(self.root, text=str(self.blueScore),font=30,fg="blue") 
        
    def action(self,col):
        print(f"Button {col} clicked")   

        r = self.rows-1
        c = col    
        color = self.board [r][c].cget("bg")
    
        # This check for the lowest possible row to put the coins into
        while (color != "white" and r >=0):
            r -=1
            if (r >=0):
                color = self.board [r][c].cget("bg")
        # -1 means entire column is full
        if r ==-1:
            print("Col is full")
        else:
            if self.playerTurn:
                self.board[r][c].config(bg="red")
                if (not self.findWinner("red")):
                    self.playerTurn = not self.playerTurn
                else:
                    self.redScore +=1
                    self.redLabel.config(text= str(self.redScore))
                    if (messagebox.askyesno("Game ended", "Red Win! Do you want to play again?")):
                        self.reset()
                    else:
                        self.root.destroy()
            else:
                self.board[r][c].config(bg="blue")
                if (not self.findWinner("blue")):
                    self.playerTurn = not self.playerTurn
                else:
                    self.blueScore +=1
                    self.blueLabel.config(text= str(self.blueScore))
                    if (messagebox.askyesno("Game ended", "Blue Win! Do you want to play again?")):
                        self.reset()
                    else:
                        self.root.destroy()     
    
    def findWinner(self,color):
        # Detect winning condtion for hoz
        for r in range(self.rows):
            for c in range(self.cols-3):
                color1= self.board[r][c].cget("bg")
                color2= self.board[r][c+1].cget("bg")
                color3= self.board[r][c+2].cget("bg")
                color4= self.board[r][c+3].cget("bg")
                if(color1==color2==color3==color4==color):
                    return True
        
        # Detect wining condition for vert        
        for c in range(self.cols):
            for r in range(self.rows-3):
                color1= self.board[r][c].cget("bg")
                color2= self.board[r+1][c].cget("bg")
                color3= self.board[r+2][c].cget("bg")
                color4= self.board[r+3][c].cget("bg")
                if(color1==color2==color3==color4==color):
                    return True 
        # Detect for down right \\\\        
        for r in range(self.rows-3):
            for c in range(self.cols-3):
                color1= self.board[r][c].cget("bg")
                color2= self.board[r+1][c+1].cget("bg")
                color3= self.board[r+2][c+2].cget("bg")
                color4= self.board[r+3][c+3].cget("bg")
                if(color1==color2==color3==color4==color):
                    return True 
        #Detect for up right //////
        for r in range(self.rows-1, 0, -1):
            for c in range(self.cols-3):
                color1= self.board[r][c].cget("bg")
                color2= self.board[r-1][c+1].cget("bg")
                color3= self.board[r-2][c+2].cget("bg")
                color4= self.board[r-3][c+3].cget("bg")
                if(color1==color2==color3==color4==color):
                    return True 
                
        return False
        
    def reset(self):
        for r in range(self.rows):
            for c in range(self.cols):
                self.board[r][c].config(bg="white")
        self.playerTurn= True
        
    def changeWindowsSize(self,event):
        if event.widget != self.root:
            return

        if not self.board:
            return

        print(f"window width: {event.width}, height: {event.height}")
           # print(event.height)        
           
        for i in range (self.cols):
            self.board[0][i].config(width = event.width/(600/75))
        for i in range (self.rows): 
            self.board[i][0].config(height = event.height/(600/75))    
            
        
    def main(self):
         
        self.root.title("Connect 4") # root. whatever means changing the window component
        self.root.geometry("600x600")
        
        for c in range(self.cols):
            btn = tk.Button(self.root, text=f"B{c}", command=lambda c=c: self.action(c))
            btn.grid(row=0, column=c)

        for r in range(self.rows):
            row_list=[]
            for c in range(self.cols):
                square = tk.Frame(self.root, bg = "white", width=75, height=85, borderwidth=1)
                square.grid(row=r+1,column=c,padx=1, pady=1,sticky="nsew")
                
                row_list.append(square)
        
            self.board.append(row_list)    
        
        self.redLabel.grid(row= 8, column=2,padx=1, pady=1 )
        dash = tk.Label(self.root, text="-",font=30)                
        dash.grid(row= 8, column=3,padx=1, pady=1 )               
        self.blueLabel.grid(row= 8, column=4,padx=1, pady=1 )        
        self.root.bind("<Configure>", self.changeWindowsSize)     
        
        self.root.mainloop()  # This means keep the windows open

g1 = ConnectFour()
g1.main()
