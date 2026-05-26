delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")
delivery_orders.insert(0,"GE000")
delivery_orders[2]= "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")
transfer_order = delivery_orders.pop()
print(f"Danh sách đơn hàng còn lại: {delivery_orders}")
print(f"Đơn hàng được bàn giao: {transfer_order}")

'''
Trả lời câu hỏi:
Sau khi chạy dòng lệnh dưới đây, danh sách delivery_orders thay đổi như thế nào?
delivery_orders.insert(0, "GE000")
    thêm vào vị trí index 0 với giá trị GE000
Vì sao dòng sau sửa sai đơn hàng cần cập nhật?
delivery_orders[1] = "GE002-UPDATED"
     vì đã thêm mã đơn mới ở đầu list nên index của những id có trong list khai sẵn sẽ bị lùi index 1 đơn vị
Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?
    index 2
Vì sao dòng sau gây lỗi?
delivery_orders.remove(3)
    vì giá trị cần truyền vào remove là giá trị trong list không phải index
'''