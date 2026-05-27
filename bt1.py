invoice = int(input("nhập tổng tiền hóa đơn ban đầu"))
if (invoice >= 500000) :
    discount_price = invoice * 0.1
    invoice = invoice *0.9
    print("-----HÓA ĐƠN THANH TOÁN RIKKEI STORE-----")
    print(f"số tiền được giảm giá là {discount_price}")
    print(f"Tổng tiền khách hàng phải trả là {invoice}")
else:
    print("-----HÓA ĐƠN THANH TOÁN RIKKEI STORE-----")
    print("số tiền không được giảm giá")