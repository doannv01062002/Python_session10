import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sns.set_theme(style="darkgrid")

# 1. Tạo dữ liệu
np.random.seed(10)
n = 100
hours = np.random.uniform(1, 10, n)
noise = np.random.normal(0, 1, n)
# Công thức: score = hours * 1.2 + noise
scores = hours * 1.2 + noise
# Chuẩn hóa điểm về thang 10 cho đẹp (tùy chọn, nhưng giữ nguyên theo công thức cũng được)
# Ở đây ta cứ để raw, nhưng clip lại cho không bị âm
scores = np.clip(scores, 0, 15) # Giả sử thang điểm mở rộng

df = pd.DataFrame({"hours": hours, "score": scores})

# 2. Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(8, 6))
sns.scatterplot(data=df, x="hours", y="score", color="purple", s=80, alpha=0.7, ax=ax)

ax.set_title("Mối quan hệ giữa Giờ học và Điểm số", fontsize=16)
ax.set_xlabel("Số giờ học")
ax.set_ylabel("Điểm số")

# Nhận xét
plt.figtext(0.5, -0.05, "Nhận xét: Có tương quan dương rõ rệt. Học càng nhiều, điểm càng cao.", 
            ha="center", fontsize=12, color="green")

# 3. Lưu và hiển thị
filename = "ex3_scatterplot.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
