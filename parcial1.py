import random
def es_camaleon(numero):
    suma =sum(int(d) for d in str(numero))
    invertido= int(str(numero)[::-1])

    suma_par=(suma% 2==0)
    divisible_3=(invertido%3==0)
    if suma_par and divisible_3:
        resultado ="Si"
    else:
        resultado="No"  

    explicacion = f"(suma ={suma} es {'par' if suma_par else 'impar'}"
    explicacion += f" → {'invertido = ' + str(invertido)} {'divisible entre 3' if divisible_3 else 'no divisible entre 3'}"

    if resultado=="Si":
        explicacion += f" ->{resultado})"
    else:
        condiciones =0
        if suma_par: condiciones += 1
        if divisible_3: condiciones += 1
        explicacion += f"-> cumple solo {condiciones} condicion {'es' if condiciones !=1 else ''}->{resultado})"
    return resultado,explicacion

cantidad=int(input("cantidad de numeros a validad: "))
numeros = [random.randint(100,99999) for _ in range(cantidad)]

print("Numeros generados: ",",".join(map(str,numeros)))
print("resultados: ")

for n in numeros:
    resultado, explicacion = es_camaleon(n)
    print(f"{n} -> {resultado} {explicacion}")