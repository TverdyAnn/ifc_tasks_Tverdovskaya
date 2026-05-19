# Импортируйте библиотеку ifcopenshell
import ifcopenshell

# Создайте переменную filepath и присвойте ей путь к файлу ifc
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"

# Откройте модель командой model = ifcopenshell.open(filepath)
model = ifcopenshell.open(filepath)

# Получите из модели все элементы типа IfcWall с помощью метода model.by_type("IfcWall") или аналогично
walls = model.by_type("IfcWall")

# Выведите в консоль количество найденных стен с поясняющим текстом
print("Количество стен в модели:", len(walls))