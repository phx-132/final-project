from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from gui import *
from accounts import *

class Logic(QMainWindow, Ui_ATM):
    def __init__(self) -> None:
        """
        Method to initialize UI, hide account section until logged in, and hide pin
        """
        super().__init__()
        self.setupUi(self)
        self.button_search.clicked.connect(lambda : self.search())
        self.button_create_new.clicked.connect(lambda : self.create_new())
        self.button_enter.clicked.connect(lambda : self.enter())
        self.button_exit.clicked.connect(self.close)
        self.button_enter.setEnabled(False)
        self.label_amount.setEnabled(False)
        self.label_account_message.setEnabled(False)
        self.button_deposit.setEnabled(False)
        self.button_withdraw.setEnabled(False)
        self.entry_amount.setEnabled(False)
        pin_validator = QIntValidator(0, 9999, self)
        self.entry_pin.setValidator(pin_validator)

    def search(self) -> None:
        """
        Method to search through accounts.csv database and unlock account if login is successful.
        Includes error handling if entries are blank
        """
        first_name = self.entry_first_name.text().strip()
        last_name = self.entry_last_name.text().strip()
        pin = self.entry_pin.text().strip()
        found = False
        balance = 0
        if first_name == '' or last_name == '' or pin == '':
            self.label_message.setText('Please enter a name and pin.')
            return
        with open('accounts.csv', 'r') as accounts:
            for account in accounts:
                account = account.split(',')
                if account[0] == first_name and account[1] == last_name and account[2] == pin:
                    found = True
                    balance = account[3]
                    self.current_account = Account(f"{first_name} {last_name}", float(balance))
                    self.entry_first_name.clear()
                    self.entry_last_name.clear()
                    self.entry_pin.clear()
                    self.show_account()
                    return
        self.entry_first_name.clear()
        self.entry_last_name.clear()
        self.entry_pin.clear()
        self.label_message.setText('Could not find account, would you like to create one?')

    def show_account(self) -> None:
        """
        Method to enable account section upon successful login, and show accurate account info.
        """
        self.label_message.setText(f'Welcome, {self.current_account.get_name()}')
        self.label_account_message.setEnabled(True)
        self.label_amount.setEnabled(True)
        self.entry_amount.setEnabled(True)
        self.button_deposit.setEnabled(True)
        self.button_withdraw.setEnabled(True)
        self.button_enter.setEnabled(True)
        self.label_balance.setText(f'Your balance is {self.current_account.get_balance():.2f}')
        self.label_balance.setStyleSheet("color: green;")
        self.label_balance_error.setStyleSheet("color: red;")

    def create_new(self) -> None:
        """
        Method to create a new account and add it to the database, does not allow duplicate names.
        """
        first_name = self.entry_first_name.text().strip()
        last_name = self.entry_last_name.text().strip()
        pin = self.entry_pin.text().strip()
        if first_name == '' or last_name == '' or pin == '':
            self.label_message.setText('Please enter a name and pin.')
            return
        with open('accounts.csv', 'r+') as accounts:
            for account in accounts:
                account = account.split(',')
                if account[0] == first_name and account[1] == last_name:
                    self.label_message.setText('An account with this name already exists, are you trying to login?')
                    return
            accounts.write(f'\n{first_name},{last_name},{pin},0.00')
        self.entry_first_name.clear()
        self.entry_last_name.clear()
        self.entry_pin.clear()
        self.label_message.setText('Successfully created account! You may sign in with your new credentials now.')
    
    def withdraw(self) -> None:
        """
        Method to withdraw an amount from the current_account
        Includes error handling for amount entry, and balance checking
        """
        if self.entry_amount.text() == '':
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Enter an amount to withdraw.')
            return
        try:
            amount = float(self.entry_amount.text().strip())
        except ValueError:
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Amount must be a number.')
            return
        successful = self.current_account.withdraw(amount)
        if not successful:
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Amount must be greater than zero\nand less than current balance.')
        else:
            self.label_balance_error.setText(f'Successfully withdrew ${amount:.2f}')
            self.label_balance_error.setStyleSheet("color: green;")
            self.label_balance.setText(f'Your balance is {self.current_account.get_balance():.2f}')
            self.entry_amount.clear()
            self.update_balance()

    def deposit(self) -> None:
        """
        Method to deposit an amount to the current_account
        Includes error handling for amount entry
        """
        if self.entry_amount.text() == '':
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Enter an amount to deposit.')
            return
        try:
            amount = float(self.entry_amount.text().strip())
        except ValueError:
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Amount must be a number.')
            return
        successful = self.current_account.deposit(amount)
        if not successful:
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Amount must be greater than zero.')
        else:
            self.label_balance_error.setText(f'Successfully deposited ${amount:.2f}')
            self.label_balance_error.setStyleSheet("color: green;")
            self.label_balance.setText(f'Your balance is {self.current_account.get_balance():.2f}')
            self.entry_amount.clear()
            self.update_balance()

    def enter(self) -> None:
        """
        Method to determine if withdrawing or depositing based on radiobutton
        Calls appropriate function and handles if neither are checked
        """
        if self.button_withdraw.isChecked():
            self.withdraw()
        elif self.button_deposit.isChecked():
            self.deposit()
        else:
            self.label_balance_error.setStyleSheet("color: red;")
            self.label_balance_error.setText('Select whether you would like\nto withdraw or deposit.')

    def update_balance(self) -> None:
        """
        Method to update account database when a transaction occurs.
        Finds the current account and updates only the balance.
        """
        with open('accounts.csv', 'r') as file:
            accounts = file.readlines()
        i = 0
        while i < len(accounts):
            account = accounts[i].split(',')
            if self.current_account.get_name() == f'{account[0]} {account[1]}':
                account[3] = str(self.current_account.get_balance())
                accounts[i] = ','.join(account) + '\n' if i + 1 < len(accounts) else ','.join(account)
                with open('accounts.csv', 'w') as file:
                    file.writelines(accounts)
            i += 1