import logging
import os
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


class InvalidAmountError(Exception):
    """Ngoại lệ xảy ra khi số tiền giao dịch nhỏ hơn hoặc bằng 0."""

    pass


class InsufficientBalanceError(Exception):
    """Ngoại lệ xảy ra khi số dư ví không đủ để thực hiện chuyển tiền."""

    pass


def deposit(balance: int, amount: int) -> int:
    """Xử lý nạp tiền vào ví.

    Args:
        balance: Số dư hiện tại của ví.
        amount: Số tiền muốn nạp.

    Returns:
        int: Số dư mới sau khi nạp thành công.

    Raises:
        InvalidAmountError: Nếu số tiền nạp <= 0.
    """
    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise InvalidAmountError()

    new_balance = balance + amount
    logging.info(
        f"Deposit successful: +{amount} VND. "
        f"Current Balance: {new_balance}"
    )
    return new_balance


def transfer(balance: int, phone: str, amount: int) -> int:
    """Xử lý chuyển tiền từ ví đến số điện thoại người nhận.

    Args:
        balance: Số dư hiện tại của ví.
        phone: Số điện thoại nhận tiền (10 chữ số).
        amount: Số tiền muốn chuyển.

    Returns:
        int: Số dư mới sau khi chuyển thành công.

    Raises:
        InvalidAmountError: Nếu số tiền chuyển <= 0.
        InsufficientBalanceError: Nếu số tiền chuyển lớn hơn số dư.
    """
    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise InvalidAmountError()

    if amount > balance:
        logging.error(
            f"InsufficientBalanceError: Attempted to transfer {amount} "
            f"VND with balance {balance} VND."
        )
        raise InsufficientBalanceError()

    if amount >= 10000000:
        logging.warning(
            f"High value transaction detected: {amount} VND to {phone}"
        )

    new_balance = balance - amount
    logging.info(
        f"Transfer successful: -{amount} VND to {phone}. "
        f"Current Balance: {new_balance}"
    )
    return new_balance


def check_balance(balance: int) -> None:
    """Ghi log khi người dùng thực hiện truy vấn số dư."""
    logging.info(f"Balance checked. Current Balance: {balance}")


def display_menu() -> None:
    """Hiển thị menu tương tác của Ví MoMo Giả Lập."""
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem số dư hiện tại")
    print("4. Thoát chương trình")
    print("===============================================")


def get_valid_amount(prompt_message: str) -> int:
    """Yêu cầu người dùng nhập số tiền cho đến khi hợp lệ (phải là số)."""
    while True:
        try:
            user_input = input(prompt_message)
            amount = int(user_input)
            return amount
        except ValueError:
            logging.error("ValueError: Invalid numeric input for deposit.")
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")


def get_valid_phone(prompt_message: str) -> str:
    """Yêu cầu nhập số điện thoại người nhận đúng định dạng 10 chữ số."""
    while True:
        phone = input(prompt_message).strip()
        if re.match(r"^\d{10}$", phone):
            return phone
        print("Lỗi: Số điện thoại không hợp lệ (phải bao gồm đúng 10 số).")


def main() -> None:
    """Luồng điều hướng chính của ứng dụng CLI."""
    wallet_balance = 0

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("\n--- NẠP TIỀN VÀO VÍ ---")
            try:
                amount = get_valid_amount("Nhập số tiền cần nạp: ")
                wallet_balance = deposit(wallet_balance, amount)
                print(f"\nNạp tiền thành công: +{amount:,} VND")
                print(f"Số dư hiện tại: {wallet_balance:,} VND")
            except InvalidAmountError:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")

        elif choice == "2":
            print("\n--- CHUYỂN TIỀN ---")
            phone = get_valid_phone("Nhập số điện thoại người nhận: ")
            try:
                amount = get_valid_amount("Nhập số tiền cần chuyển: ")
                wallet_balance = transfer(wallet_balance, phone, amount)
                print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
                print(f"Số tiền đã chuyển: {amount:,} VND")
                print(f"Số dư còn lại: {wallet_balance:,} VND")
            except InvalidAmountError:
                print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            except InsufficientBalanceError:
                print("Giao dịch thất bại: Số dư của bạn không đủ.")
                print(f"Số dư hiện tại: {wallet_balance:,} VND")

        elif choice == "3":
            print("\n--- SỐ DƯ VÍ MOMO ---")
            check_balance(wallet_balance)
            print(f"Số dư hiện tại: {wallet_balance:,} VND")

        elif choice == "4":
            print("\nCảm ơn bạn đã sử dụng dịch vụ.")
            logging.info("System shutdown")
            break
        else:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 4.")


if __name__ == "__main__":
    main()