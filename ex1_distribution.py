import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Thiết lập giao diện
sns.set_theme(style="whitegrid")

# 1. Tạo dữ liệu
# Điểm thi ngẫu nhiên từ 0-10, phân phối chuẩn quanh mức 7, độ lệch chuẩn 1.5
np.random.seed(42) # Để kết quả tái lập được
scores = np.random.normal(loc=7, scale=1.5, size=200)
# Giới hạn điểm trong khoảng 0-10
scores = np.clip(scores, 0, 10)

# 2. Vẽ biểu đồ
fig, ax = plt.subplots(figsize=(10, 6))

# Histplot để xem tần suất
sns.histplot(scores, kde=True, bins=15, color="skyblue", ax=ax)

# Trang trí
ax.set_title("Phân phối điểm thi (Histplot + KDE)", fontsize=16)
ax.set_xlabel("Điểm số")
ax.set_ylabel("Số lượng sinh viên")

# Nhận xét (vẽ trực tiếp lên hình hoặc in ra console)
plt.figtext(0.5, -0.05, "Nhận xét: Điểm thi tập trung chủ yếu ở khoảng 6-8 điểm. Phân phối hơi lệch trái.", 
            ha="center", fontsize=12, style="italic", color="blue")

# 3. Lưu và hiển thị
plt.tight_layout()
filename = "ex1_distribution.png"
plt.savefig(filename, bbox_inches='tight')
print(f"Đã lưu ảnh biểu đồ vào: {filename}")
plt.show()
