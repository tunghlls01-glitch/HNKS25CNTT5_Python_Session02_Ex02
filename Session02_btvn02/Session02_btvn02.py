# phân tích lỗi
# toán tử đang sử dụng sai là or
# or sẽ trả về true nếu 1 cái đúng 
# vì thế khi test donor_age = 16, donor_weight = 55
# donor_age không thỏa mãn nhưng donor_weight lại thỏa mãn 
# dẫn đến in đủ điều kiện
# vì vậy nên đổi or thành and để 2 điều kiện phải cùng thỏa mãn mới in ra đủ kiều kiện
# sửa 
print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")