#if
#pode colocar quantos codigos quiser no if

is_male = False
is_tall = True

if is_male or is_tall:
    print("Você é homem ou alto ou ambos")
else:
    print("Você não é um homem e nem alto")


is_male = False
is_tall = True

if is_male and is_tall:
    print("Você é homem ou alto ou ambos")
else:
    print("Você não é um homem e nem alto")


is_male = True
is_tall = False

if is_male and is_tall:
    print("Você é homem alto")
elif is_male and not (is_tall):
    print("Você é homem pequeno")
elif not is_male and (not is_tall):
    print("Você não é homem mas é alto")
else:
    print("Você não é um homem e nem alto ou ambos")


def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3

print(max_num(3, 4, 5))
