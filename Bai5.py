import sys
patient_name = input('Nhập tên của bệnh nhân: ')
Age = int(input('Nhập tuổi của bệnh nhân: '))
SpO2 = int(input('Nồng độ oxy trong máu: '))
heart_rate = int(input('Nhịp tim - Nhịp/phút: '))
Health_insurance = input('Bệnh nhân có BHYT không(vui lòng chỉ nhập YES/NO): ')
patient_status = ''
price = 500000
if Age < 6 or Age > 80:
    price = 0
else:
    price = 500000

match Health_insurance:
    case "yes":
        price = price * 0.5
    case "no":
        price = 500000
    case _:
        print("Sai cú pháp yêu cầu")
        sys.exit()
        
if SpO2 < 90 or heart_rate > 120:
    patient_status = 'Báo động ĐỎ (Cấp cứu khẩn)'
elif 90 < SpO2 < 95 or 100 <= heart_rate <= 120:
    patient_status = 'Báo động VÀNG (Theo dõi sát)'
else:
    patient_status = 'XANH (Khám thường)'

print('-Kết quả-')
print(f'Tên bệnh nhân: {patient_name}')
print(f'Tuổi: {Age}')
print(f'Nồng độ oxy trong máu: {SpO2}')
print(f'Nhịp tim-Nhịp/phút: {heart_rate}')
print(f'BHYT: {Health_insurance}')
print(f'Tình trạng bệnh nhân: {patient_status}')
print(f'Tổng chi phí: {price}')