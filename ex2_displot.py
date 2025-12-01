import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

sns.set_theme(style="whitegrid")

# 1. Tạo dữ liệu
np.random.seed(42)
n = 300
subjects = np.random.choice(["Toán", "Lý", "Hóa"], size=n)
# Tạo điểm số khác nhau cho từng môn để thấy sự khác biệt
scores = []
for s in subjects:
    if s == "Toán":
        scores.append(np.random.normal(7.5, 1.2))
    elif s == "Lý":
        scores.append(np.random.normal(6.5, 1.5))
    else: # Hóa
        scores.append(np.random.normal(8.0, 1.0))
scores = np.clip(scores, 0, 10)

df = pd.DataFrame({"subject": subjects, "score": scores})

# 2. Vẽ biểu đồ displot
# displot là figure-level function, trả về FacetGrid
g = sns.displot(data=df, x="score", hue="subject", kind="kde", fill=True, height=6, aspect=1.5, alpha=0.3)

g.fig.suptitle("Phân phối điểm số các môn học", fontsize=16, y=1.02)

# Nhận xét
print("Nhận xét:")
print("- Môn Hóa có phổ điểm cao nhất (đỉnh dịch về phía phải).")
print("- Môn Lý có điểm trung bình thấp hơn và phân tán rộng hơn.")

# 3. Lưu và hiển thị
filename = "ex2_displot.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
