## Suhas Oruganti
## Disc: First time using pycutie <3

import sys
import chess
from PyQt6.QtWidgets import QApplication, QWidget, QMainWindow
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QGuiApplication
from chessboard import ChessBoard


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.showMaximized()
        self.setWindowTitle("Sauce's '1v1 Stockfish' Simulator")
        
        ## set screen size
        # screen = QGuiApplication.primaryScreen().availableGeometry()
        # self.setGeometry(screen)

        internal_board = ChessBoard(self)
        internal_board.playing_white()

        ## menu Bar and menus
        menu_bar = self.menuBar()
        board_menu = menu_bar.addMenu("Board")
        game_menu = menu_bar.addMenu("Game")
        position_menu = menu_bar.addMenu("Edit Position")

        ## actions
        reset_pos = QAction("Reset", self)
        flip_board = QAction("Flip", self)

        sfblack_game = QAction("vs. Stockfish (black)", self)
        sfwhite_game = QAction("vs. Stockfish (white)", self)
        multi_game = QAction("vs. Human", self)


        ## add to menus
        board_menu.addAction(reset_pos)
        board_menu.addAction(flip_board)

    
        ## display board and layout setup
        self.setCentralWidget(internal_board)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())