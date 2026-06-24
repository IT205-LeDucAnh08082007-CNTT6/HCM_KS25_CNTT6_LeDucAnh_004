class Order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.id = id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        self.total_amount = 0
        self.order_type = ""

    def calculate_total_amount(self):
        self.total_amount = (self.unit_price * self.quantity) + self.shipping_fee - self.voucher
        if self.total_amount < 0:
            self.total_amount = 0
    

    def classify_order(self):
        if self.total_amount < 500000:
            self.order_type = "Nhỏ"
        elif self.total_amount >= 500000 and self.total_amount < 2000000:
            self.order_type = "Trung bình"
        elif self.total_amount >= 200000 and self.total_amount < 10000000:
            self.order_type = "Lớn"
        else:
            self.order_type = "VIP"

    
    @staticmethod
    def verify_str(prompt: str):
        while True:
            user_input = input(prompt).strip()
            if not user_input:
                print("Dữ liệu chưa được nhập vào. Vui lòng nhập!")
                continue
            return user_input
    

    @staticmethod
    def verify_number(prompt: str, input_type: str = "number"):
        while True:
            user_input = input(prompt).strip()
            if not user_input:
                print("Dữ liệu chưa được nhập vào. Vui lòng nhập!")
                continue
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu nhập vào không được âm. Vui lòng nhập lại!")
                    continue
                if input_type == "amount":
                    if not (value >= 1 and value <= 1000):
                        print("Số lượng phải nằm trong khoảng từ 1 - 1000. Nhập lại!")
                        continue
                return value
            except ValueError:
                print("Dữ liệu nhập vào sai định dạng. Vui lòng nhập lại!")
    

    

class OrderManager:
    def __init__(self):
        self.orders = []

    
    def show_all(self, show_list=None):
        if show_list is None:
            show_list = self.orders

        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        if not show_list:
            return
        
        print("--- DANH SÁCH ĐƠN HÀNG ---")
        print("-" * 150)
        print(f"{'Mã ĐH':<5} | {'Tên khách hàng':<15} | {'Tên sản phẩm':<18} | {'Đơn giá':<10} | {'Số lượng':<10} | {'Phí vận chuyển':<18} | {'Voucher':<10} | {'Tổng tiền':<15} | {'Phân loại đơn hàng'}")
        print("-" * 150)
        for order in show_list:
            print(f"{order.id:<5} | {order.customer_name:<15} | {order.product_name:<18} | {order.unit_price:<10,} | {order.quantity:<10} | {order.shipping_fee:<18,} | {order.voucher:<10,} | {order.total_amount:<15,} | {order.order_type}")
        print("-" * 150)


    def check_duplicate_id(self, id_check):
        for order in self.orders:
            if id_check == order.id:
                return True
        return False
        

    def add_order(self):
        while True:
            id = Order.verify_str("Nhập mã đơn hàng: ").upper()
            if self.check_duplicate_id(id) is True:
                print("Mã đơn hàng đã tồn tại. Vui lòng nhập lại!")
                continue
            else:
                break
        cus_name = Order.verify_str("Nhập tên khách hàng: ").title()
        pro_name = Order.verify_str("Nhập tên sản phẩm: ").title()
        price = Order.verify_number("Nhập đơn giá: ")
        quantity = Order.verify_number("Nhập số lượng: ", "amount")
        transport_fee = Order.verify_number("Nhập phí vận chuyển: ")
        voucher = Order.verify_number("Nhập voucher: ")

        new_order = Order(id, cus_name, pro_name, price, quantity, transport_fee, voucher)
        new_order.calculate_total_amount()
        new_order.classify_order()

        self.orders.append(new_order)

        print("Thêm đơn hàng thành công!")

    def find_order_by_id(self, find_id):
        for order in self.orders:
            if find_id == order.id:
                return order
        return None


    def update_order(self):
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        update_id = Order.verify_str("Nhập mã đơn hàng cần cập nhật: ").upper()
        update_order = self.find_order_by_id(update_id)
        if update_order is not None:
            update_order.unit_price = Order.verify_number("Nhập đơn giá cần cập nhật: ")
            update_order.quantity = Order.verify_number("Nhập số lượng cần cập nhật: ", "amount")
            update_order.shipping_fee = Order.verify_number("Nhập phí vận chuyển cần cập nhật: ")
            update_order.voucher = Order.verify_number("Nhập voucher cần cập nhật: ")
            update_order.calculate_total_amount()
            update_order.classify_order()

            print("Cập nhật đơn hàng thành công!")

        else:
            print(f"Không tìm thấy đơn hàng với mã {update_id}")

    
    def delete_order(self):
        if not self.orders:
            print("Danh sách đơn hàng đang rỗng!")
            return
        del_id = Order.verify_str("Nhập mã đơn hàng cần xóa: ").upper()
        del_order = self.find_order_by_id(del_id)
        if del_order is not None:
            while True:
                confirm = input("Bạn có chắc muốn xóa đơn hàng này không? (Y/N): ").upper()
                match confirm:
                    case "Y":
                        self.orders.remove(del_order)
                        print("Đã xóa đơn hàng thành công!")
                    case "N":
                        print("Đã hủy bỏ thao tác xóa đơn hàng!")
                    case _:
                        print("Vui lòng nhập Y-y để xóa hoặc N-n để hủy bỏ!")
                        continue
                break

        else:
            print(f"Không tìm thấy đơn hàng với mã {del_id}")


    def search_order(self):
        search_name = Order.verify_str("Nhập từ khóa tìm kiếm: ").lower()
        search_list = []
        for order in self.orders:
            if search_name in order.customer_name.lower() or search_name in order.product_name.lower():
                search_list.append(order)
        if not search_list:
            print(f"Không tìm thấy đơn hàng phù hợp!")
            return
        self.show_all(search_list)


def menu():
    print("""
================== MENU ================
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Cập nhật đơn hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
========================================
""")


def main():
    order_list = OrderManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case "1":
                order_list.show_all()
            case "2":
                order_list.add_order()
            case "3":
                order_list.update_order()
            case "4":
                order_list.delete_order()
            case "5":
                order_list.search_order()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý đơn hàng!")
                break
            case _:
                print("Lựa chọn chức năng không hợp lệ. Vui lòng chọn lại!")
                continue
    

if __name__ == "__main__":
    main()