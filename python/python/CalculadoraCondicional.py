print("=======================")
print("      MI CALCULADORA")
print("=======================")

while True:
    print("")
    print("¿Qué operación deseas realizar?")
    print("1.Sumar")
    print("2.Restar")
    print("3.Multiplicar")
    print("4.División")
    print("5.Salir")
    print("-----------------------------")

    opcion = input("Elige una opción")

    if opcion == "1":
        num1 = input("Ingresar el primer numero:")
        num1 = int(num1)
        num2 = input("Ingresar el segundo numero:")
        num2 = int(num2)
        print("El resultado de la suma es :", num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero:")
        num1 =int(num1)
        num2 = input("Ingresa el segundo numero:")
        num2 = int(num2)
        print("El resultado de la resta es:",num1-num2)

    elif opcion == "3":
        num1 =input("Ingresa el primer numero")
        num1 =int(num1)
        num2 =input("Ingrese el segundo numero")
        num2 =int(num2)
        print("El resultado de la multiplicacion es:", num1*num2)

    elif opcion == "4":
        num1 =input("Ingresa el primer numero")
        num1 =int(num1)
        num2 =input("Ingresa wel segundo numero")
        num2 =int(num2) 
        print("El resultado de la division es:",num1/num2)
        
    elif opcion == "5":
        print("!Gracias por usar la calculadora!")
        break



    else:
        print("Opcion incorrecta. Intenta nuevamente") 



print("=======================")
print("   !Hasta pronto!")
print("=======================")
