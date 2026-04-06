class User:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password

    def show_info(self):
        print(f"============ User Info ===========")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"=================================")

import data_io

class UserDatabase:
    def __init__ (self, file_path):
        # Danh sách dạng object
        self.users_list = list()
        # Danh sách dạng dictionary / json
        self.users_dict = data_io.load_json_data(file_path)

    # Chuyển đổi từ dictionary => object
    def convert_to_object(self):
        new_users = []
        # Duyêt qua từng phần tử trong users_dict, tạo đối tượng User và thêm vào users_list
        for user_data in self.users_dict:
            user = User(username = user_data["username"],
                        email = user_data["email"],
                        password = user_data["password"])
            new_users.append(user)
        self.users_list = new_users  

    # Chuyển đổi dữ liệu từ object => dictionary
    def convert_to_dict(self):
        json_data = list()
        for user in self.users_list:
            json_data.append(user.__dict__)
        return json_data 
    
    # Hiển thị tất cả dữ liệu
    def show_all(self):
        for user in self.users_list:
            user.show_info()