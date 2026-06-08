from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import QTimer
from dotenv import load_dotenv
from ui_form import Ui_Form
import sys
import os
import random

load_dotenv("stats.lgg")

balance = int(os.getenv("balance"))
gambles = int(os.getenv("gambles"))
wins = int(os.getenv("wins"))

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.gamble)
        self.ui.pushButton_2.clicked.connect(self.work)
        self.ui.textEdit.setText(f"Your balance is ${balance}")
        self.ui.textEdit_2.setText(f"You have gambled {gambles} times.")
        self.ui.textEdit_3.setText(f"You have won {wins} times.")

    def gamble(self):
        global balance
        global gambles
        global wins
        if balance >= 5:
            gambles += 1
            balance -= 5
            if random.random() < 1/1000:
                wins += 1
                self.add_money(1000)
                self.ui.textEdit_4.setText("You won $1000 dollars!")
                self.update_ui()
                return True
            else:
                self.ui.textEdit_4.setText("You lost, better luck next time!")
                self.update_ui()
                return False
        else:
            self.ui.textEdit_4.setText("Whoops, you need at least 5 dollars to gamble!")
            return "Can you go and look for coins under the vending machine?"

    def work(self):
        QTimer.singleShot(5000, lambda: self.add_money(10))

    def update_ui(self):
        self.ui.textEdit.setText(f"Your balance is ${balance}")
        self.ui.textEdit_2.setText(f"You have gambled {gambles} times.")
        self.ui.textEdit_3.setText(f"You have won {wins} times.")
        self.save_stats()

    def save_stats(self):
        with open("stats.lgg", "w") as f:
            f.write(f"balance={str(balance)}\ngambles={str(gambles)}\nwins={str(wins)}")

    def add_money(self, money):
        global balance
        balance += money
        self.save_stats()
        self.update_ui()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
