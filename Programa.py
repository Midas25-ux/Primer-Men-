afirmacion = True

mensaje = "Selecciona una opción del menú:"

print("""

|-----------------------------------------------------------|
|                                                           | 
|              Primer Menu de Opciones                      |                   
|                                                           |                      
|-----------------------------------------------------------|
|                                                           |                      
|              1. Programa de suma                          |                      
|              2. Programa de Notas                         |
|              3. Programa de retirar de cajero automatico  |
|              4. Gestor de tareas                          |                    
|              5. Salir                                     |
|                                                           |                      
|-----------------------------------------------------------|
      """)


while afirmacion:
    print(mensaje)

    opt = int(input("Seleccione una opción: "))

 
    if opt == 1:
        def sumar_dos_numeros(a, b):
            print("Su suma da un valor de:", a + b)

        sumar_dos_numeros(int(input("Ingrese el primer valor: ")), 
                          int(input("Ingrese el segundo valor: ")))

   
    elif opt == 2:

        Saludo= "Estimado estudiante," 
        Nombre= input("Por favor ingrese su nombre")
        Saludo2= "Le informamos que el promedio de las notas ingresadas es:"

        Nota1=input("Por favor ingrese su nota")
        Nota2=input("Por favor ingrese su nota")
        Nota3=input("Por favor ingrese su nota")
        Nota4=input("Por favor ingrese su nota")
        Nota5=input("Por favor ingrese su nota")
        Nota6=input("Por favor ingrese su nota")
        Nota7=input("Por favor ingrese su nota")
        Nota8=input("Por favor ingrese su nota")
        Nota9=input("Por favor ingrese su nota")
        Nota10=input("Por favor ingrese su nota")

        notas = [float(Nota1), float(Nota2), float(Nota3),
                  float(Nota4), float(Nota5), float(Nota6), 
                  float(Nota7), float(Nota8), float(Nota9),
                  float(Nota10)]

        promedio = sum(notas) / len(notas)

        print(Saludo, Nombre, Saludo2, promedio)

        

    elif opt == 3:

        Saldo = 4000000

        print("""
        |---------------------------------------------------------|
        |             Bienvenido al cajero automatico Davivienda  |             
        |                                                         |                
        |             Por favor ingrese su tarjeta                |              
        |                                                         |     
        |---------------------------------------------------------|
        """)

        tarjeta = input("Ingrese el número de su tarjeta: ")

        if not  len(tarjeta) == 12:
            print("El número de la tarjeta debe tener 12 caracteres.")

        print("Procesando la tarjeta:", tarjeta)
        print("Por favor espere un momento...")
        print("Tarjeta procesada correctamente.")

        Contraseña = input("Ingrese su contraseña: ")

        if not  len(Contraseña) == 4:
            print("La contraseña debe tener 4 caracteres.")
        print("Procesando la contraseña...")
        print("Contraseña validada exitosamente.")

        print("""
              
              |--------------------------------------------------|
              |       Bienvenido al cajero automatico Davivienda |              |       Por favor seleccione una opción:
              |           1. Consultar saldo                     |
              |           2. Retirar                             |
              |           3. Salir                               | 
              |--------------------------------------------------|
        
        """)

        Gpt = int(input("Seleccione una opción: "))

        if Gpt == 1:

            print("saldo") 
            print("El saldo con el que cuenta es:", Saldo)

        elif Gpt == 2:
            print("Retirar")
            monto_retiro = float(input("Ingrese el monto a retirar: "))
            if monto_retiro > Saldo:
                print("Fondos insuficientes.")
            else:
                Saldo -= monto_retiro
                print("Retiro exitoso.")
                print("Su saldo actual es:", Saldo)

          
        elif Gpt == 3:
            print("Saliendo del cajero automatico.")

       
        else:
            print("la opcion ingresada no es valida")

   
   
    elif opt == 4:

        Afirmacion = True

        tareas = []

        mensaje_inicial = ("""
         -----------------------------------------------
         |                                             |
         |          My Gestor de Tareas                |
         |                                             |
         |                                             | 
         |---------------------------------------------|
         |                                             |
         |                                             |
         |          1. Crear Tarea                     |
         |          2. Mostrar Tarea                   |
         |          3. Eliminar Tarea                  |
         |          4. Listar Tareas                   |
         |          5. Salir                           |
         |                                             |
         |---------------------------------------------|
         
                                     
         
         """)
        
        print(mensaje_inicial)

        while Afirmacion:
            print("Seleccione una opción del menú:")
            opcion = int(input("Ingrese una opción: "))

            if opcion ==1:
                tarea = input("Ingrese la tarea a crear: ")
                tareas.append(tarea)
                print("Tarea agregada exitosamente.")

            elif opcion == 2:
                if tareas:
                    indice = int(input(f"¿Qué tarea quieres ver? (0 a {len(tareas)-1}): "))
                    if 0 <= indice < len(tareas):
                        print(f"Tarea {indice}: {tareas[indice]}")
                    else:
                        print("Ese número no corresponde a ninguna tarea.")
                else:
                    print("No hay tareas guardadas.")

            elif opcion == 3:
                if tareas:
                    indice = int(input(f"¿Qué tarea quieres borrar? (0 a {len(tareas)-1}): "))
                    if 0 <= indice < len(tareas):
                        tarea_eliminada = tareas.pop(indice)
                        print(f"Tarea '{tarea_eliminada}' eliminada.")
                    else:
                        print("Ese número no corresponde a ninguna tarea.")
                else:
                    print("No hay tareas para eliminar.")

            elif opcion == 4:
                if tareas:
                    print("Tareas guardadas:")
                    for i, tarea in enumerate(tareas):
                        print(f"{i}. {tarea}")
                else:
                    print("No hay tareas guardadas.")

            elif opcion == 5:
                print("Saliendo del gestor de tareas.")
                Afirmacion = False

            else:
                print("Opción inválida. Por favor, intente de nuevo.")

           

          
    elif opt == 5:
        print("Salir")
        afirmacion = False

        print("Gracias por utilizar nuestros servicios.")
