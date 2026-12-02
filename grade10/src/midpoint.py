#%% md
# Միջանկյալ թեստ

### Python զրոյից · 11-րդ դասաժամ · 60 րոպե

Սա դասընթացի **միջանկյալ քննությունն** է։ Բոլոր առաջադրանքները գործնական են. ամեն մեկում
պետք է **գրել կոդ**։ Առաջադրանքները խմբավորված են ըստ թեմաների, և ամեն թեմայում դրանք
դասավորված են պարզից դեպի բարդ։ Ընդամենը 22 առաջադրանք է։

**Չգիտե՞ս ինչպես լուծել, անցիր հաջորդին** և վերջում վերադարձիր դրան։

#%% md
## Կանոններ

- **Սկզբում** մենյուից ընտրիր **File → Save a copy in Drive** և աշխատիր քո պատճենում։
- Ամեն բջջում `# your code here` տողից հետո գրիր քո կոդը և գործարկիր բջիջը (▶ կամ **Shift + Enter**)։
- Բջիջներ մի՛ ջնջիր, և մի՛ փոխիր արդեն գրված տվյալները, եթե առաջադրանքը դա չի պահանջում։
- Թեստի ընթացքում **չի կարելի** օգտվել ինտերնետից, AI-ից կամ ուրիշի օգնությունից։
- Ամեն առաջադրանք կամ արված է, կամ արված չէ։ Արդյունքը արված առաջադրանքների բաժինն է։
- **Ստուգումը խիստ է.** արդյունքը պետք է լինի ճիշտ և **ստացվի կոդով**, ոչ թե գրվի ձեռքով։

#%% md teacher
> **Instructor copy — never hand this notebook out.** Give participants
> `midpoint/midpoint.ipynb`. Each grey `teacher` cell below holds a reference solution and,
> where the task prints nothing, a check line. Marking rules: `midpoint/README.md`.

#%% md
---
# 1. Արժեքի տեսակները (թեմա 3)

#%% md
## Առաջադրանք 1 — Ո՞ր տեսակն է

`type()`-ով տպիր յուրաքանչյուր փոփոխականի տեսակը։

#%% code
name = "Anna"
grade = 9
average = 8.5
passed = True

# your code here

#%% code teacher
name = "Anna"
grade = 9
average = 8.5
passed = True

print(type(name))
print(type(grade))
print(type(average))
print(type(passed))

#%% md
## Առաջադրանք 2 — Փոխիր տեսակը

`a`-ն դարձրու **float**, իսկ `b`-ն՝ **int**։

#%% code
a = 5
b = 7.9

# your code here

#%% code teacher
a = 5
b = 7.9

a = float(a)
b = int(b)

# check: 5.0 7
print(a, b)

#%% md
---
# 2. Տեսակը փոխել և հարց տալ (թեմա 4)

#%% md
## Առաջադրանք 3 — Տեքստից ամբողջ թիվ

`grade_text`-ը տեքստ է։ Տպիր `grade_text`-ին **1 գումարած** արդյունքը։

#%% code
grade_text = "8"

# your code here

#%% code teacher
grade_text = "8"

print(int(grade_text) + 1)

#%% md
## Առաջադրանք 4 — Տեքստից կոտորակային թիվ

`height_text`-ին գումարիր `0.1`, արդյունքը `round()`-ով կլորացրու **2 նիշով** և տպիր։

#%% code
height_text = "1.62"

# your code here

#%% code teacher
height_text = "1.62"

print(round(float(height_text) + 0.1, 2))

#%% md
## Առաջադրանք 5 — Հարց օգտվողին

`input()`-ով հարցրու օգտվողի տարիքը (`"Age: "`) և տպիր, թե քանի տարեկան կլինի **հաջորդ տարի**։
Ստուգիր՝ մուտքագրելով `15`։

#%% code
# your code here

#%% code teacher interactive: 15
age = int(input("Age: "))
print(age + 1)

#%% md
---
# 3. Փոփոխականներ և f-տողեր (թեմա 5)

#%% md
## Առաջադրանք 6 — Երեք փոփոխական

Ստեղծիր երեք փոփոխական. `student_name`՝ `"Hayk"` արժեքով, `subject`՝ `"math"` արժեքով,
`grade`՝ `8` արժեքով։

#%% code
# your code here

#%% code teacher
student_name = "Hayk"
subject = "math"
grade = 8

# check: Hayk math 8
print(student_name, subject, grade)

#%% md
## Առաջադրանք 7 — Նոր արժեք

`grade`-ը **մեծացրու 2-ով**՝ օգտագործելով իր հին արժեքը։

#%% code
grade = 6

# your code here

#%% code teacher
grade = 6

grade = grade + 2

# check: 8
print(grade)

#%% md
## Առաջադրանք 8 — f-տող

**Մեկ f-տողով** տպիր նախադասությունը՝ օգտագործելով փոփոխականները (անունը, առարկան և
գնահատականը ձեռքով մի՛ գրիր)։

Պետք է տպվի.

```
Anna got 10 in math
```

#%% code
name = "Anna"
subject = "math"
grade = 10

# your code here

#%% code teacher
name = "Anna"
subject = "math"
grade = 10

print(f"{name} got {grade} in {subject}")

#%% md
---
# 4. Ցուցակներ (թեմա 6)

#%% md
## Առաջադրանք 9 — Ստեղծիր ցուցակ

Ստեղծիր `subjects` ցուցակը՝ `"math"`, `"biology"`, `"history"` տարրերով։

#%% code
# your code here

#%% code teacher
subjects = ["math", "biology", "history"]

# check: ['math', 'biology', 'history']
print(subjects)

#%% md
## Առաջադրանք 10 — Առաջինը և վերջինը

Ինդեքսով տպիր ցուցակի **առաջին** և **վերջին** անունները։

#%% code
names = ["Gor", "Anna", "Hayk", "Sona", "Lilit"]

# your code here

#%% code teacher
names = ["Gor", "Anna", "Hayk", "Sona", "Lilit"]

print(names[0], names[-1])

#%% md
## Առաջադրանք 11 — Քանակը և փոփոխությունը

1. **Կոդով** տպիր, թե քանի անուն կա ցուցակում
2. **Երկրորդ** անունը ինդեքսով փոխիր `"Mariam"`-ի

#%% code
names = ["Gor", "Anna", "Hayk", "Sona", "Lilit"]

# your code here

#%% code teacher
names = ["Gor", "Anna", "Hayk", "Sona", "Lilit"]

print(len(names))
names[1] = "Mariam"

# check: ['Gor', 'Mariam', 'Hayk', 'Sona', 'Lilit']
print(names)

#%% md
---
# 5. Աշխատանք ցուցակի հետ, tuple և set (թեմա 7)

#%% md
## Առաջադրանք 12 — Ավելացնել, հեռացնել, դասավորել

1. Ավելացրու `"Hayk"`-ին ցուցակի վերջում
2. Հեռացրու `"Gor"`-ին
3. Դասավորիր ցուցակը

#%% code
names = ["Sona", "Gor", "Anna"]

# your code here

#%% code teacher
names = ["Sona", "Gor", "Anna"]

names.append("Hayk")
names.remove("Gor")
names.sort()

# check: ['Anna', 'Hayk', 'Sona']
print(names)

#%% md
## Առաջադրանք 13 — Առաջին երեքը

Օգտագործելով երկու ինդեքս՝ տպիր ցուցակի **առաջին երեք** անունները։

#%% code
names = ["Anna", "Gor", "Hayk", "Lilit", "Sona"]

# your code here

#%% code teacher
names = ["Anna", "Gor", "Hayk", "Lilit", "Sona"]

print(names[0:3])

#%% md
## Առաջադրանք 14 — tuple

Ստեղծիր `school_days` tuple-ը՝ `"Mon"`, `"Tue"`, `"Wed"`, `"Thu"`, `"Fri"` տարրերով, և
**կոդով** տպիր, թե քանի օր կա դրանում։

#%% code
# your code here

#%% code teacher
school_days = ("Mon", "Tue", "Wed", "Thu", "Fri")

print(len(school_days))

#%% md
## Առաջադրանք 15 — set

Ցուցակում որոշ առարկաներ կրկնվում են։ **Կոդով** տպիր, թե քանի **տարբեր** առարկա կա։

#%% code
subjects = ["math", "art", "math", "biology", "art"]

# your code here

#%% code teacher
subjects = ["math", "art", "math", "biology", "art"]

print(len(set(subjects)))

#%% md
---
# 6. Բառարաններ (թեմա 8)

#%% md
## Առաջադրանք 16 — Ստեղծիր բառարան

Ստեղծիր `grades` բառարանը. `"Gor"` → `7`, `"Anna"` → `10`, `"Hayk"` → `4`։ Հետո տպիր
**Anna**-ի գնահատականը։

#%% code
# your code here

#%% code teacher
grades = {"Gor": 7, "Anna": 10, "Hayk": 4}

print(grades["Anna"])

#%% md
## Առաջադրանք 17 — Ավելացնել և ուղղել

1. Ավելացրու `"Sona"`-ին՝ `9` գնահատականով
2. `"Hayk"`-ի գնահատականը փոխիր `6`-ի

#%% code
grades = {"Gor": 7, "Anna": 10, "Hayk": 4}

# your code here

#%% code teacher
grades = {"Gor": 7, "Anna": 10, "Hayk": 4}

grades["Sona"] = 9
grades["Hayk"] = 6

# check: {'Gor': 7, 'Anna': 10, 'Hayk': 6, 'Sona': 9}
print(grades)

#%% md
## Առաջադրանք 18 — Ջնջել և ստուգել

1. Ջնջիր `"Gor"`-ին
2. **Կոդով** ստուգիր և տպիր՝ կա՞ արդյոք `"Gor"`-ը բառարանում

#%% code
grades = {"Gor": 7, "Anna": 10, "Hayk": 6}

# your code here

#%% code teacher
grades = {"Gor": 7, "Anna": 10, "Hayk": 6}

del grades["Gor"]
print("Gor" in grades)

# check: {'Anna': 10, 'Hayk': 6}
print(grades)

#%% md
---
# 7. Առաջին որոշումը — if և else (թեմա 9)

#%% md
## Առաջադրանք 19 — Միայն if

Եթե `grade`-ը **9 կամ ավելի** է, տպիր `excellent`։ Հակառակ դեպքում ոչինչ պետք չէ տպել։

Ստուգիր՝ փոխելով `10`-ը `6`-ով։

#%% code
grade = 10

# your code here

#%% code teacher
grade = 10

if grade >= 9:
    print("excellent")

#%% md
## Առաջադրանք 20 — if և else

Եթե `grade`-ը **5 կամ ավելի** է, տպիր `passed`, հակառակ դեպքում տպիր `failed`։

Ստուգիր՝ փոխելով `4`-ը `8`-ով։

#%% code
grade = 4

# your code here

#%% code teacher
grade = 4

if grade >= 5:
    print("passed")
else:
    print("failed")

#%% md
---
# 8. Երկուսից ավելի ելք — elif (թեմա 10)

#%% md
## Առաջադրանք 21 — Երեք ելք

- **9 կամ ավելի** → `excellent`
- **5 կամ ավելի** → `good`
- մնացած դեպքերում → `weak`

Ստուգիր `10` և `3` գնահատականներով։

#%% code
grade = 7

# your code here

#%% code teacher
grade = 7

if grade >= 9:
    print("excellent")
elif grade >= 5:
    print("good")
else:
    print("weak")

#%% md
## Առաջադրանք 22 — Չորս ելք

Կանոնը՝ այս հերթականությամբ.

- **9 կամ ավելի** → `excellent`
- **7 կամ ավելի** → `good`
- **5 կամ ավելի** → `satisfactory`
- մնացած դեպքերում → `failed`

Ստուգիր `10`, `7` և `2` գնահատականներով։

#%% code
grade = 5

# your code here

#%% code teacher
grade = 5

if grade >= 9:
    print("excellent")
elif grade >= 7:
    print("good")
elif grade >= 5:
    print("satisfactory")
else:
    print("failed")

#%% md
---
## Ինչպես հանձնել

1. Մենյուից ընտրիր **Runtime → Run all**, որպեսզի բոլոր բջիջները գործարկվեն։ 5-րդ առաջադրանքը
   կհարցնի տարիքը. մուտքագրիր թիվ և սեղմիր Enter։ Եթե ինչ-որ բջջում սխալ լինի, դա խնդիր չէ։
2. Վերևի աջ անկյունում սեղմիր **Share**։
3. **General access**-ում ընտրիր **Anyone with the link**, դերը թող **Viewer**։
4. Սեղմիր **Copy link** և ուղարկիր հղումը դասավանդողին։

**Հաջողություն։**
