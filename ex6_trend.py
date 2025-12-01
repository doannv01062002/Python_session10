import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="darkgrid")

# 1. Tạo dữ liệu
np.random.seed(123)
days = np.arange(1, 31)
# Xu hướng tăng dần + biến động ngẫu nhiên
sales = 100 + days * 2 + np.random.normal(0, 10, 30)
df = pd.DataFrame({"day": days, "sales": sales})

# 2. Vẽ biểu đồ
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Lineplot
sns.lineplot(data=df, x="day", y="sales", marker="o", ax=axes[0])
axes[0].set_title("Lineplot: Biến động doanh thu theo ngày")

# Regplot
sns.regplot(data=df, x="day", y="sales", color="red", ax=axes[1])
axes[1].set_title("Regplot: Xu hướng tổng quát")

# Nhận xét
print("Nhận xét:")
print("- Doanh thu có xu hướng tăng theo thời gian (đường hồi quy đi lên).")
print("- Có biến động lên xuống hàng ngày nhưng không quá thất thường.")

# 3. Lưu và hiển thị
filename = "ex6_trend.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
