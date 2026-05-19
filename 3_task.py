# Откройте модель и получите список всех IfcWall, как в предыдущем задании
import ifcopenshell
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)
walls = model.by_type("IfcWall")

# Выберите первую стену first_wall
first_wall = walls[0]

# С помощью модуля ifcopenshell.util.element получите наборы свойств (Property Sets) для этой стены.
import ifcopenshell.util.element
psets = ifcopenshell.util.element.get_psets(first_wall)

# Выведите в консоль: 
# полный словарь наборов свойств (для общего понимания структуры)
print(psets)
# переберите все наборы свойств и их параметры, выводя их в виде:
# строка с названием набора свойств
# для каждого свойства в наборе - строка вида
for pset_name, props in psets.items():
    print("Pset:", pset_name)
    for prop_name, value in props.items():
        print("   ", prop_name, "=", value)