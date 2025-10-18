## Suhas O
## Disc: board gui (imgui?)

import chess
from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor, QPixmap
from PyQt6.QtCore import Qt
from engine import StockfishEngine


class ChessBoard(QWidget):
    def __init__(self, window):
        super().__init__()
        stockfish = StockfishEngine("./stockfish.exe")

        self.square_size = int(min(window.width(), window.height()) / 1.2)
        self.reset_board()

        ## load pictures
        self.piece_pngs = {}
        pieces = ["wp", "wn", "wb", "wr", "wq", "wk", "bp", "bn", "bb", "br", "bq", "bk"] ## shit naming convention ~.~
        for piece in pieces:
            pixel_map = QPixmap(f"assets/pieces/{piece}.png")
            self.piece_pngs[piece] = pixel_map.scaled(self.square_size, self.square_size, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)


    def paintEvent(self, a0):
        ## painter
        painter = QPainter(self)

        ## draw chessboard
        for col in range(8):
            for row in range(8):
                color = QColor("#EEEED2") if (col + row) % 2 == 0 else QColor("#769656")
            
                ## draw
                painter.setBrush(color)
                painter.drawRect(col*self.square_size, row*self.square_size, self.square_size, self.square_size)

        ## draw pieces
        for square in chess.SQUARES: ## loop through board
            piece = self.board.piece_at(square) 
            if piece:
                col = chess.square_file(square)
                row = chess.square_rank(square)
                symbol = piece.symbol()
                prefix = "w" if symbol.isupper() else "b"
                piece_filename = f"{prefix}{symbol.lower()}"

                ## draw
                painter.drawPixmap(col*self.square_size, row*self.square_size, self.piece_pngs[piece_filename])


    def playing_white(self):
        self.reset_board()
        self.input_move()


    def stockfish_move(self):
        ## get stockfish response
        fish_response = self.stockfish.get_bestmove15(self.board.fen())
        self.board.push_uci(fish_response)
        self.update()


    def reset_board(self):
        self.board = chess.Board()
        self.update()
    

    ## user input shit
    def mousePressEvent(self, a0):
        if a0.button() == Qt.MouseButton.LeftButton:
            return
        elif a0.button() == Qt.MouseButton.RightButton:
            return

                    