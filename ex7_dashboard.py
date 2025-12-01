import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="whitegrid")

# 1. Tạo dữ liệu
np.random.seed(777)
n = 500
hours = np.random.uniform(1, 10, n)
major = np.random.choice(["A", "B", "C"], n)
# Điểm số phụ thuộc giờ học + khác biệt theo ngành
scores = hours * 1.0 + np.random.normal(0, 1.5, n)
# Cộng thêm điểm base cho từng ngành
for i in range(n):
    if major[i] == "A": scores[i] += 2
    elif major[i] == "B": scores[i] += 1
    else: scores[i] += 0
scores = np.clip(scores, 0, 15)

df = pd.DataFrame({"hours": hours, "score": scores, "major": major})

# 2. Vẽ Dashboard (3 biểu đồ)
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
# Gộp 2 ô hàng trên thành 1 tiêu đề lớn hoặc để trống, ở đây ta dùng layout 2x2 nhưng ô [0,0] là hist, [0,1] là scatter, [1,0-1] là boxplot

# Biểu đồ 1: Phân phối điểm (Histplot)
sns.histplot(data=df, x="score", kde=True, ax=axes[0, 0], color="teal")
axes[0, 0].set_title("Phân phối điểm số")

# Biểu đồ 2: Quan hệ Giờ học - Điểm (Scatterplot)
sns.scatterplot(data=df, x="hours", y="score", hue="major", alpha=0.6, ax=axes[0, 1])
axes[0, 1].set_title("Tương quan Giờ học vs Điểm số")

# Biểu đồ 3: So sánh các nhóm (Boxplot) - Chiếm cả hàng dưới
# Xóa 2 axes dưới cũ và tạo 1 axes mới trải dài (hoặc dùng GridSpec, nhưng đơn giản nhất là vẽ lên axes[1,0] và ẩn axes[1,1] hoặc dùng plt.subplot)
# Cách đơn giản: dùng subplot_mosaic hoặc GridSpec. Ở đây ta dùng cách đơn giản là vẽ lên axes[1,0] và [1,1]
sns.boxplot(data=df, x="major", y="score", palette="Set3", ax=axes[1, 0])
axes[1, 0].set_title("So sánh điểm giữa các ngành")

# Ô [1,1] dùng để ghi nhận xét
axes[1, 1].axis("off")
text = """
KẾT LUẬN:
1. Phân phối điểm: Dạng chuông (chuẩn), tập trung quanh mức trung bình.
2. Quan hệ: Tương quan thuận, học nhiều điểm cao.
3. So sánh nhóm: Ngành A có điểm trung bình cao nhất, sau đó đến B và C.
"""
axes[1, 1].text(0.1, 0.5, text, fontsize=14, va="center")

plt.tight_layout()
filename = "ex7_dashboard.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
