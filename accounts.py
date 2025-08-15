class Account:
    def __init__(self, name, balance=0) -> None:
        """
        Method to initalize Account object
        """
        self.__name = name
        self.__balance = balance if balance >= 0 else 0
    
    def deposit(self, amount) -> bool:
        """
        Method to deposit an amount of money into the account
        Amount must be positive
        """
        if amount > 0:
            self.__balance += amount
            return True
        else:
            return False
    
    def withdraw(self, amount) -> bool:
        """
        Method to withdraw an amount of money from the account
        Amount must be less than balance and greater than zero
        """
        if self.__balance >= amount > 0:
            self.__balance -= amount
            return True
        else:
            return False
    
    def get_balance(self) -> float:
        """
        Getter method for balance
        """
        return self.__balance
    
    def get_name(self) -> str:
        """
        Getter method for name
        """
        return self.__name
    
    def set_balance(self, value) -> None:
        """
        Setter method for balance"""
        self.__balance = value if value >= 0 else 0

    def set_name(self, value) -> None:
        """
        Setter method for name
        """
        self.__name = value

    def __str__(self) -> str:
        """
        Method to get string of account name and balance
        """
        return f'Account name = {self.__name}, Account balance = {self.__balance:.2f}'
