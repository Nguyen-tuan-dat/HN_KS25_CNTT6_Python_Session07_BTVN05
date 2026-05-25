# Khai báo dữ liệu gốc của hệ thống kho hàng
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    # Hiển thị giao diện menu CLI cho thủ kho
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    print("=============================================")
    
    # Giữ nguyên kiểu chuỗi (str) để tránh lỗi crash chương trình khi nhập chữ
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    print("-" * 45)
    
    match choice:
        case "1":
            # *** Chức năng 1: Hiển thị dữ liệu gốc ***
            print("Chuỗi mã vạch gốc từ máy quét:")
            print(raw_batch)
            
        case "2":
            # *** Chức năng 2: Giải mã và in báo cáo kiểm kê ***
            # Tách chuỗi gốc thành danh sách các mã sản phẩm thô
            batch_list = raw_batch.split(";")
            
            total_products = len(batch_list)
            valid_count = 0
            
            # In tiêu đề bảng báo cáo kiểm kê với độ rộng cột được định sẵn
            print(f"{'MÃ SP':<15} | {'XUẤT XỨ':<8} | {'NĂM SX':<6} | {'SERIAL':<6} | {'TRẠNG THÁI'}")
            print("-" * 65)
            
            for item in batch_list:
                # Làm sạch khoảng trắng và đưa về chữ in hoa chuẩn hóa
                clean_item = item.strip().upper()
                
                # Tách mã sản phẩm thành 4 thành phần chức năng
                parts = clean_item.split("-")
                
                product_type = parts[0]
                country = parts[1]
                short_year = parts[2]
                serial = parts[3]
                
                # Chuẩn hóa năm sản xuất từ 2 ký tự sang 4 ký tự
                full_year = f"20{short_year}"
                
                # Xử lý Bẫy 1: Kiểm tra định dạng Serial
                if serial.isdigit():
                    status = "Pass"
                    valid_count += 1
                else:
                    status = "Lỗi Serial - Reject"
                
                # In thông tin sản phẩm được căn lề thẳng hàng vuông vức
                print(f"{clean_item:<15} | {country:<8} | {full_year:<6} | {serial:<6} | {status}")
                
            print("-" * 65)
            # In báo cáo tổng kết cuối trang
            print(f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_products} sản phẩm.")
            
        case "3":
            # *** Chức năng 3: Tra cứu theo đuôi Serial ***
            # Xử lý Bẫy 2: Loại bỏ khoảng trắng thừa của từ khóa tra cứu do người dùng nhập vào
            search_input = input("Nhập 2 số cuối của Serial cần tìm: ").strip()
            
            # Biến cờ hiệu để kiểm tra xem có tìm thấy sản phẩm nào không
            is_found = False
            batch_list = raw_batch.split(";")
            
            print(f"\n[KẾT QUẢ TÌM KIẾM CHO ĐUÔI SERIAL '{search_input}']: ")
            
            for item in batch_list:
                clean_item = item.strip().upper()
                parts = clean_item.split("-")
                serial = parts[3]
                
                # Sử dụng kỹ thuật cắt chuỗi Slicing [-2:] để lấy 2 ký tự cuối của serial
                serial_tail = serial[-2:]
                
                # So sánh giá trị tìm kiếm với đuôi serial của sản phẩm
                if serial_tail == search_input:
                    print(f"-> Tìm thấy sản phẩm: {clean_item} (Mã loại: {parts[0]}, Xuất xứ: {parts[1]}, Năm SX: 20{parts[2]})")
                    is_found = True
                    
            if not is_found:
                print("Thông báo: Không tìm thấy sản phẩm phù hợp.")
                
        case "4":
            # *** Chức năng 4: Thoát chương trình ***
            print("Đóng ca kiểm kho. Chào tạm biệt!")
            break
            
        case _:
            # Bẫy 3: Người dùng nhập sai ngoài menu (nhập chữ, số lớn hơn 4, số nhỏ hơn 1)
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")