class Employee:
    def __init__(self):
        self.__name = 'NoName'
        self.__IDNumber = 000
        self.__Department = ""
        self.__JobTitle = ""

    def get_name(self):
        return self.__name

    def set_name(self,i_name):
        self.__name = i_name

    def get_IDNumber(self):
        return self.__IDNumber

    def set_IDNumber(self,i_IDNumber):
        self.__IDNumber = i_IDNumber

    def set_Department(self,i_Department):
        self.__Department = i_Department

    def get_Department(self):
        return self.__Department

    def set_JobTitle(self,i_JobTitle):
        self.__JobTitle = i_JobTitle

    def get_JobTitle(self):
        return self.__JobTitle

    def __str__(self):
        return f"Name: {self.__name}, IDNumber: {self.__IDNumber}, Department: {self.__Department}, JobTitle: {self.__JobTitle}"