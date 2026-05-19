# Откройте модель .ifc и получите список всех IfcWall
import ifcopenshell
import ifcopenshell.util.element
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)
walls = model.by_type("IfcWall")

# Выберите первую стену и выедите в консоль её исходные свойства Name и, при наличии, ObjectType
first_wall = walls[0]
print("Исходное имя:", first_wall.Name)
print("Исходный тип:", first_wall.ObjectType)

# Измените значение свойства Name 
first_wall.Name = "MODIFIED_" + (first_wall.Name if first_wall.Name else "")

# При наличии набора свойств добавьте или измените в нем одно логическое или текстовое свойство, или пользовательское свойство
for rel in first_wall.IsDefinedBy:
    if rel.is_a("IfcRelDefinesByProperties"):
        pdef = rel.RelatingPropertyDefinition
        if pdef.is_a("IfcPropertySet") and pdef.Name == "Pset_WallCommon":
            for prop in pdef.HasProperties:
                if prop.Name == "IsExternal":
                    prop.NominalValue.wrappedValue = True
                    break

# Сохраните измененную модель в новый файл
output_path = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\_modified.ifc"
model.write(output_path)

# После сохранения заново откройте новый файл и проверьте, что изменения действительно применились (выведите обновленное Name и измененное свойство из Pset в консоль)
model2 = ifcopenshell.open(output_path)
walls2 = model2.by_type("IfcWall")
first_wall2 = walls2[0]
print("Обновлённое имя:", first_wall2.Name)
psets2 = ifcopenshell.util.element.get_psets(first_wall2)
print("Pset_WallCommon:", psets2["Pset_WallCommon"])