# Phan 1: Phan tich va de xuat giai phap

# 1. Phan tich Input / Output

# Input:
# - age
#   + Kieu du lieu: int
#   + Dieu kien: < 75
#
# - systolic_blood_pressure
#   + Kieu du lieu: int
#   + Dieu kien: tu 90 den 140
#
# - blood_sugar
#   + Kieu du lieu: int
#   + Dieu kien: < 150

# Edge case:
# - Neu mot trong cac gia tri am
#   -> Bao loi du lieu khong hop le

# Output:
# - "DU DIEU KIEN PHAU THUAT"
# - "TU CHOI PHAU THUAT"
# - "Du lieu nhap vao khong hop le"


# 2. De xuat giai phap

# Giai phap 1: Gop dieu kien

# Vi du:
#
# if age < 75 and systolic_blood_pressure >= 90 and ...:
#     du dieu kien
# else:
#     tu choi

# Uu diem:
# - Code ngan gon
# - It dong lenh
#
# Nhuoc diem:
# - Kho doc khi dieu kien dai
# - Kho mo rong


# Giai phap 2: Dieu kien long nhau

# Vi du:
#
# if age < 75:
#     if huyet_ap hop le:
#         if duong_huyet hop le:
#             du dieu kien

# Uu diem:
# - De theo doi tung dieu kien
# - De thong bao loi chi tiet
#
# Nhuoc diem:
# - Nhieu muc thut le
# - Code dai hon


# 3. Bang so sanh

# - Do ngan gon
#   + Gop dieu kien: tot hon
#   + Long nhau: trung binh

# - Do de doc
#   + Gop dieu kien: kho hon khi dieu kien dai
#   + Long nhau: de theo doi tung buoc

# - Gia tri y khoa
#   + Gop dieu kien: thong bao chung chung
#   + Long nhau: co the thong bao chi tiet

# - Do phuc tap
#   + Gop dieu kien: thap
#   + Long nhau: cao hon


# 4. Chot lua chon

# Em chon giai phap dieu kien long nhau vi:
# - De kiem tra tung chi so
# - De mo rong sau nay
# - Phu hop voi bai toan y khoa can do chinh xac cao



print("HE THONG SANG LOC TIEN PHAU THUAT")



age = int(input("Nhap tuoi benh nhan: "))

systolic_blood_pressure = int(
    input("Nhap huyet ap tam thu: ")
)

blood_sugar = int(
    input("Nhap duong huyet: ")
)



if (
    age < 0
    or systolic_blood_pressure < 0
    or blood_sugar < 0
):

    print("Du lieu nhap vao khong hop le")

else:


    if age < 75:

        if (
            systolic_blood_pressure >= 90
            and systolic_blood_pressure <= 140
        ):

            if blood_sugar < 150:

                print("DU DIEU KIEN PHAU THUAT")

            else:

                print("TU CHOI PHAU THUAT")
                print("Ly do: Duong huyet qua cao")

        else:

            print("TU CHOI PHAU THUAT")
            print("Ly do: Huyet ap ngoai nguong an toan")

    else:

        print("TU CHOI PHAU THUAT")
        print("Ly do: Tuoi vuot nguong cho phep")