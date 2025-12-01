import seaborn as sns
import matplotlib.pyplot as plt

# Thiết lập giao diện mặc định của Seaborn cho đẹp hơn
sns.set_theme(style="whitegrid")

# Tải bộ dữ liệu mẫu 'penguins' (chim cánh cụt) có sẵn trong Seaborn
# Dữ liệu này chứa thông tin về các loài chim cánh cụt, bao gồm độ dài mỏ, độ dài cánh, v.v.
df = sns.load_dataset("penguins")

# In ra 5 dòng đầu tiên để xem dữ liệu
print("Dữ liệu mẫu Penguins:")
print(df.head())

# ==========================================
# Lesson 1: Biểu đồ Phân phối (Distribution Plots)
# Mục tiêu: Hiểu cách dữ liệu được phân bố (tập trung ở đâu, trải rộng ra sao, có lệch không).
# ==========================================

# Tạo một khung hình (figure) chứa 3 biểu đồ con (subplots) để dễ so sánh
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
fig.suptitle('Lesson 1: Các loại biểu đồ phân phối trong Seaborn', fontsize=16)

# ------------------------------------------
# 1. Histplot (Histogram Plot) - Biểu đồ tần suất
# ------------------------------------------
# Ý nghĩa: Chia dữ liệu thành các khoảng (bins) và đếm số lượng quan sát trong mỗi khoảng.
# Khi nào dùng: Khi bạn muốn xem tần suất xuất hiện của các giá trị.
sns.histplot(data=df, x="flipper_length_mm", kde=True, color="skyblue", ax=axes[0])
axes[0].set_title("1. Histplot (Biểu đồ tần suất)")
axes[0].set_xlabel("Độ dài cánh (mm)")
axes[0].set_ylabel("Số lượng")
# Giải thích thêm:
# - kde=True: Vẽ thêm đường cong mật độ (Kernel Density Estimate) đè lên để thấy xu hướng mượt mà.

# ------------------------------------------
# 2. Kdeplot (Kernel Density Estimate Plot) - Biểu đồ mật độ
# ------------------------------------------
# Ý nghĩa: Ước lượng hàm mật độ xác suất của biến liên tục. Nó làm "mượt" histogram.
# Khi nào dùng: Khi bạn muốn xem hình dáng phân phối một cách mượt mà, không bị ảnh hưởng bởi việc chia khoảng (bins) như histogram.
sns.kdeplot(data=df, x="flipper_length_mm", hue="species", fill=True, alpha=0.5, ax=axes[1])
axes[1].set_title("2. Kdeplot (Biểu đồ mật độ)")
axes[1].set_xlabel("Độ dài cánh (mm)")
axes[1].set_ylabel("Mật độ")
# Giải thích thêm:
# - hue="species": Phân tách và tô màu khác nhau cho từng loài chim cánh cụt.
# - fill=True: Tô màu vùng dưới đường cong.

# ------------------------------------------
# 3. Distplot (Distribution Plot) - Cũ (Deprecated)
# ------------------------------------------
# Ý nghĩa: Đây là hàm cũ, kết hợp cả histogram và kde.
# Lưu ý: Hàm này sắp bị loại bỏ trong các phiên bản Seaborn tương lai. Nên dùng histplot hoặc kdeplot thay thế.
# Tuy nhiên, trong ảnh bài học có nhắc đến nên ta vẫn demo.
sns.distplot(df["flipper_length_mm"].dropna(), color="orange", ax=axes[2])
axes[2].set_title("3. Distplot (Cũ - Đã lỗi thời)")
axes[2].set_xlabel("Độ dài cánh (mm)")
# Giải thích thêm:
# - .dropna(): Cần loại bỏ giá trị rỗng (NaN) trước khi đưa vào distplot (các hàm mới tự xử lý tốt hơn).

plt.tight_layout()
plt.show()
