import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="darkgrid")

# Tải 2 bộ dữ liệu mẫu:
# 1. 'tips': Thông tin về tiền tip tại nhà hàng (hóa đơn, tiền tip, giới tính, ngày, v.v.)
tips = sns.load_dataset("tips")
# 2. 'fmri': Dữ liệu tín hiệu não theo thời gian
fmri = sns.load_dataset("fmri")

print("Dữ liệu mẫu Tips:")
print(tips.head())

# ==========================================
# Lesson 2: Biểu đồ Quan hệ (Relationship Plots)
# Mục tiêu: Xem xét mối tương quan giữa 2 biến số (ví dụ: hóa đơn tăng thì tiền tip có tăng không?).
# ==========================================

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Lesson 2: Các loại biểu đồ quan hệ trong Seaborn', fontsize=16)

# ------------------------------------------
# 1. Scatterplot (Biểu đồ phân tán)
# ------------------------------------------
# Ý nghĩa: Hiển thị từng điểm dữ liệu để xem xu hướng chung.
# Khi nào dùng: Khi muốn xem mối quan hệ giữa 2 biến liên tục.
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", style="time", s=100, ax=axes[0])
axes[0].set_title("1. Scatterplot (Biểu đồ phân tán)")
axes[0].set_xlabel("Tổng hóa đơn")
axes[0].set_ylabel("Tiền tip")
# Giải thích thêm:
# - hue="time": Tô màu khác nhau cho bữa trưa (Lunch) và bữa tối (Dinner).
# - style="time": Dùng ký hiệu khác nhau (tròn, chéo...) cho các nhóm.
# - s=100: Kích thước điểm dữ liệu.

# ------------------------------------------
# 2. Lineplot (Biểu đồ đường)
# ------------------------------------------
# Ý nghĩa: Vẽ đường nối các điểm dữ liệu, thường dùng cho dữ liệu chuỗi thời gian.
# Khi nào dùng: Khi muốn xem sự thay đổi của một biến theo thời gian hoặc theo một trình tự.
sns.lineplot(data=fmri, x="timepoint", y="signal", hue="event", style="event", ax=axes[1])
axes[1].set_title("2. Lineplot (Biểu đồ đường)")
axes[1].set_xlabel("Thời gian")
axes[1].set_ylabel("Tín hiệu")
# Giải thích thêm:
# - Đường đậm là giá trị trung bình.
# - Vùng mờ xung quanh là khoảng tin cậy (confidence interval - mặc định 95%), cho biết độ biến động của dữ liệu.

# ------------------------------------------
# 3. Regplot (Regression Plot) - Biểu đồ hồi quy
# ------------------------------------------
# Ý nghĩa: Vẽ biểu đồ phân tán kèm theo một đường hồi quy tuyến tính.
# Khi nào dùng: Khi muốn mô hình hóa mối quan hệ tuyến tính và dự đoán xu hướng.
sns.regplot(data=tips, x="total_bill", y="tip", color="g", ax=axes[2])
axes[2].set_title("3. Regplot (Biểu đồ hồi quy)")
axes[2].set_xlabel("Tổng hóa đơn")
axes[2].set_ylabel("Tiền tip")
# Giải thích thêm:
# - Đường thẳng: Đường hồi quy tuyến tính (Linear Regression) khớp nhất với dữ liệu.
# - Vùng mờ: Khoảng tin cậy của mô hình hồi quy.

plt.tight_layout()
plt.show()
