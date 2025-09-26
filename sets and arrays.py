setx={"magenta","black"}
sety={"dark red","peach"}
print("Original set elements:")
print(setx)
print(sety)
print("\nIntersection of two said sets:")
setz=setx.intersection(sety)
print(setz)
import array as arr

array_num=arr.array('i',[56,54,52,54,50])
print("Number of occurences of the number 3 in the said array:"+str(array_num.count(3)))
array_num.reverse()
print("Reverse the order of the items:")
print(str(array_num))