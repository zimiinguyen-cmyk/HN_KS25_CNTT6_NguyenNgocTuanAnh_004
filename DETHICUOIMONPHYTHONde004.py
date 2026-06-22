class Order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher, total_amount, order_type):
        self.id = id,
        self.customer_name = customer_name,
        self.product_name = product_name,
        self.unit_price = unit_price,
        self.quantity = quantity,
        self.shipping_fee = shipping_fee,
        self.voucher = voucher,
        self.total_amount = total_amount,
        self.order_type = order_type

    def calculate_total_amount(self):
        self.total_amount = self.unit_price * self.quantity + self.shipping_fee - self.voucher
        return self.total_amount

    def classify_order(self):
        if self.total_amount < 500000:
            self.order_type = "Nhỏ"
        elif self.total_amount < 2000000:
            self.order_type = "Trung bình"
        elif self.total_amount < 10000000:
            self.order_type = "Lớn"
        else: self.order_type = "VIP"

class OrderManager(Order):
    def __init__(self):
        self.orders = []
        
    def add_product(self):
        id = input("Nhập mã đơn hàng: ")
        name = input("Nhập tên khách khàng: ")
        product_name = input("Nhập tên sản phẩm: ")
        unit_price = float(input("Nhập đơn giá: "))
        quantity = int(input("Nhập số lượng sản phẩm: "))
        shipping_fee = float(input("Nhập phí vận chyển "))
        voucher = float(input("Nhập số tiền giảm giá: "))
        total_amount = unit_price * quantity + shipping_fee - voucher
        if total_amount < 500000:
            order_type = "Nhỏ"
        elif total_amount < 2000000:
            order_type = "Trung bình"
        elif total_amount < 10000000:
            order_type = "Lớn"
        else: order_type = "VIP"
        self.orders = self.orders.append({id, name, product_name, unit_price, quantity, shipping_fee, voucher, total_amount, order_type})
        
    def show_all(self):
        for o in self.orders:
            print(f'{o.id:<6} | {o.name} | {o.product_name} | {o.unit_price} | {o.quantity} | {o.shipping_fee} | {o.voucher} | {o.total_amount} | {o.order_type}')

    def update_order(self):
        id_input = input("Nhập mã đơn hàng cần cập nhật: ")
        if id == id_input:
            print("Không tìm thấy đơn hàng cần cập nhật!")

main = OrderManager()

while True:
    choice = input('''
================ MENU ================
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Cập nhật đơn hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
=====================================
Nhập lựa chọn của bạn: ''')
    match choice:
        case '1':
            main.show_all()
        case '2':
            main.add_product()
        case '3':
                pass
        case '4':
                pass
        case '5':
                pass
        case '6':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý đơn hàng!")
            break
        case _:
            print("Lựa chọn không hợp lệ!")