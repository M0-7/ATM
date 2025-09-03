import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QGridLayout,
    QLabel,
    QStackedLayout,
    QVBoxLayout
)
from database import create_table,check_login

class MainWindow(QWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # set the window title
        self.resize(300, 300)
        self.setWindowTitle('Familia Banking Society')
        
        # create widgets e.g username, password and submit button
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.warning = QLabel('Incorrect')
        self.warning.setStyleSheet("color: red;")
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        submit = QPushButton('Submit')

        submit.clicked.connect(self.submit_clicked)

        # Layouts
        self.layout = QGridLayout()
        #self.dashboardlayout = QStackedLayout()

        # Login page widgets
        self.setLayout(self.layout)
        self.layout.addWidget(QLabel('Username:'), 0, 0)
        self.layout.addWidget(self.username, 0,1)
        self.layout.addWidget(QLabel('Password:'), 1, 0)
        self.layout.addWidget(self.password, 1,1)
        self.layout.addWidget(submit, 2,1)
        #self.dashboardlayout.addWidget(self.warning)

        # show the window
        self.show()

    def submit_clicked(self):
        if check_login(self.username.text(),self.password.text()):
            print('showing')
        else:
            print("cooked")
            self.layout.addWidget(self.warning, 2,0)     

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # create the main window
    window = MainWindow()
    create_table()



    # start the event loop
    sys.exit(app.exec())