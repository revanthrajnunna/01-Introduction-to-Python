var_int = 10
var_float = 10.5

print("Number Conversion: ")
print(var_int, type(var_int), "->", float(var_int), type(float(var_int)))
print(var_float, type(var_float),"->", int(var_float), type(int(var_float)))

var_string = "10"
var_intstring = int(var_string)
var_floatstring = float(var_string)
print("Type Convertion: ")
print(var_string, type(var_string),"->", var_string, type(var_intstring))
print(var_string, type(var_string),"->", var_string, type(var_floatstring))