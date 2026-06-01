# hệ thống quản lý đơn hàng express

# Cho sẵn danh sách mã đơn hàng
order_list = ["GE001", "GE002", "GE003"]

# HIỂN THỊ MENU ĐỂ LỰA CHỌN CÁC CHỨC NĂNG 

while True:
    print (f'===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====')
    print (f'1. Hiển thị danh sách đơn hàng.')
    print (f'2. Thêm đơn hàng mới.')
    print (f'3. Xóa đơn hàng theo mã.')
    print (f'4. Thoát chương trình.')
    print (f'==================================================')

    choice = input(f'> Nhập lựa chọn của bạn: ')

    match choice:
        # Hiển thị danh sách đơn hàng
        case "1":
            print (f'Danh sách đơn hàng hiện tại: ')
            
            if (len(order_list) == 0):
                print (f'Danh sách hiện đang trống...')
                break;
            else:
                for index, value in enumerate(order_list):
                    print (f'{index + 1}. {value}')
        # Thêm đơn hàng mới
        case "2":
            # Nhập mã đơn hàng mới
            input_order = input(f'Nhập mã đơn hàng mới: ').strip().upper()
            
            # thêm mã đơn hàng vào cuối danh sách 
            order_list.append(input_order)

            print(f'{order_list}')
        # Xoa đơn hàng theo mã
        case "3":
            # Nhập mã đơn hàng cần xóa
            delete_order = input(f'Nhập mã đơn hàng cần xóa: ')

            if (delete_order in order_list):
                order_list.remove(delete_order)
                print (f'Xóa đơn hàng thành công.')
            else:
                print (f'Không tìm thấy mã đơn hàng cần xóa.')
        # Thoát chương trình
        case "4":
            print (f'Thoát chương trình..')
            break;
        case _:
            print (f'Lựa chọn không hợp lệ. Vui lòng nhập lại.')