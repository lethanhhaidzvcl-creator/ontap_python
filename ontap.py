class Product:
    def __init__(self, product_id, name, import_price, quantity, storage_fee):
        self.product_id = product_id
        self.name = name
        self.import_price = import_price
        self.quantity = quantity
        self.storage_fee = storage_fee
        self.total_value = 0
        self.stock_status = "Chưa phân loại"
        
    def calculate_total_value(self):
        self.total_value = (self.import_price * self.quantity) + self.storage_fee
    def classify_stock_status(self):
        if self.total_value < 9000000:
            self.stock_status = "Thấp (An toàn)"
        elif self.total_value < 15000000:
            self.stock_status = "Trung bình"
        elif self.total_value < 30000000:
            self.stock_status = "Cao (Cần chú ý)"
        else:
            self.stock_status = "Rất cao (Rủi ro ứ đọng vốn)"

class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        while True:
            product_id = input("Nhập vào mã id cần thêm: ").strip()
            if product_id == "":
                print("Id không được để trống!")
                continue
            
            for product in self.products:
                if product.product_id == product_id:
                    print("Mã id đã bị trùng!")
                    break
            else:
                break
            
        while True:
            name = input("Nhập vào tên sản phẩm: ").strip()
            if name == "":
                print("Tên sản phẩm không được để trống!")
                continue
            else:
                break
            
        while True:
            try:
                import_price = float(input("Nhập vào giá sản phẩm: "))
                if import_price > 0:
                    break
                print("Giá của sản phẩm không được âm")
            except ValueError:
                print("Dữ liệu không hợp lệ!")
                
        while True:
            try:
                quantity = int(input("Nhập số lượng tồn: "))
                if 0 <= quantity <= 1000:
                    break
                print("Số lượng phải từ 0 đến 1000!")
            except:
                print("Dữ liệu không hợp lệ!")

        while True:
            try:
                storage_fee = float(input("Nhập chi phí kho: "))
                if storage_fee > 0:
                    break
                print("Chi phí kho phải lớn hơn 0!")
            except:
                print("Dữ liệu không hợp lệ!")

        new_product = Product(
            product_id,
            name,
            import_price,
            quantity,
            storage_fee
        )

        new_product.calculate_total_value()
        new_product.classify_stock_status()

        self.products.append(new_product)
        
        print("Thêm sản phẩm thành công!")
    
    def show_all(self):
        if not self.products:
            print("Danh sách hiện đang trống!")
            return
        
        print(f"{'Mã sản phẩm':<10} {'Tên sản phẩm':<10} {'Giá nhập':<10} {'Số lượng':<5} {'Chi phí tồn kho':<15} {'Tổng giá trị':<10} {'Trạng thái tồn kho'}")
        
        for product in self.products:
            print(f"{product.product_id:<10} {product.name:<10} {product.import_price:<10} {product.quantity:<5} {product.storage_fee} {product.total_value:<10} {product.stock_status}")
            
    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ")

        for product in self.products:
            if product.product_id == product_id:
                try:
                    product.import_price = float(input("Nhập giá nhập mới: "))
                    product.quantity = int(input("Nhập số lượng mới: "))
                    product.storage_fee = float(input("Nhập chi phí kho mới: "))

                    product.calculate_total_value()
                    product.classify_stock_status()

                    print("Cập nhật sản phẩm thành công!")
                except ValueError:
                    print("Dữ liệu nhập không hợp lệ!")
                return

        print("Không tìm thấy sản phẩm!")

    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ")

        for product in self.products:
            if product.product_id == product_id:
                confirm = input(
                    "Bạn có chắc muốn xóa sản phẩm này khỏi hệ thống không? (Y/N): "
                )

                if confirm.lower() == "y":
                    self.products.remove(product)
                    print("Xóa sản phẩm thành công!")
                elif confirm.lower() == "n":
                    print("Đã hủy thao tác xóa.")
                else:
                    print("Lựa chọn không hợp lệ!")
                return

        print("Không tìm thấy sản phẩm!")

    def search_product(self):
        keyword = input("Nhập tên sản phẩm cần tìm: ").lower()

        found_products = [
            product
            for product in self.products
            if keyword in product.name.lower()
        ]

        if not found_products:
            print("Không tìm thấy sản phẩm phù hợp")
            return

        print("-" * 90)
        print(
            f"{'Mã SP':<10}{'Tên sản phẩm':<20}{'Giá nhập':<15}"
            f"{'Số lượng':<10}{'Tổng giá trị':<15}{'Trạng thái'}"
        )
        print("-" * 90)

        for product in found_products:
            print(
                f"{product.product_id:<10}"
                f"{product.name:<20}"
                f"{product.import_price:<15,.0f}"
                f"{product.quantity:<10}"
                f"{product.total_value:<15,.0f}"
                f"{product.stock_status}"
            )
def menu():
    print("================ MENU ================")
    print("1. Hiển thị danh sách sản phẩm trong kho")
    print("2. Nhập sản phẩm mới vào kho")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm khỏi kho")
    print("5. Tìm kiếm sản phẩm theo tên")
    print("6. Thoát")
    
def main():
    manager = ProductManager()
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_product()
            case "3":
                manager.update_product()
            case "4":
                manager.delete_product()
            case "5":
                manager.search_product()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý kho hàng!")
                break
            case _:
                print("Lựa chọn của bạn không phù hợp!")

main()