import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="ticks", palette="pastel")

# Sử dụng lại bộ dữ liệu 'tips'
tips = sns.load_dataset("tips")

# ==========================================
# Lesson 3: Biểu đồ So sánh Nhóm (Categorical Plots)
# Mục tiêu: So sánh sự khác biệt của một biến số giữa các nhóm khác nhau (ví dụ: Nam vs Nữ, Bữa trưa vs Bữa tối).
# ==========================================

fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Lesson 3: Các loại biểu đồ so sánh nhóm trong Seaborn', fontsize=16)

# ------------------------------------------
# 1. Boxplot (Biểu đồ hộp)
# ------------------------------------------
# Ý nghĩa: Tóm tắt 5 thông số thống kê: Tối thiểu, Tứ phân vị thứ nhất (Q1), Trung vị (Median), Tứ phân vị thứ ba (Q3), Tối đa.
# Khi nào dùng: Khi muốn so sánh phân phối và phát hiện giá trị ngoại lai (outliers) giữa các nhóm.
sns.boxplot(data=tips, x="day", y="total_bill", hue="smoker", ax=axes[0])
axes[0].set_title("1. Boxplot (Biểu đồ hộp)")
axes[0].set_xlabel("Ngày trong tuần")
axes[0].set_ylabel("Tổng hóa đơn")
# Giải thích thêm:
# - Hộp chữ nhật: Chứa 50% dữ liệu ở giữa.
# - Đường gạch ngang trong hộp: Giá trị trung vị (Median).
# - Các điểm chấm đen bên ngoài: Giá trị ngoại lai (Outliers) - những hóa đơn quá cao hoặc quá thấp bất thường.

# ------------------------------------------
# 2. Violinplot (Biểu đồ đàn vĩ cầm)
# ------------------------------------------
# Ý nghĩa: Kết hợp Boxplot và Kdeplot. Nó cho thấy cả thống kê tóm tắt và hình dáng phân phối.
# Khi nào dùng: Khi Boxplot chưa đủ chi tiết để thấy mật độ dữ liệu.
sns.violinplot(data=tips, x="day", y="total_bill", hue="smoker", split=True, inner="quart", ax=axes[1])
axes[1].set_title("2. Violinplot (Biểu đồ vĩ cầm)")
axes[1].set_xlabel("Ngày trong tuần")
axes[1].set_ylabel("Tổng hóa đơn")
# Giải thích thêm:
# - split=True: Vẽ 2 nửa của "đàn vĩ cầm" cho 2 nhóm (Smoker/Non-smoker) ghép lại để dễ so sánh.
# - Bụng phình to: Nơi tập trung nhiều dữ liệu nhất.

# ------------------------------------------
# 3. Barplot (Biểu đồ cột)
# ------------------------------------------
# Ý nghĩa: Hiển thị giá trị trung bình (hoặc tổng) của mỗi nhóm kèm theo thanh sai số (error bar).
# Khi nào dùng: Khi muốn so sánh độ lớn trung bình giữa các nhóm.
sns.barplot(data=tips, x="sex", y="total_bill", hue="time", ax=axes[2])
axes[2].set_title("3. Barplot (Biểu đồ cột)")
axes[2].set_xlabel("Giới tính")
axes[2].set_ylabel("Tổng hóa đơn trung bình")
# Giải thích thêm:
# - Chiều cao cột: Giá trị trung bình (mean) của tổng hóa đơn.
# - Vạch đen trên đầu cột: Khoảng tin cậy (Confidence Interval), cho biết độ chính xác của giá trị trung bình ước lượng.

plt.tight_layout()
plt.show()
