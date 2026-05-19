# Откройте модель и получите список всех элементов типа IfcDoor
import ifcopenshell
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)
doors = model.by_type("IfcDoor")

# Для каждой двери:
# получите имя двери (Name)
# получите свойства OverallWidth (ширина) и OverallHeight (высота) через getattr (door, "OverallWidth",None) и getattr (door, "OverallHeight",None)
for door in doors:
    name = door.Name
    width = getattr(door, "OverallWidth", None)
    height = getattr(door, "OverallHeight", None)

# Задайте порог минимальной ширины двери в переменной min_width
min_width = 900

# Пройдитесь по всем дверям и сформируйте список "узких" дверей, у которых ширина меньше заданного порога
narrow_doors = []
for door in doors:
    name = door.Name
    width = getattr(door, "OverallWidth", None)
    height = getattr(door, "OverallHeight", None)
    if width is not None and width < min_width:
        narrow_doors.append((name, width, height))

# Для каждой "узкой" двери выведите строку формата:
# <Name>:    ширина   =   <width>, высота  =  <height>
for name, width, height in narrow_doors:
    print(f"{name}: ширина = {round(width, 3)}, высота = {round(height, 3)}")

# Вывод итогового сообщения 
if narrow_doors:
    print("Количество узких дверей:", len(narrow_doors))
else:
    print("Узких дверей не обнаружено")