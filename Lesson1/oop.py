# OOP - Object Oriented Programming
# Lập trình Hướng đối tượng

# Tổng quát: OOP là cách mô phỏng thế giới thực vào chương trinh máy tính

# Class (Lớp):          Đối tượng tổng quát
# Object (Đối tượng):   Đối tượng cụ thể

# Atrribute (thuộc tính): đặc điểm, tính chất của đối tượng
# Method (phương thức): hành vi, chức năng của đối tượng

# Khai báo class (Đối tượng tổng quát)
class Human:
    # Hàm khởi tạo
    def __init__(self, name, age, gender):
        # name, age, gender là attribute (thuộc tính)
        self.name = name
        self.age = age
        self.gender = gender

    # Phương thức (method)
    # Phương thức greeting - chào hỏi
    def greeting(self):
        print(f'Hi, my name is {self.name}')

    # Phương thức hát
    def sing(self, song):
        print(f"{self.name} đang hát {song}")

human1 = Human('Tùng Lâm', 16, 'male')
human2 = Human('Duc Trung', 2, 'male')
print(human1.name)
print(human2.name)
human1.greeting()
human2.greeting()