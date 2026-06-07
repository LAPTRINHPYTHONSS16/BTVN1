# Danh sách chẩn đoán hiện tại của bệnh nhân
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa chuỗi bằng cách gán lại kết quả
    clean_diagnosis = raw_diagnosis.strip().title()
    
    # Sử dụng append để thêm nguyên vẹn 1 phần tử vào danh sách
    current_list.append(clean_diagnosis)
    
    return current_list

# Bác sĩ nhập thêm chẩn đoán
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)

# Kết quả hiển thị
print(f"Hồ sơ bệnh án (Các chẩn đoán): {updated_diagnoses}")