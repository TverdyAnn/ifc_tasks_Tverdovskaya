# Повторите шаги открытия модели из задания 1
import ifcopenshell
filepath = r"C:\Users\annat\OneDrive\Рабочий стол\ifc_task_Tverdovskaya\Example_1.ifc"
model = ifcopenshell.open(filepath)

# Получите список всех элементов типа IfcWall
walls = model.by_type("IfcWall")

# Выведите в консоль общее количество стен (как в Задании 1)
print("Количество стен в модели:", len(walls))

# Получите первый элемент списка стен
first_wall = walls[0]

# Выведите в консоль информацию об этой первой стене: глобальный индентификатор (GlobalId), имя (Name) и, при наличии, тип (ObjectType)
print("глобальный индентификатор: ", first_wall.GlobalId)
print("имя: ",first_wall.Name)
print("тип: ", first_wall.ObjectType if first_wall.ObjectType else "не указан")