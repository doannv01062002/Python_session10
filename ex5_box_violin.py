import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="ticks")

# 1. Tạo dữ liệu
np.random.seed(55)
n_per_group = 50
majors = ["CNTT"] * n_per_group + ["Kinh Tế"] * n_per_group + ["Ngôn Ngữ"] * n_per_group
scores = np.concatenate([
    np.random.normal(8.0, 1.5, n_per_group), # CNTT: Giỏi nhưng lệch nhiều
    np.random.normal(7.0, 0.5, n_per_group), # Kinh Tế: Đều đều
    np.random.normal(7.5, 2.0, n_per_group)  # Ngôn Ngữ: Phân tán rộng
])
# Tạo vài outlier cho CNTT
scores[0] = 2.0 
scores[1] = 3.0

df = pd.DataFrame({"major": majors, "score": scores})

# 2. Vẽ biểu đồ
fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Boxplot
sns.boxplot(data=df, x="major", y="score", palette="Set2", ax=axes[0])
axes[0].set_title("Boxplot: Quan sát ngoại lai & Trung vị")

# Violinplot
sns.violinplot(data=df, x="major", y="score", palette="Set2", ax=axes[1])
axes[1].set_title("Violinplot: Quan sát hình dáng phân phối")

# Nhận xét
print("Nhận xét:")
print("- CNTT: Có giá trị ngoại lai thấp (nhìn Boxplot).")
print("- Kinh Tế: Điểm tập trung cao, ít biến động (bụng Violin ngắn và phình to).")
print("- Ngôn Ngữ: Điểm phân tán rộng nhất (Violin dài).")

# 3. Lưu và hiển thị
filename = "ex5_box_violin.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
