import java.io.File

/**
 * Función principal para ejecutar las soluciones del Día 3.
 */
fun main() {
    val inputFileName = "input.txt"
    val commands: List<String> = try {
        File(inputFileName).readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    if (commands.isEmpty()) {
        println("El archivo de entrada está vacío.")
        return
    }

    // Parte 1
    val powerConsumption = solveDay3Part1(commands)
    println("--- Resultado del AoC 2021 Día 3 Parte 1 ---")
    println("Tasa de Consumo de Energía: $powerConsumption")
    println("----------------------------------------------")

    // Parte 2
    val lifeSupportRating = solveDay3Part2(commands)
    println("--- Resultado del AoC 2021 Día 3 Parte 2 ---")
    println("Tasa de Soporte Vital: $lifeSupportRating")
    println("----------------------------------------------")
}

// -----------------------------------------------------------
// PARTE 1
// -----------------------------------------------------------

fun solveDay3Part1(commands: List<String>): Long {
    // Si la lista está vacía, o los comandos no tienen longitud uniforme, manejar el error
    if (commands.isEmpty() || commands[0].isEmpty()) return 0L

    val bitLength = commands[0].length
    val totalCount = commands.size

    val gammaBits = StringBuilder()
    val epsilonBits = StringBuilder()

    for (i in 0 until bitLength) {
        // Contar el número de '1's en la posición i
        var onesCount = 0
        for (command in commands) {
            if (command[i] == '1') {
                onesCount++
            }
        }

        // Determinar el bit más común (Gamma) y el menos común (Epsilon)
        if (onesCount > totalCount - onesCount) {
            // '1' es más común
            gammaBits.append('1')
            epsilonBits.append('0')
        } else {
            // '0' es más común (o hay empate, aunque no ocurre en P1)
            gammaBits.append('0')
            epsilonBits.append('1')
        }
    }

    // Convertir las cadenas binarias a valores decimales (Base 2)
    val gammaRate = gammaBits.toString().toLong(2)
    val epsilonRate = epsilonBits.toString().toLong(2)

    return gammaRate * epsilonRate
}


// -----------------------------------------------------------
// PARTE 2
// -----------------------------------------------------------

fun solveDay3Part2(commands: List<String>): Long {
    // 1. Calcular Oxygen Generator Rating
    // Regla: Mantener el bit más común. En caso de empate, usar '1'.
    val oxygenRatingStr = filterByCriteria(commands) { ones, zeros ->
        if (ones >= zeros) '1' else '0'
    }

    // 2. Calcular CO2 Scrubber Rating
    // Regla: Mantener el bit menos común. En caso de empate, usar '0'.
    val co2RatingStr = filterByCriteria(commands) { ones, zeros ->
        if (zeros <= ones) '0' else '1'
    }

    // 3. Multiplicar los resultados decimales
    val oxygenRating = oxygenRatingStr.toLong(2)
    val co2Rating = co2RatingStr.toLong(2)

    return oxygenRating * co2Rating
}

/**
 * Función auxiliar que realiza el filtrado recursivo (o iterativo) para obtener
 * el rating (OGR o CSR).
 * * @param input Lista inicial de números binarios.
 * @param criteria Función que toma el conteo de '1's y '0's y devuelve el bit a MANTENER.
 * @return La única cadena binaria restante.
 */
fun filterByCriteria(input: List<String>, criteria: (Int, Int) -> Char): String {
    // Una lista mutable para el proceso de filtrado
    var remaining = input

    // Asumimos que todos los números tienen la misma longitud (obtenida del primero)
    val bitLength = input[0].length

    for (i in 0 until bitLength) {
        // Si solo queda un número, terminamos el proceso
        if (remaining.size == 1) {
            return remaining[0]
        }

        // 1. Contar '1's y '0's en la posición i de la lista restante
        var onesCount = 0
        for (line in remaining) {
            if (line[i] == '1') {
                onesCount++
            }
        }
        val zerosCount = remaining.size - onesCount

        // 2. Determinar el bit objetivo (el que vamos a mantener)
        val targetBit = criteria(onesCount, zerosCount)

        // 3. Filtrar la lista, manteniendo solo los que coincidan con el bit objetivo
        remaining = remaining.filter { it[i] == targetBit }
    }

    // Al final del bucle, solo debería quedar un elemento
    return remaining.first()
}