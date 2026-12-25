class Jar:
    def __init__(self, size = 12):
        
        self.size = size
        self.cookies = 0

    def __str__(self):
        return f"there are {self.cookies} in the jar"

    def deposit(self, n):
        if self.cookies + n >self.size:
            raise ValueError
        else:
            self.cookies = self.cookies + n


    def withdraw(self, n):
        if self.cookies - n <0:
            raise ValueError
        else:
            self.cookies = self.cookies-n

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, size):
        if size<1:
            raise ValueError
        else:
            self._size = size

    @property
    def get_cookies(self):
        return self._cookies

    


def main():
    j = Jar()
    print(f"{j}")
    j.deposit(4)
    print(f"{j}")
    j.withdraw(3)
    print(f"{j}")

main()
