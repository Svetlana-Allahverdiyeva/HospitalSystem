
# 🏥 Hospital Management System
### Python | Object-Oriented Programming (OOP)

## 📌 Layihə haqqında

Hospital Management System Python proqramlaşdırma dilində hazırlanmış xəstəxana idarəetmə sistemidir.

Layihənin əsas məqsədi xəstəxanada həkimlərin, pasiyentlərin və tibbi görüşlərin qeydiyyatını və idarə edilməsini təmin etməkdir.

Proqram Obyekt Yönümlü Proqramlaşdırmanın (OOP) əsas prinsiplərindən istifadə edilərək modulyar strukturda hazırlanmışdır.

---

## 🎯 Layihənin məqsədləri

- Həkimlərin sistemə əlavə edilməsi və məlumatlarının idarə olunması.
- Pasiyentlərin qeydiyyata alınması və məlumatlarının saxlanılması.
- Həkim və pasiyent arasında görüşlərin yaradılması.
- Təkrar ID və görüşlərin yoxlanılması.
- Məlumatların düzgünlüyünün yoxlanılması.
- OOP prinsiplərinin praktiki tətbiqi.

---

## ⚙️ Əsas funksionallıqlar

| Funksiya | Təsviri |
|---|---|
| Add Doctor | Sistemə yeni həkim əlavə edir. |
| Add Patient | Yeni pasiyentin qeydiyyatını aparır. |
| Show All Doctors | Bütün həkimlərin məlumatlarını göstərir. |
| Show All Patients | Bütün pasiyentlərin məlumatlarını göstərir. |
| Create Appointment | Həkim və pasiyent arasında görüş yaradır. |
| Show All Appointments | Qeydiyyata alınmış görüşləri göstərir. |
| Exit | Proqramdan çıxışı təmin edir. |

---

## 🧩 OOP prinsiplərinin tətbiqi

### 1. Encapsulation (İnkapsulyasiya)

Pasiyentlərin şəxsi tibbi məlumatlarının qorunması üçün Encapsulation prinsipindən istifadə edilmişdir.

- `__medicalHistory` Private atribut kimi yaradılmışdır.
- `getMedicalHistory()` metodu vasitəsilə məlumat əldə edilir.
- `updateMedicalHistory()` metodu vasitəsilə məlumatın dəyişdirilməsi idarə olunur.

Bu yanaşma məlumatların dəyişdirilməsinə nəzarət etməyə imkan verir.

### 2. Inheritance (Mirasalma)

Ortaq xüsusiyyətlərin təkrar yazılmasının qarşısını almaq üçün Inheritance prinsipindən istifadə edilmişdir.

- `Person` əsas sinifdir.
- `Doctor` sinfi `Person` sinfindən miras alır.
- `Patient` sinfi `Person` sinfindən miras alır.

`super()` funksiyası vasitəsilə ana sinfin konstruktoru və metodları çağırılır.

### 3. Composition (Kompozisiya)

Obyektlər arasında əlaqə yaratmaq üçün Composition prinsipindən istifadə edilmişdir.

`Hospital` sinfinin daxilində üç əsas obyekt siyahısı saxlanılır:

- `_doctors` – həkim obyektləri.
- `_patients` – pasiyent obyektləri.
- `_appointments` – görüş obyektləri.

`Appointment` sinfi isə həkim və pasiyent obyektlərini özündə saxlayır.

### 4. Access Modifiers (Giriş modifikatorları)

Layihədə məlumatların əlçatanlıq səviyyəsini göstərmək üçün üç növ atributdan istifadə edilmişdir.

| Növ | Nümunə | İstifadə məqsədi |
|---|---|---|
| Public | `name`, `patientID` | Ümumi istifadə |
| Protected | `_age`, `_bloodGroup` | Daxili istifadə |
| Private | `__medicalHistory` | Məlumatların gizlədilməsi |

Python-da Protected və Private adlandırma qaydaları mütləq giriş məhdudiyyəti deyil.

### 5. Method Overriding

`Doctor` və `Patient` siniflərində `showInfo()` metodu yenidən təyin edilmişdir.

`super().showInfo()` vasitəsilə `Person` sinfinin ümumi məlumatları göstərilir, daha sonra hər sinfə məxsus məlumatlar əlavə olunur.

---

## 📂 Layihənin strukturu

```text
HospitalSystem/
│
├── models/
│   ├── person.py
│   ├── doctor.py
│   ├── patient.py
│   ├── appointment.py
│   └── hospital.py
├── main.py
└── README.md
```

### Faylların təyinatı

| Fayl | Təyinatı |
|---|---|
| person.py | Ümumi Person sinfinin yaradılması |
| doctor.py | Doctor sinfinin və həkim məlumatlarının idarə edilməsi |
| patient.py | Patient sinfinin və pasiyent məlumatlarının idarə edilməsi |
| appointment.py | Görüş obyektinin yaradılması |
| hospital.py | Xəstəxananın əsas idarəetmə funksiyaları |
| main.py | Proqramın əsas menyusu və istifadəçi interfeysi |


---

## 🛡️ Məlumatların yoxlanılması

Proqramda məlumatların düzgün daxil edilməsini təmin etmək üçün müxtəlif yoxlamalar tətbiq edilmişdir:

- Ad və soyad boş ola bilməz.
- Yaş sıfırdan böyük olmalıdır.
- Telefon nömrəsi boş ola bilməz.
- Həkim və pasiyent ID-ləri müsbət olmalıdır.
- Təcrübə ili mənfi ola bilməz.
- Tibbi tarixçə və qan qrupu boş ola bilməz.
- Eyni ID ilə təkrar qeydiyyata icazə verilmir.
- Mövcud olmayan həkim və ya pasiyent üçün görüş yaradıla bilməz.
- Eyni həkim, pasiyent və tarixlə təkrar görüş yaradılmır.
- `try-except` vasitəsilə daxil edilən məlumatlarda yarana biləcək xətalar idarə olunur.

---

## 💻 İstifadə olunan texnologiyalar

- **Programming Language:** Python
- **Programming Paradigm:** Object-Oriented Programming
- **Concepts:** Encapsulation, Inheritance, Composition, Access Modifiers, Method Overriding
- **Error Handling:** try-except

---

## 🚀 Proqramın işə salınması

Layihəni kompüterinizə yüklədikdən sonra aşağıdakı addımları yerinə yetirin:

**1.** Layihənin əsas qovluğunu açın.

**2.** Terminalı başladın.

**3.** Aşağıdakı əmri icra edin:

```bash
python main.py
```

**4.** Ekranda görünən menyu vasitəsilə istədiyiniz əməliyyatı seçin.

---

## 📚 Öyrənilən biliklər

Bu layihə vasitəsilə aşağıdakı proqramlaşdırma bacarıqları praktiki olaraq tətbiq edilmişdir:

- Python-da sinif və obyektlərin yaradılması.
- Constructor (`__init__`) metodunun istifadəsi.
- Inheritance və Composition arasındakı fərqlər.
- Encapsulation və Access Modifiers.
- `super()` funksiyasının istifadəsi.
- Method Overriding.
- Siyahılar (Lists) ilə işləmək.
- Dövrlər və şərt operatorları.
- Funksiyaların və modulların təşkili.
- Exception Handling.

---


Python | Object-Oriented Programming (OOP)
