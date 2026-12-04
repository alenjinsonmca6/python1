
from graphics.rectangle import area, perimeter

l = 10
b = 5

print("Rectangle Area:", area(l, b))
print("Rectanngle Perimeter;", perimeter(l, b))


import graphics.circle

r = 7

print("Circle Area:", graphics.circle.area(r))
print("Circle Perimeter:",graphics.circle.perimeter(r))


import graphics.threed.cuboid as c

l = 4
b = 3
h = 2

print("Cuboid Area:",c.area(l, b, h))
print("Cuboid Perimeter:", c.perimeter(l, b, h))


from graphics.threed.sphere import area as sphere_area
from graphics.threed.sphere import perimeter as sphere_perimeter

r = 5

print("Sphere Area:",sphere_area(r))
print("Sphere Perimeter:",sphere_perimeter(r))
