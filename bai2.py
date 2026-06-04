atm_vault_balance = 50000000
user_account_balance = 10000000

def display_user_balance():
    print(f"Số tiền trong tài khoản: {user_account_balance}")
def input_money():
    global user_account_balance
    global atm_vault_balance
    in_money = input("Money nạp vào: ")
    print("Số tiền nạp vào: ", in_money, "thành công")
    user_account_balance += int(in_money)
    atm_vault_balance += int(in_money)
def output_money():
    global user_account_balance
    global atm_vault_balance
    out_money = int(input("Nhâp số tiền cần rút:"))
    if out_money < user_account_balance and out_money < atm_vault_balance and out_money > 0:
        print("Rút thành công", out_money)
        user_account_balance -= out_money
        atm_vault_balance -= out_money
        display_user_balance()
    elif out_money >user_account_balance:
        print("số tiền tài khoàn không đủ")
    elif out_money < atm_vault_balance:
        print("số tiền trong máy không đủ")
    else:
        print("số tiền không đủ")
def menu():
    return input("""============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
Vui lòng chọn giao dịch (1-4):""")
def main():
    while True:
        match menu():
            case "1":
                display_user_balance()
            case "2":
                input_money()
            case "3":
                output_money()
            case "4":
                break
            case _:
                print("Nhập lỗi")
main()