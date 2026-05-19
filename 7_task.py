# Откройте исходную модель .ifc
import ifcopenshell
import ifcopenshell.util.element
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)

# Получите все двери IfcDoor и вычислите их ширину и высоту
doors = model.by_type("IfcDoor")
for door in doors:
    width = getattr(door, "OverallWidth", None)
    height = getattr(door, "OverallHeight", None)

# Задайте критерий фильтрации (оставить только двери шириной >= min_width)
min_width = 900
wide_doors = [door for door in doors if getattr(door, "OverallWidth", None) is not None and getattr(door, "OverallWidth") >= min_width]

# Создайте новый IFC-файл-подмодель, в который войдут только те двери, которые удовлетворяют критерию, а также необходимы связующие объекты
new_model = ifcopenshell.file(schema=model.schema)
for door in wide_doors:
    new_model.add(door)
for obj in model.by_type("IfcProject"):
    new_model.add(obj)
for obj in model.by_type("IfcSite"):
    new_model.add(obj)
for obj in model.by_type("IfcBuilding"):
    new_model.add(obj)
for obj in model.by_type("IfcBuildingStorey"):
    new_model.add(obj)

# Сохраните подмодель под именем, отражающим критерий фильтрации
output_path = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\_doors_wide.ifc"
new_model.write(output_path)

# Проверьте результат: откройте созданный IFC-файл и выведите количество дверей, убедившись, что все они удовлетворяют условию
model2 = ifcopenshell.open(output_path)
doors2 = model2.by_type("IfcDoor")
print("Количество дверей в подмодели:", len(doors2))
for door in doors2:
    width = getattr(door, "OverallWidth", None)
    print(f"{door.Name}: ширина = {round(width, 3)}")
