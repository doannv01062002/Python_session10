import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="whitegrid")

# 1. Tạo dữ liệu
np.random.seed(99)
classes = ["A"] * 30 + ["B"] * 30 + ["C"] * 30
scores = np.concatenate([
    np.random.normal(8.5, 0.5, 30), # Lớp A giỏi
    np.random.normal(6.5, 1.0, 30), # Lớp B khá
    np.random.normal(7.5, 0.8, 30)  # Lớp C trung bình
])
df = pd.DataFrame({"class": classes, "score": scores})

# 2. Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(8, 6))
# ci="sd" để hiển thị độ lệch chuẩn thay vì khoảng tin cậy 95%
sns.barplot(data=df, x="class", y="score", palette="viridis", errorbar="sd", ax=ax)

ax.set_title("So sánh điểm trung bình các lớp", fontsize=16)
ax.set_xlabel("Lớp")
ax.set_ylabel("Điểm trung bình")

# Nhận xét
print("Nhận xét:")
print("- Lớp A có điểm trung bình cao nhất.")
print("- Lớp B có điểm thấp nhất và độ biến động (vạch đen) lớn nhất.")

# 3. Lưu và hiển thị
filename = "ex4_barplot.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
