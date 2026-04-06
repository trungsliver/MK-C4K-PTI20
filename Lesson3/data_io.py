import json

# Đọc dữ liệu từ file JSON
def load_json_data(file_path):
    dict_data = list()
    # with open(): dùng để mở file, tự động đóng sau khi hoàn thành
    # r: read - đọc file
    with open(file_path, 'r') as file:
        # json.load(): chuyển đổi dữ liệu JSON thành đối tượng Python
        dict_data = json.load(file)
    # extend(): mở rộng danh sách bằng cách thêm các phần tử từ một iterable khác 
    dict_data.extend(dict_data)
    return dict_data

# Ghi dữ liệu vào file JSON
def write_json_data(file_path, data):
    # with open(): dùng để mở file, tự động đóng sau khi hoàn thành
    # w: write - ghi file
    with open(file_path, 'w') as file:
        # json.dump(): chuyển đổi đối tượng Python thành dữ liệu JSON và ghi vào file
        json.dump(data, file, indent=4)  # indent=4 để định dạng đẹp hơn