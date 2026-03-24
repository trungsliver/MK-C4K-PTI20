# ============== DICTIONATY =============

# Định nghĩa: cấu trúc dữ liệu, đặc trưng bởi cặp key - value

# Danh sách: array/list (đặc trung index - value)
arr = ['Tung', 'Lam', 'Duc', 'Trung', 'Binh', 'Chi']
for i in range(len(arr)):
    print(f'Index: {i}, Value: {arr[i]}')

# Create dictionary - Khởi tạo
dict1 = {}
dict2 = {
    'name': 'Tung Lam',
    'age': 16,
    'gender': 'male'
}

# Read - Duyệt, hiện phần tử
    # Duyệt toàn bộ key - value
for key, value in dict2.items():
    print(f'Key: {key}, Value: {value}')

    # Chỉ duyệt key
for key in dict2.keys():
    print(f'Key: {key}')

    # Chỉ duyệt value
for value in dict2.values():
    print(f'Value: {value}')

    # Truy cập phần tử qua key
print('Ten:', dict2['name'])
print('Tuoi:', dict2['age'])
print('Gioi tinh:', dict2['gender'])

    # Sử dụng phương thức get()
print('Ten (get):', dict2.get('name'))
        # Nếu không tồn tại key => trả về None/Giá trị mặc định
print('TIen (get):', dict2.get('money'))
print('Bạn gai:', dict2.get('girlfriend', 'Chua co ban gai'))

# Update - Thêm/Sửa phần tử
    # Thêm phần tử mới
dict2['laptop'] = 'Gigabyte'
    # Sửa phần tử
dict2['name'] = 'Lam Lem Linh'
print(dict2)

# Delete - Xóa phần tử
    # Xóa phần tử qua key
del dict2['age']
    # Xóa phần tử và lấy giá trị vừa xóa
laptop = dict2.pop('laptop')
print('Laptop vua xoa:', laptop)

# Kiểm tra key có trong dictionary hay không
print('name' in dict2)      # True
print('money' in dict2)       # False

# Hàm map(function, iterable): Ánh xạ
    # function: hàm xử lý, biến đổi dữ liệu
    # iterable: danh sách đầu vào (list, dictionary, string, ...)

    # Ví dụ: Cho danh sách tên học sinh
# Yêu cầu: dùng map() để thêm tên lớp vào sau tên hs (VD: "Minh" => "Minh - PTI20")
arr = ['Tung', 'Lam', 'Duc', 'Trung', 'Binh', 'Chi']

    # Cách 1: Dùng hàm xác định
def add_class(name, class_name="PTI20"):
    return f'{name} - {class_name}'
arr1 = map(add_class, arr)
print(list(arr1))

    # Cách 2: Dùng lambda function
arr2 = map(lambda name: f'{name} - PTI20', arr)
print(list(arr2))