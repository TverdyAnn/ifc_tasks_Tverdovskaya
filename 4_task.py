# Откройте IFC-файл как в предыдущих заданиях
import ifcopenshell
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)

# Получите все объекты типа IfcBuildingStorey (этажи) из модели
storeys = model.by_type("IfcBuildingStorey")

# Выведите на консоль:
# используемую схему IFC (например, IFC2X3, IFC4) через model.schema
print("Схема IFC: ", model.schema)
# количество найденных этажей
print("Количество этажей: ", len(storeys))
# для каждого этажа выведите строку вида:
# Этаж: <Name>, Elevation=<отметка> (если Elevation не задан, выводите None или сообщение)
for storey in storeys:
    name = storey.Name
    elevation = storey.Elevation if storey.Elevation is not None else "не задана"
    print(f"Этаж: {name}, Elevation={elevation}")

# В конце выедите краткую строку-заголовок (например, TITLE window), которую можно использовать как подпись окна/результата 
print("--- Этажи IFC-модели: схема, количество и отметки ---")