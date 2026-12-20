#1. Tạo frame
import pandas as pd
tieude = ["Họ và tên:", "Điểm chuyên cần:", "Điểm giữa kì: ", "Điểm cuối kì: "]
nguoi1 = ["An", 9, 8, 7]
nguoi2 = ["Bảo", 9, 9, 8]
nguoi3 = ["Cường", 7, 10, 6]
nguoi4 = ["Duyên", 9, 9.5, 9]
nguoi5 = ["Đạt", 5, 7, 6]
nguoi6 = ["Giang",3, 6, 8]
nguoi7 = ["Ngân", 9, 9, 9]
nguoi8 = ["Nhi", 9, 10, 9]
nguoi9 = ["Nguyên", 9.5, 9, 8]
nguoi10 = ["Thi", 9, 10, 9.5]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
#2. Tính điểm tổng kết
df = pd.DataFrame(ds, columns=["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ"])
df["Tong_ket"]=(
    0.2*df["Chuyên cần"]
    +0.3*df["Giữa kỳ"]
    +0.5*df["Cuối kỳ"]
).round(2)
#3. Xếp loại sinh viên
def tinh(nguoi):
  dtk = round(0.2*nguoi[1]+0.3*nguoi[2]+0.5*nguoi[3], 2)
  for i in range(4):
    print(tieude[i], nguoi[i])
  print("Điểm tổng kết: ", dtk)
  if 8.5<= dtk:
    print("Chúc mừng bạn, bạn đạt loại Giỏi")
  elif 7<=dtk<8.5:
    print("Bạn đạt loại Khá")
  elif 5.0<=dtk<7:
    print("Bạn đạt loại trung bình")
  else:
    print("Bạn đạt loại yếu")
  print("**************")
for item in ds:
  tinh(item)
#4. Thống kê.
dtb = round(df["Tong_ket"].mean(), 2)
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"]>= 5).sum()
print("\n Điểm trung bình lớp:", dtb)
print("Sinh viên cao điểm nhất:", sv_cao_nhat['Họ tên'], "-", sv_cao_nhat['Tong_ket'])
print("Sinh viên thấp điểm nhất:", sv_thap_nhat['Họ tên'], "-", sv_thap_nhat['Tong_ket'])
print("Số sinh viên đạt:", so_sv_dat)
#5. Trực quan hoá
import matplotlib.pyplot as plt
plt.figure(figsize=(10,5))
plt.bar(df["Họ tên"], df["Tong_ket"])
plt.title("BIỂU ĐỒ ĐIỂM TỔNG KẾT SINH VIÊN")
plt.xlabel("Họ tên sinh viên")
plt.ylabel("Điểm tổng kết")
plt.ylim(0,10)
plt.xticks(rotation=45)
#6. Tạo Web App bằng Streamlit
import streamlit as st
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
# Xếp loại sinh viên
def xep_loai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    elif dtk >= 7:
        return "Khá"
    elif dtk >= 5:
        return "Trung bình"
    else:
        return "Yếu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
# Hiển thị bảng điểm
st.subheader("Bảng điểm sinh viên")
st.dataframe(df.rename(columns={
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
}), hide_index=True)
# Thống kê
st.subheader("Thống kê điểm")
st.write("Điểm trung bình lớp:", dtb)
st.write("Sinh viên cao điểm nhất:",
         sv_cao_nhat["Họ tên"], "-",
         sv_cao_nhat["Tong_ket"])
st.write("Sinh viên thấp điểm nhất:",
         sv_thap_nhat["Họ tên"], "-",
         sv_thap_nhat["Tong_ket"])
st.write("Số sinh viên đạt:", so_sv_dat)
# Chọn sinh viên
st.subheader("Thông tin sinh viên")
ten = st.selectbox("Chọn sinh viên:", df["Họ tên"])
sv = df[df["Họ tên"] == ten].iloc[0]
st.write("Điểm chuyên cần:", sv["Chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Cuối kỳ"])
st.write("Điểm tổng kết:", sv["Tong_ket"])
st.write("Xếp loại:", sv["Xep_loai"])
# Hiển thị biểu đồ
st.subheader("Biểu đồ điểm tổng kết")
st.pyplot(plt.gcf())
plt.close()
# Thông tin người thực hiện
st.caption("Võ Hoàng Hiếu My - MSSV: 082308005703")
