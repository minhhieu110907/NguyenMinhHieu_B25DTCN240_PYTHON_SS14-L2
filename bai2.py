# Hàm cộng điểm thưởng
def add_reward_points(points_earned,total_points = 100):
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    print("Tổng điểm hiện tại của khách hàng:", total_points)

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)


# Lỗi UnboundLocalError. Khắc phục bằng cách dùng tham số mặc định.