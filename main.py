from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import QTimer
from PyQt6.QtGui import QIcon
from dotenv import load_dotenv
from ui_form import Ui_Form
import sys
import os
import random

load_dotenv("stats.lgg")


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.setWindowIcon(QIcon("icon.ico"))
        self.ui.gamble_button.clicked.connect(self.gamble)
        self.ui.work_button.clicked.connect(self.work)
        self.balance = int(os.getenv("balance"))
        self.gambles = int(os.getenv("gambles"))
        self.wins = int(os.getenv("wins"))
        self.ui.gambling_status.setText(self.ui.gambling_status.toPlainText()) # I know this line of code seems useless, but it fixes a small UI issue where the font is noticeably smaller
        self.update_ui()

    def gamble(self):
        if self.balance >= 5:
            self.gambles += 1
            self.balance -= 5
            if random.random() < 1/1000:
                self.wins += 1
                self.add_money(1000, False)
                self.ui.gambling_status.setText("You won $1000 dollars!")
                self.update_ui()
                return True
            else:
                self.ui.gambling_status.setText("You lost, better luck next time!")
                self.update_ui()
                return False
        else:
            self.ui.gambling_status.setText("Whoops, you need at least 5 dollars to gamble!")
            return "Can you go and look for coins under the vending machine?"

    def work(self):
        self.ui.work_button.setEnabled(False)
        QTimer.singleShot(5000, lambda: self.add_money(10, True))

    def update_ui(self):
        self.ui.lgg_balance.setText(f"Your balance is ${self.balance}")
        self.ui.lgg_gambles.setText(f"You have gambled {self.gambles} times.")
        self.ui.lgg_wins.setText(f"You have won {self.wins} times.")
        self.save_stats()

    def save_stats(self):
        with open("stats.lgg", "w") as f:
            f.write(f"balance={str(self.balance)}\ngambles={str(self.gambles)}\nwins={str(self.wins)}")

    def add_money(self, money: int, working: bool):
        self.balance += money
        self.save_stats()
        self.update_ui()
        if working:
            self.ui.work_button.setEnabled(True)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
    