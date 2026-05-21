

# Xác định rõ kiểu dữ liệu đầu vào ( kiểu dữ liệu ),
# dữ liệu đầu vào với số lườn phòng học chắc hẳnlaf int , và số lượng hàng cột cũng int
# Nhập room_count
# Nếu room_count <= 0
#     In "Số lượng phòng học không hợp lệ"
#     Kết thúc chương trình
# Lặp từ 1 đến room_count
#     Nhập rows
#     Nhập seats
#     Nếu rows <= 0 hoặc columns <= 0
#         In "Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này"
#         continue
#     Nếu rows > 10 hoặc columns > 10
#         In "Phòng quá lớn. Dừng nhập dữ liệu"
#         break
#     In tiêu đề phòng học
#     Lặp rows lần
#         In dấu * columns lần

# out put đầu ra là , số lượng phòng hcoj ko hợp lệ , dữ lệu phòng học ko hợp lệ . bỏ qua phòng này , phòng quá lớn , dùng nhập dữ liệu


classroom = int(input('Nhập số lượng phòng học cần kiểm tra:'))
if classroom < 0:
    print('Số lượng phòng học không hợp lệ')
else:
    for i in range ( 1 , classroom + 1 ):
        rows = int(input(f"Nhập số hàng của lớp {i}:"))
        columns = int(input(f'Nhập số ghế trên {i}:'))
        if rows < 0 or columns < 0:
            print('Dữ liệu phòng học không hợp lệ.Bỏ qua phòng này')
            continue
        elif rows > 10 or columns > 10:
            print('Phòng quá lơn. Dừng nhập dữ liệu')
            break
        
        print('Sơ đồ chỗ ngồi: ')

        for row in range(rows):
            for seat in range(columns):
                print('*' , end = ' ')
            
            print()