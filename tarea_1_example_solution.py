def filtrar_vocales(cadena, bandera):
    # a. aquí verificamos que lo recibido sea un string
    if not isinstance(cadena, str):
        return -100, None

    # c. aquí se verifica que la cadena no esté vacía
    if cadena == "":
        return -300, None

    # b. aquí se verifica que solo traiga letras
    # que están en el abecedario español
    if not cadena.isalpha():
        return -200, None

    # d. aquí se verifica que el string sea de menos
    # de 30 caracteres
    if len(cadena) > 30:
        return -400, None

    # e. aquí se verifica que nuestra bandera sea
    # un booleano
    if not isinstance(bandera, bool):
        return -500, None

    # f y g. aquí se hace el filtro de vocales,
    # donde se declaran cuáles caracteres buscamos
    vocales = "aeiouAEIOU"

    if bandera:
        resultado = ""

        # aquí se buscan las vocales si es lo que se pide
        for caracter in cadena:
            if caracter in vocales:
                resultado += caracter
    else:
        resultado = ""

        # aquí se buscan las consonantes
        for caracter in cadena:
            if caracter not in vocales:
                resultado += caracter

    # h e i. Código de éxito y resultado
    return 0, resultado

def encontrar_extremos(lista_numeros):
    """
    Esta funcion busca el maximo y minimo de una lista mientras cumple con ciertos requisitos.

    Se tiene 1 parametro de entrada "lista_numeros" y 3 de salida, un codigo de error/exito y los valores maximos y minimos/none

    Se verifica que la entrada sea una lista, no esté vacia, solo contenga int y float, sea menor o igual a 15 elementos

    Si cumple lo anterior se busca el valor maximo y minimo y se dan los valores de salida. 
    """
    #Verifica que el parametro sea una lista mediante isinstance.
    if not isinstance(lista_numeros, list):
        return -600, None, None

    # Verifica que la lista no esté vacía .
    if len(lista_numeros) == 0:
        return -800, None, None

    # Verifica que todos los elementos sean números, separando incluso los booleanos de int/float, razon por la que no se usa isinstance.
    if not all(type(numero) in (int, float)
           for numero in lista_numeros):
        return -700, None, None

    # Verificar que la lista no tenga más de 15 elementos.
    if len(lista_numeros) > 15:
        return -900, None, None

    # Encontrar el valor mínimo y máximo.
    minimo = min(lista_numeros)
    maximo = max(lista_numeros)

    # Retornar código de éxito, mínimo y máximo.
    return 0, minimo, maximo
