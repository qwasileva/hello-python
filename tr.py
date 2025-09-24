import math
at = int(input(' Введите первую сторону треугольника '))
bt = int(input(' Введите вторую сторону треугольника '))
ct = int(input(' Введите третью сторону треугольника '))
if at <0 or bt <0 or ct <0:
    print ('Отрицательное значение стороны')
elif at + bt <= ct or at + ct <= bt or bt + ct <= at:
        print ("Треугольник с такими сторонами не существует")
else:
    pt = (at + bt + ct) #периметр
    pt2 = pt/2 #полупериметр
    st = math.sqrt (pt2 * (pt2-at) * (pt2-bt) * (pt2-ct))
    print(f'Периметр треугольника = {pt} Площать треугольника = {st}')