import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="ticks")

# 1. Tạo dữ liệu
np.random.seed(2024)
months = np.tile(np.arange(1, 13), 3) # 12 tháng * 3 nhóm
categories = np.repeat(["Shoes", "Clothes", "Bags"], 12)
# Doanh thu:
# - Shoes: Tăng đều
# - Clothes: Biến động mạnh theo mùa
# - Bags: Ổn định thấp
revenue = []
for cat in ["Shoes", "Clothes", "Bags"]:
    if cat == "Shoes":
        rev = np.linspace(100, 200, 12) + np.random.normal(0, 5, 12)
    elif cat == "Clothes":
        rev = 150 + 50 * np.sin(np.linspace(0, 3.14, 12)) + np.random.normal(0, 10, 12)
    else:
        rev = np.random.normal(80, 5, 12)
    revenue.extend(rev)

df = pd.DataFrame({"month": months, "category": categories, "revenue": revenue})

# 2. Vẽ biểu đồ
fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# Lineplot: Xu hướng theo thời gian
sns.lineplot(data=df, x="month", y="revenue", hue="category", marker="o", ax=axes[0])
axes[0].set_title("Xu hướng doanh thu theo tháng")

# Violinplot: Phân phối và độ ổn định
sns.violinplot(data=df, x="category", y="revenue", ax=axes[1])
axes[1].set_title("Phân phối doanh thu từng nhóm")

# Regplot: Xu hướng tổng quan (gộp chung hoặc tách riêng - ở đây vẽ gộp để xem xu hướng chung toàn cửa hàng)
# Nếu muốn tách riêng thì dùng lmplot (figure-level) hoặc vẽ từng cái.
# Đề bài yêu cầu regplot để xem xu hướng tăng giảm. Ta vẽ regplot cho toàn bộ dữ liệu để xem tổng thể.
sns.regplot(data=df, x="month", y="revenue", scatter_kws={"alpha":0.3}, line_kws={"color":"red"}, ax=axes[2])
axes[2].set_title("Xu hướng doanh thu tổng thể")

# Nhận xét
print("Phân tích:")
print("- Shoes: Tăng trưởng đều đặn nhất (Lineplot đi lên).")
print("- Bags: Ổn định nhưng doanh thu thấp (Violinplot ngắn và thấp).")
print("- Clothes: Biến động mạnh nhất (Violinplot dài).")
print("- Xu hướng chung: Tăng nhẹ (Regplot).")

# 3. Lưu và hiển thị
filename = "ex8_advanced.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
