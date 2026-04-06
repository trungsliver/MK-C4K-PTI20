import oop

# Danh sách đối tượng
users = [
    oop.User("tunglam", "tunglam@gmail.com", "12345678"),
    oop.User("minhngoc", "minhngoc@gmail.com", "MinhNgoc@123"),
    oop.User("thanhhieu", "thanhhieu@gmail.com", "Hieu@456")
]

# hiển thị thông tin phần tử đầu tiên
users[0].show_info()

# Khởi tạo database
userDB = oop.UserDatabase("data.json")

    # Độ dài 2 danh sách sau khởi tạo
print('users_list:', len(userDB.users_list))
print('users_dict:', len(userDB.users_dict))

    # Chuyển đổi từ dictionary => object
userDB.convert_to_object()
print('Sau khi convert_to_object()')
print('users_list:', len(userDB.users_list))
print('users_dict:', len(userDB.users_dict))

    # Hiển thị toàn bộ dữ liệu
userDB.show_all()