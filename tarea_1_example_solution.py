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
