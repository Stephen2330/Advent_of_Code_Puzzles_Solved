import java.io.File
import kotlin.math.sign

// Un tipo alias para simplificar el código
typealias Point = Pair<Int, Int>

/**
 * Representa una línea de ventilación con sus coordenadas de inicio y fin.
 */
data class VentLine(val x1: Int, val y1: Int, val x2: Int, val y2: Int)

/**
 * Función principal para ejecutar las soluciones del Día 5.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    val ventLines = parseInput(lines)

    // Parte 1: Solo líneas horizontales y verticales
    val resultPart1 = solveDay5(ventLines, includeDiagonals = false)
    println("--- Resultado del AoC 2021 Día 5 Parte 1 ---")
    println("Puntos con al menos dos superposiciones (Horiz/Vert): $resultPart1")
    println("----------------------------------------------")

    // Parte 2: Incluye líneas diagonales a 45 grados
    val resultPart2 = solveDay5(ventLines, includeDiagonals = true)
    println("--- Resultado del AoC 2021 Día 5 Parte 2 ---")
    println("Puntos con al menos dos superposiciones (Incluyendo Diagonales): $resultPart2")
    println("----------------------------------------------")
}

/**
 * Parsea las líneas de entrada en una lista de objetos VentLine.
 * Ejemplo de entrada: "0,9 -> 5,9"
 */
fun parseInput(lines: List<String>): List<VentLine> {
    val regex = Regex("(\\d+),(\\d+) -> (\\d+),(\\d+)")
    return lines.mapNotNull { line ->
        regex.matchEntire(line)?.destructured?.let { (x1, y1, x2, y2) ->
            VentLine(x1.toInt(), y1.toInt(), x2.toInt(), y2.toInt())
        }
    }
}

/**
 * Función genérica para resolver ambas partes, controlada por el flag includeDiagonals.
 */
fun solveDay5(ventLines: List<VentLine>, includeDiagonals: Boolean): Int {
    // Mapa para almacenar el conteo de superposiciones en cada punto (x, y)
    val gridCounts = mutableMapOf<Point, Int>()

    for (line in ventLines) {
        val pointsToMark = mutableListOf<Point>()

        val dx = line.x2 - line.x1
        val dy = line.y2 - line.y1

        // 1. Identificar si la línea es Horizontal, Vertical o Diagonal (45 grados)

        // Horizontal o Vertical
        if (dx == 0 || dy == 0) {
            // Número de pasos para ir de un extremo al otro (usando el mayor cambio)
            val steps = maxOf(kotlin.math.abs(dx), kotlin.math.abs(dy))

            // Direcciones: 0 si no cambia, +1 o -1 si cambia
            val stepX = dx.sign // sign() devuelve -1, 0, o 1
            val stepY = dy.sign

            for (i in 0..steps) {
                val x = line.x1 + i * stepX
                val y = line.y1 + i * stepY
                pointsToMark.add(Point(x, y))
            }
        }
        // Diagonal perfecta a 45 grados
        else if (includeDiagonals && kotlin.math.abs(dx) == kotlin.math.abs(dy)) {
            val steps = kotlin.math.abs(dx) // También se puede usar abs(dy)

            val stepX = dx.sign
            val stepY = dy.sign

            for (i in 0..steps) {
                val x = line.x1 + i * stepX
                val y = line.y1 + i * stepY
                pointsToMark.add(Point(x, y))
            }
        }

        // 2. Marcar los puntos en el mapa
        for (point in pointsToMark) {
            // Incrementa el contador, si no existe, lo inicializa a 1 (0 + 1)
            gridCounts[point] = gridCounts.getOrDefault(point, 0) + 1
        }
    }

    // 3. Contar los puntos que tienen al menos dos superposiciones
    return gridCounts.values.count { count -> count >= 2 }
}