import unittest
from main import (
    deposit,
    transfer,
    InvalidAmountError,
    InsufficientBalanceError,
)


class TestMomoWallet(unittest.TestCase):
    """Bộ kiểm thử đơn vị cho các hàm xử lý nghiệp vụ ví MoMo."""

    def test_deposit_success(self):
        """Kiểm tra việc nạp số tiền hợp lệ có tăng số dư chính xác không."""
        initial_balance = 0
        amount_to_add = 500000
        new_balance = deposit(initial_balance, amount_to_add)
        self.assertEqual(new_balance, 500000)

    def test_transfer_insufficient_balance(self):
        """Kiểm tra xem hàm chuyển tiền có raise lỗi khi số dư thấp hơn

        số tiền cần chuyển hay không.
        """
        current_balance = 300000
        target_phone = "0987654321"
        transfer_amount = 500000

        with self.assertRaises(InsufficientBalanceError):
            transfer(current_balance, target_phone, transfer_amount)

    def test_invalid_amount(self):
        """Kiểm tra xem hệ thống có trả về InvalidAmountError khi nạp

        hoặc chuyển số tiền âm hay không.
        """
        current_balance = 100000

        # Kiểm tra lỗi với hàm nạp tiền âm
        with self.assertRaises(InvalidAmountError):
            deposit(current_balance, -50000)

        # Kiểm tra lỗi với hàm chuyển tiền âm
        with self.assertRaises(InvalidAmountError):
            transfer(current_balance, "0987654321", -20000)


if __name__ == "__main__":
    unittest.main()