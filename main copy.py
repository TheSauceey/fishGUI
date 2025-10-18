## Suhas Oruganti
## OLD TKINTER SETUP


import tkinter as tk
from PIL import Image, ImageTk 
import chess
from engine import StockfishEngine

board = chess.Board() # using python-chess (pillow)
stockfish = StockfishEngine("./stockfish.exe")

class GUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Extremely Shitty Stockfish GUI - Suhas Oruganti")

        # Canvas settings
        self.square_size = 64
        self.canvas = tk.Canvas(root, width=8*self.square_size, height=8*self.square_size)
        self.canvas.pack()

        self.images = {}
        self.load_images()

        self.selected = None
        self.draw_board()
        self.canvas.bind("<Button-1>", self.leftclick)
        #self.canvas.bind("<Button-2>", self.rightclick)

    def load_images(self):
        pieces = ["wp","wn","wb","wr","wq","wk","bp","bn","bb","br","bq","bk"]
        for piece in pieces:
            img = Image.open(f"assets/pieces/{piece}.png").resize((self.square_size, self.square_size))
            self.images[piece] = ImageTk.PhotoImage(img)

    def draw_board(self):
        colors = ["#EEEED2", "#769656"]
        self.canvas.delete("all")
        for row in range(8):
            for col in range(8):
                x1 = col*self.square_size
                y1 = (7-row)*self.square_size
                color = colors[(row+col)%2]
                self.canvas.create_rectangle(x1, y1, x1+self.square_size, y1+self.square_size, fill=color)

                piece = board.piece_at(chess.square(col, row))
                if piece:
                    img_key = ("w" if piece.color else "b") + piece.symbol().lower()
                    img = self.images[img_key]
                    self.canvas.create_image(x1, y1, anchor=tk.NW, image=img)
        self.root.update()

    def leftclick(self, event):
        col = event.x // self.square_size
        row = 7 - (event.y // self.square_size)
        square = chess.square(col, row)

        if self.selected is None:
            piece = board.piece_at(square)
            if piece and piece.color == board.turn:
                self.selected = square
        else:
            move = chess.Move(self.selected, square)
            if move in board.legal_moves:
                board.push(move)
                self.draw_board()
                self.root.after(100, self.engine_move)
            self.selected = None

    def engine_move(self):
        fen = board.fen()
        best = stockfish.get_bestmove15(fen)
        if best:
            move = chess.Move.from_uci(best)
            board.push(move)
            self.draw_board()

    #def rightclick(self, event):

# boilerplate
if __name__ == "__main__":
    root = tk.Tk()
    gui = GUI(root)
    root.mainloop()
