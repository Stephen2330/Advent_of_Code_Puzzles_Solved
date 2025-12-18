import java.io.File

/**
 * Representa una línea de entrada (patrones codificados y valores de salida).
 */
data class DisplayEntry(val patterns: List<String>, val output: List<String>)

/**
 * Función principal para ejecutar las soluciones del Día 8.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    val entries = parseInput(lines)

    // Parte 1
    val resultPart1 = solveDay8Part1(entries)
    println("--- Resultado del AoC 2021 Día 8 Parte 1 ---")
    println("Cuenta de dígitos únicos (1, 4, 7, 8) en la salida: $resultPart1")
    println("----------------------------------------------")

    // Parte 2
    val resultPart2 = solveDay8Part2(entries)
    println("--- Resultado del AoC 2021 Día 8 Parte 2 ---")
    println("Suma total de los valores de salida decodificados: $resultPart2")
    println("----------------------------------------------")
}

/**
 * Parsea las líneas de entrada en objetos DisplayEntry.
 */
fun parseInput(lines: List<String>): List<DisplayEntry> {
    return lines.mapNotNull { line ->
        val parts = line.split(" | ")
        if (parts.size == 2) {
            DisplayEntry(
                patterns = parts[0].split(" ").filter { it.isNotBlank() },
                output = parts[1].split(" ").filter { it.isNotBlank() }
            )
        } else null
    }
}

// -----------------------------------------------------------
// PARTE 1: Contar dígitos únicos
// -----------------------------------------------------------

fun solveDay8Part1(entries: List<DisplayEntry>): Int {
    // Las longitudes únicas son: 2 (1), 3 (7), 4 (4), 7 (8)
    val uniqueLengths = setOf(2, 3, 4, 7)

    return entries.sumOf { entry ->
        entry.output.count { it.length in uniqueLengths }
    }
}

// -----------------------------------------------------------
// PARTE 2: Decodificación completa
// -----------------------------------------------------------

/**
 * Función que decodifica los patrones de una sola entrada y calcula su valor de salida.
 */
fun decodeAndSumEntry(entry: DisplayEntry): Int {
    // Convertir todos los patrones a Set<Char> para facilitar la comparación
    val allPatterns = (entry.patterns + entry.output).map { it.toSet() }

    // Mapa para almacenar: Set<Char> (patrón codificado) -> Int (dígito real)
    val mapping = mutableMapOf<Set<Char>, Int>()

    // 1. Identificar dígitos por su longitud única
    val one = allPatterns.first { it.size == 2 }
    val four = allPatterns.first { it.size == 4 }
    val seven = allPatterns.first { it.size == 3 }
    val eight = allPatterns.first { it.size == 7 }

    mapping[one] = 1
    mapping[four] = 4
    mapping[seven] = 7
    mapping[eight] = 8

    // Lista de patrones de longitud 5 (2, 3, 5) y 6 (0, 6, 9)
    val lenFive = allPatterns.filter { it.size == 5 }.toMutableList()
    val lenSix = allPatterns.filter { it.size == 6 }.toMutableList()

    // 2. Decodificar 9, 0, 6 (Longitud 6)
    // 9: Contiene todos los segmentos de 4
    val nine = lenSix.first { it.containsAll(four) }
    mapping[nine] = 9
    lenSix.remove(nine)

    // 0: Contiene todos los segmentos de 1
    val zero = lenSix.first { it.containsAll(one) }
    mapping[zero] = 0
    lenSix.remove(zero)

    // 6: El restante de longitud 6
    val six = lenSix.first()
    mapping[six] = 6
    lenSix.remove(six)

    // 3. Decodificar 3, 5, 2 (Longitud 5)

    // 3: Contiene todos los segmentos de 1
    val three = lenFive.first { it.containsAll(one) }
    mapping[three] = 3
    lenFive.remove(three)

    // 5: Está contenido en 6 (la diferencia entre 6 y 5 es solo el segmento 'e')
    val five = lenFive.first { six.containsAll(it) }
    mapping[five] = 5
    lenFive.remove(five)

    // 2: El restante de longitud 5
    val two = lenFive.first()
    mapping[two] = 2

    // 4. Calcular el valor de salida de 4 dígitos
    val outputValue = entry.output.map { it.toSet() }

    // Concatenar los dígitos decodificados
    val decodedNumber = outputValue.joinToString("") { pattern ->
        // Encontrar la clave (Set<Char>) en el mapping que coincida con el patrón de salida
        // Los sets son únicos sin importar el orden de las letras (ej: "ac" == "ca")
        mapping[pattern].toString()
    }

    return decodedNumber.toInt()
}

/**
 * Resuelve la Parte 2 sumando los valores de salida decodificados de todas las entradas.
 */
fun solveDay8Part2(entries: List<DisplayEntry>): Int {
    return entries.sumOf { decodeAndSumEntry(it) }
}