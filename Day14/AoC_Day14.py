# 
import hashlib
import re
 
def generar_hash(salt, indice):
    """Calcula el hash MD5 de salt + índice."""
    data = salt + str(indice)
    # Codificar el string a bytes antes de hacer hash
    return hashlib.md5(data.encode('utf-8')).hexdigest()

def encontrar_triplete(hash_str):
    """
    Busca el primer triplete de caracteres idénticos consecutivos.
    Retorna el caracter (ej. '5') o None si no se encuentra.
    """
    # Expresión regular para encontrar 3 caracteres seguidos (ej. (\w)\1\1)
    match = re.search(r'([0-9a-f])\1\1', hash_str)
    if match:
        return match.group(1) # Retorna el caracter del triplete
    return None

def contiene_quintuplete(hash_str, char):
    """
    Verifica si el hash_str contiene un quintuplete del caracter dado.
    """
    # Crea el patrón del quintuplete: ej. '55555' si char es '5'
    patron = char * 5
    return patron in hash_str

def resolver_dia14_parte1(salt):
    """Resuelve la Parte 1 del Día 14."""
    
    # Lista para almacenar los índices de las claves válidas
    claves_validas = [] 
    
    # Diccionario para cachear los hashes que hemos calculado
    # {indice: hash_string}
    hash_cache = {} 
    
    indice = 0
    
    # Bucle principal: Buscar hasta encontrar la 64ª clave
    while len(claves_validas) < 64:
        
        # 1. Obtener el hash del índice actual (o desde el cache)
        if indice not in hash_cache:
            hash_cache[indice] = generar_hash(salt, indice)
        
        current_hash = hash_cache[indice]
        
        # 2. Buscar un triplete en el hash actual
        triplete_char = encontrar_triplete(current_hash)
        
        if triplete_char:
            # Si hay un triplete, buscar el quintuplete en los 1000 hashes siguientes
            
            # 3. Revisar los siguientes 1000 hashes
            for future_indice in range(indice + 1, indice + 1001):
                
                # Obtener el hash futuro (o desde el cache)
                if future_indice not in hash_cache:
                    hash_cache[future_indice] = generar_hash(salt, future_indice)
                
                future_hash = hash_cache[future_indice]
                
                # 4. Verificar si el hash futuro tiene un quintuplete del mismo caracter
                if contiene_quintuplete(future_hash, triplete_char):
                    claves_validas.append(indice)
                    # Una vez que se encuentra la condición, el índice actual es una clave válida.
                    # Pasamos al siguiente índice.
                    print(f"Clave #{len(claves_validas)} encontrada en índice: {indice}. Caracter: {triplete_char}")
                    break # Salir del bucle 'for future_indice'
        
        # Pasar al siguiente índice
        indice += 1
        
    return claves_validas[-1] # Retorna el índice de la 64ª clave

# --- Ejecución ---
# Leer el salt del archivo input.txt
try:
    with open('input.txt', 'r') as f:
        # Asume que el salt es la primera (y única) línea sin espacios
        SALT = f.read().strip() 
except FileNotFoundError:
    print("Error: Asegúrate de que 'input.txt' esté en el directorio correcto.")
    # Usar un ejemplo de salt para prueba si el archivo no está
    SALT = "abc"
    print(f"Usando salt de ejemplo: '{SALT}'")

print(f"\nBuscando la 64ª clave con el salt: '{SALT}'\n")

# Ejecutar el solver
indice_64 = resolver_dia14_parte1(SALT)

print(f"\n--- Resultado Parte 1 ---")
print(f"El índice de la 64ª clave válida es: {indice_64}")




#PARTE 2
import hashlib
import re

# Definición de las constantes del problema
HASH_ITERACIONES = 2016
CACHE = {} # Cache global para almacenar los hashes estirados {indice: hash_string}

def generar_hash_estirado(salt, indice):
    """
    Calcula el hash MD5 estirado (2016 iteraciones).
    """
    if indice in CACHE:
        return CACHE[indice]

    # Paso 1: Hash inicial
    data = salt + str(indice)
    # Codificar la cadena salt+indice a bytes antes del primer hash
    current_hash = hashlib.md5(data.encode('utf-8')).hexdigest()
    
    # Pasos 2-2017: Iteraciones de estiramiento
    for _ in range(HASH_ITERACIONES):
        # El input del siguiente hash es el resultado hexadecimal del anterior
        # Aquí, el string (ej. 'a1b2c3...') se *codifica* de nuevo a bytes
        # como si fuera una cadena ASCII normal antes de aplicar MD5.
        current_hash = hashlib.md5(current_hash.encode('utf-8')).hexdigest()
        
    # Guardar en el cache antes de retornar
    CACHE[indice] = current_hash
    return current_hash

# Las funciones de búsqueda son las mismas:

def encontrar_triplete(hash_str):
    """
    Busca el primer triplete de caracteres idénticos consecutivos.
    Retorna el caracter (ej. '5') o None.
    """
    match = re.search(r'([0-9a-f])\1\1', hash_str)
    if match:
        return match.group(1) 
    return None

def contiene_quintuplete(hash_str, char):
    """
    Verifica si el hash_str contiene un quintuplete del caracter dado.
    """
    patron = char * 5
    return patron in hash_str

def resolver_dia14_parte2(salt):
    """Resuelve la Parte 2 del Día 14."""
    
    claves_validas = [] 
    indice = 0
    
    # ----------------------------------------------------------------------
    # Optimización clave: Generar hashes con anticipación (Pre-caching)
    # La validación siempre mira 1000 hashes hacia adelante.
    # Necesitamos *al menos* 1000 hashes calculados más allá del índice actual.
    # ----------------------------------------------------------------------

    print(f"Pre-calculando los primeros 1100 hashes (Esto puede tomar un tiempo considerable)...")
    for i in range(1100):
        generar_hash_estirado(salt, i)
    print("Pre-cálculo inicial completado.")

    # Bucle principal: Buscar hasta encontrar la 64ª clave
    while len(claves_validas) < 64:
        
        # Asegurar que el hash actual esté en el cache (por si el pre-cálculo no llega)
        current_hash = generar_hash_estirado(salt, indice)
        
        # Si estamos cerca del límite superior de nuestro cache, 
        # pre-calcular el siguiente bloque para evitar esperar en el bucle interior.
        if indice + 1000 > max(CACHE.keys()):
             # Calculamos el siguiente hash que necesitaremos
             generar_hash_estirado(salt, indice + 1001)

        # 1. Buscar un triplete en el hash actual
        triplete_char = encontrar_triplete(current_hash)
        
        if triplete_char:
            # 2. Revisar los siguientes 1000 hashes
            for future_indice in range(indice + 1, indice + 1001):
                
                # Obtener el hash futuro (debe estar en el cache o lo calculamos aquí)
                future_hash = generar_hash_estirado(salt, future_indice)
                
                # 3. Verificar si el hash futuro tiene un quintuplete
                if contiene_quintuplete(future_hash, triplete_char):
                    claves_validas.append(indice)
                    print(f"Clave #{len(claves_validas)} encontrada en índice: {indice} (Hash: {current_hash[:6]}...). Caracter: {triplete_char}")
                    break 
        
        indice += 1
        
    return claves_validas[-1] 

# --- Ejecución ---
# Leer el salt del archivo input.txt
try:
    with open('input.txt', 'r') as f:
        SALT = f.read().strip() 
except FileNotFoundError:
    print("Error: Asegúrate de que 'input.txt' esté en el directorio correcto.")
    SALT = "abc"
    print(f"Usando salt de ejemplo: '{SALT}'")

print(f"\nBuscando la 64ª clave (Estirada 2017x) con el salt: '{SALT}'\n")

# Ejecutar el solver
indice_64 = resolver_dia14_parte2(SALT)

print(f"\n--- Resultado Parte 2 ---")
print(f"El índice de la 64ª clave válida es: {indice_64}")