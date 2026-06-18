from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_code, employee_name):
        self.employee_code = employee_code
        self.employee_name = employee_name
        self.__working_hours = 0

    @property
    def employee_name(self):
        return self.__employee_name

    @employee_name.setter
    def employee_name(self, value):
        self.__employee_name = " ".join(value.strip().upper().split())

    @property
    def working_hours(self):
        return self.__working_hours

    def add_working_hours(self, hours):
        if hours <= 0:
            print("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
            return False
        self.__working_hours += hours
        return True

    @staticmethod
    def validate_employee_code(employee_code):
        return (employee_code.startswith("RKE") and len(employee_code) == 10)

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate <= 0:
            print("Muc luong khong hop le")
            return
        cls.base_salary_rate = new_rate

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return (self.working_hours + other.working_hours)

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return (self.working_hours < other.working_hours)

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass
    
class Lecturer(BaseEmployee):
    def __init__(self, employee_code, employee_name):
        super().__init__(employee_code, employee_name)
        self.teaching_slots = 0
        self.kpi = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self.add_working_hours(2)

    def update_kpi(self, progress):
        if progress <= 0:
            print("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
            return
        self.kpi = progress

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate + self.teaching_slots * 500000)
    
class AdmissionStaff(BaseEmployee):
    def __init__(self, employee_code, employee_name, kpi_target=100000000):
        super().__init__(employee_code, employee_name)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def update_kpi(self, progress):
        if progress <= 0:
            print("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
            return
        self.revenue_generated += progress

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate + self.revenue_generated * 0.05)
    
class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_code, employee_name, kpi_target=100000000):
        super().__init__(employee_code, employee_name)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def update_kpi(self, progress):
        if progress <= 0:
            print("So lieu cap nhat hieu suat khong duoc nho hon hoac bang 0")
            return
        self.revenue_generated += progress

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate + self.teaching_slots * 500000 + self.revenue_generated * 0.05)
    
class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[VCB Corporate] Dang giai ngan "
            f"{amount} VND "
            f"cho {employee.employee_code}"
        )
        
class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            f"[TCB Corporate] Dang giai ngan "
            f"{amount} VND "
            f"cho {employee.employee_code}"
        )
        
def execute_payroll(payment_service, employee, amount):
    if not hasattr(payment_service, "transfer_salary"):
        print("Cong dich vu ngan hang doanh nghiep khong hop le hoac chua duoc lien ket")
        return
    payment_service.transfer_salary(employee, amount)
    
employees = []
current_employee = None

def input_float(message):
    while True:
        value = input(message).replace(",", "")
        if not value.replace(".", "", 1).isdigit():
            print("Du lieu khong hop le!")
            continue
        value = float(value)
        
        if value <= 0:
            print("Gia tri phai lon hon 0")
            continue
        return value
    
def create_employee():
    global current_employee
    print("""
1. Lecturer
2. Admission Staff
3. Hybrid Manager
""")
    choice = input("Chon loai nhan su: ")
    employee_code = input("Nhap ma nhan su 10 ky tu: ")
    if not BaseEmployee.validate_employee_code(employee_code):
        print("Ma nhan su khong hop le! Phai bat dau bang RKE va dung 10 ky tu")
        return
    employee_name = input("Nhap ho va ten: ")
    match choice:
        case "1":
            employee = Lecturer(employee_code, employee_name)
            print("Tuyen dung Giang vien thanh cong!")

        case "2":
            employee = AdmissionStaff(employee_code, employee_name)
            print("Tuyen dung Nhan vien tuyen sinh thanh cong!")

        case "3":
            employee = HybridManager(employee_code, employee_name)
            print("Tuyen dung Hybrid Manager thanh cong!")

        case _:
            print("Loai nhan su khong hop le!")
            return

    employees.append(employee)
    current_employee = employee
    print(f"Ten nhan su: {employee.employee_name}")
    
def show_info():
    if current_employee is None:
        print("Chua co nhan su!")
        return

    print("""
===== THONG TIN NHAN SU =====
""")
    print(f"Loai nhan su: {type(current_employee).__name__}")
    print(f"To chuc: {current_employee.company_name}")
    print(f"Ma nhan su: {current_employee.employee_code}")
    print(f"Ho ten: {current_employee.employee_name}")
    print(f"So gio lam viec: {current_employee.working_hours}")
    if hasattr(current_employee, "teaching_slots"):
        print(f"So ca da day: {current_employee.teaching_slots}")
        
    if hasattr(current_employee, "revenue_generated"):
        print(f"Doanh so: {current_employee.revenue_generated} VND")
        
    print("\nMRO:")
    for cls in type(current_employee).mro():
        print(cls.__name__)
        
def update_employee():
    if current_employee is None:
        print("Chua co nhan su!")
        return

    print("""
1. Ghi nhan tham gia dung lop
2. Cap nhat KPI / Doanh so
""")
    choice = input("Chon tac vu: ")
    match choice:
        case "1":
            if isinstance(current_employee,(Lecturer, HybridManager)):
                current_employee.conduct_class()
                print("Ghi nhan thanh cong!")
                print(f"So ca day: {current_employee.teaching_slots}")
                print(f"So gio lam viec: {current_employee.working_hours}")
            else:
                print("Nhan vien nay khong duoc phep day hoc!")

        case "2":
            progress = input_float("Nhap gia tri KPI / Doanh so: ")
            current_employee.update_kpi(progress)
            print("Cap nhat KPI thanh cong!")

        case _:
            print("Lua chon khong hop le!")
            
def calculate_salary_report():
    if current_employee is None:
        print("Chua co nhan su!")
        return
    salary = current_employee.calculate_salary()

    print("""
===== BAO CAO LUONG =====
""")
    print(f"Nhan su: {current_employee.employee_name}")
    print(f"Loai: {type(current_employee).__name__}")
    print(f"Luong co so: {current_employee.base_salary_rate}")
    print(f"So gio lam viec: {current_employee.working_hours}")
    print(f"Tong luong: {salary} VND")
    
def overloading_demo():
    if len(employees) < 2:
        print("Can it nhat 2 nhan su!")
        return
    print("Danh sach nhan su:")
    for index, employee in enumerate(employees):
        print(f"{index}. {employee.employee_name}")
    index = input("Chon nhan su doi ung: ")

    if not index.isdigit():
        print("Lua chon khong hop le!")
        return

    index = int(index)
    if index >= len(employees):
        print("Khong ton tai nhan su!")
        return
    other = employees[index]
    print("\nKet qua so sanh:")
    if current_employee < other:
        print("Nhan su hien tai co gio cong it hon")
    else:
        print("Nhan su hien tai co gio cong lon hon hoac bang")
    print(f"Tong gio cong: {current_employee + other}")
    
def payment():
    if current_employee is None:
        print("Chua co nhan su!")
        return

    print("""
1. Vietcombank Corporate
2. Techcombank Corporate
""")
    choice = input("Chon cong thanh toan: ")
    amount = input_float("Nhap so tien giai ngan: ")
    gateway = None
    match choice:
        case "1":
            gateway = (VietcombankCorporateService())

        case "2":
            gateway = (TechcombankCorporateService())

        case _:
            print("Lua chon khong hop le!")
            return
    execute_payroll(gateway,current_employee,amount)
    
def main():
    while True:
        choice = input("""
===== RIKKEI EDUCATION HR SIMULATOR PRO =====
1. Tuyen dung nhan su moi
2. Xem thong tin & MRO
3. Ghi nhan cong nhat & KPI
4. Tong hop quy luong
5. Operator Overloading
6. Giai ngan luong
7. Thoat
==============================================
Chon chuc nang (1-7): """)
        if not choice.isdigit():
            print("Lua chon khong hop le!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                create_employee()

            case 2:
                show_info()

            case 3:
                update_employee()

            case 4:
                calculate_salary_report()

            case 5:
                overloading_demo()

            case 6:
                payment()

            case 7:
                print("Cam on da su dung chuong trinh!")
                break

            case _:
                print("Lua chon khong hop le!")

if __name__ == "__main__":
    main()