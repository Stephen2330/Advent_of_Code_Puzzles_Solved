import java.io.File
import kotlin.math.abs
import kotlin.math.roundToInt

/**
 * Función principal para ejecutar las soluciones del Día 7.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    val positions = parseInput(lines.firstOrNull())
    if (positions.isEmpty()) return

    // Parte 1
    val resultPart1 = solveDay7Part1(positions)
    println("--- Resultado del AoC 2021 Día 7 Parte 1 ---")
    println("Costo mínimo (Lineal) para alineación: $resultPart1")
    println("----------------------------------------------")

    // Parte 2
    val resultPart2 = solveDay7Part2(positions)
    println("--- Resultado del AoC 2021 Día 7 Parte 2 ---")
    println("Costo mínimo (Triangular) para alineación: $resultPart2")
    println("----------------------------------------------")
}

/**
 * Parsea la línea de entrada (ej: "16,1,2,0,4...") en una lista de posiciones enteras.
 */
fun parseInput(inputLine: String?): List<Int> {
    return inputLine?.split(',')
        ?.mapNotNull { it.trim().toIntOrNull() }
        ?: emptyList()
}

// -----------------------------------------------------------
// FUNCIÓN AUXILIAR DE COSTO (Parte 2)
// -----------------------------------------------------------

/**
 * Calcula el costo de combustible para un movimiento de 'distance' pasos usando la fórmula triangular.
 * Costo = 1 + 2 + ... + D = D * (D + 1) / 2
 */
fun calculateTriangularCost(distance: Int): Long {
    val D = distance.toLong()
    return D * (D + 1) / 2
}

// -----------------------------------------------------------
// PARTE 1: Costo Lineal (Mediana)
// -----------------------------------------------------------

fun solveDay7Part1(positions: List<Int>): Long {
    // 1. Ordenar las posiciones
    val sortedPositions = positions.sorted()
    val n = sortedPositions.size

    // 2. Encontrar la Mediana (la posición óptima P)
    // Si N es impar, es el elemento central. Si es par, podemos usar cualquiera de los dos centrales.
    val median = sortedPositions[n / 2]

    // 3. Calcular el costo total (suma de las distancias absolutas)
    var totalCost = 0L
    for (p in positions) {
        totalCost += abs(p - median)
    }

    return totalCost
}

// -----------------------------------------------------------
// PARTE 2: Costo Triangular (Media)
// -----------------------------------------------------------

fun solveDay7Part2(positions: List<Int>): Long {
    // 1. Calcular el promedio (media) de las posiciones
    val average = positions.average() // Retorna un Double

    // Las dos posibles posiciones óptimas (el promedio redondeado hacia abajo y hacia arriba)
    val P1 = average.toInt()      // Floor(average)
    val P2 = average.toInt() + 1  // Ceiling(average) si average no es entero

    // 2. Calcular el costo para P1
    val costP1 = positions.sumOf { p ->
        val distance = abs(p - P1)
        calculateTriangularCost(distance)
    }

    // 3. Calcular el costo para P2
    val costP2 = positions.sumOf { p ->
        val distance = abs(p - P2)
        calculateTriangularCost(distance)
    }

    // 4. Devolver el mínimo de los dos costos
    return minOf(costP1, costP2)
}