import java.io.File

/**
 * Función principal para ejecutar las soluciones del Día 9.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines().filter { it.isNotBlank() }
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    val grid = parseInputToGrid(lines)
    if (grid.isEmpty()) return

    // Parte 1
    val (riskSum, lowPoints) = solveDay9Part1(grid)
    println("--- Resultado del AoC 2021 Día 9 Parte 1 ---")
    println("Suma total del nivel de riesgo: $riskSum")
    println("----------------------------------------------")

    // Parte 2
    val resultPart2 = solveDay9Part2(grid, lowPoints)
    println("--- Resultado del AoC 2021 Día 9 Parte 2 ---")
    println("Producto de las tres cuencas más grandes: $resultPart2")
    println("----------------------------------------------")
}

/**
 * Parsea las líneas de entrada en una cuadrícula (List of List of Int).
 */
fun parseInputToGrid(lines: List<String>): List<List<Int>> {
    return lines.map { line ->
        line.map { it.toString().toInt() }
    }
}

// -----------------------------------------------------------
// UTILIDADES
// -----------------------------------------------------------

data class Point(val r: Int, val c: Int)

fun getNeighbors(r: Int, c: Int, rows: Int, cols: Int): List<Point> {
    val neighbors = mutableListOf<Point>()
    // Arriba, Abajo, Izquierda, Derecha
    val directions = listOf(
        Pair(-1, 0), Pair(1, 0), Pair(0, -1), Pair(0, 1)
    )

    for ((dr, dc) in directions) {
        val nr = r + dr
        val nc = c + dc
        // Verificar límites
        if (nr in 0 until rows && nc in 0 until cols) {
            neighbors.add(Point(nr, nc))
        }
    }
    return neighbors
}

// -----------------------------------------------------------
// PARTE 1
// -----------------------------------------------------------

/**
 * Resuelve la Parte 1 y devuelve la suma de riesgo y la lista de Puntos Bajos.
 */
fun solveDay9Part1(grid: List<List<Int>>): Pair<Int, List<Point>> {
    val rows = grid.size
    val cols = grid[0].size
    var totalRisk = 0
    val lowPoints = mutableListOf<Point>()

    for (r in 0 until rows) {
        for (c in 0 until cols) {
            val currentHeight = grid[r][c]
            var isLowPoint = true

            for (neighbor in getNeighbors(r, c, rows, cols)) {
                val neighborHeight = grid[neighbor.r][neighbor.c]
                // Si la altura actual es mayor o igual a la de un vecino, no es un punto bajo
                if (currentHeight >= neighborHeight) {
                    isLowPoint = false
                    break
                }
            }

            if (isLowPoint) {
                lowPoints.add(Point(r, c))
                totalRisk += (currentHeight + 1)
            }
        }
    }

    return Pair(totalRisk, lowPoints)
}

// -----------------------------------------------------------
// PARTE 2
// -----------------------------------------------------------

/**
 * Usa DFS para encontrar el tamaño de la cuenca a partir de un punto (r, c).
 * @param visited Matriz para rastrear las celdas ya contadas.
 * @return El tamaño de la cuenca.
 */
fun calculateBasinSize(grid: List<List<Int>>, r: Int, c: Int, visited: Array<BooleanArray>): Int {
    val rows = grid.size
    val cols = grid[0].size

    // Condiciones de parada del DFS:
    // 1. Fuera de límites.
    if (r !in 0 until rows || c !in 0 until cols) return 0
    // 2. Ya visitado.
    if (visited[r][c]) return 0
    // 3. Es un límite de cuenca (altura 9).
    if (grid[r][c] == 9) return 0

    // Marcar como visitado e incrementar el contador de la cuenca
    visited[r][c] = true
    var size = 1

    // Expande recursivamente a los 4 vecinos
    size += calculateBasinSize(grid, r + 1, c, visited) // Abajo
    size += calculateBasinSize(grid, r - 1, c, visited) // Arriba
    size += calculateBasinSize(grid, r, c + 1, visited) // Derecha
    size += calculateBasinSize(grid, r, c - 1, visited) // Izquierda

    return size
}

/**
 * Resuelve la Parte 2: encuentra los tamaños de las cuencas, selecciona los 3 mayores y los multiplica.
 */
fun solveDay9Part2(grid: List<List<Int>>, lowPoints: List<Point>): Long {
    val rows = grid.size
    val cols = grid[0].size
    val basinSizes = mutableListOf<Int>()

    // Necesitamos un array de visitados que se reinicia para cada cuenca.
    // Sin embargo, podemos optimizar: como las cuencas no se solapan (están divididas por el 9),
    // podemos usar un solo 'visited' para todo el mapa, asegurando que cada punto < 9 se visite una sola vez.
    // Pero si iniciamos el DFS solo desde los lowPoints, es más simple re-inicializar el visited por cada lowPoint.

    for (lowPoint in lowPoints) {
        // Inicializar la matriz 'visited' para esta nueva búsqueda de cuenca
        val visited = Array(rows) { BooleanArray(cols) { false } }
        val size = calculateBasinSize(grid, lowPoint.r, lowPoint.c, visited)
        basinSizes.add(size)
    }

    // Ordenar los tamaños de las cuencas de forma descendente y tomar los 3 primeros
    val largestBasins = basinSizes.sortedDescending().take(3)

    // El resultado es el producto de los 3 tamaños (usamos Long para el producto)
    return largestBasins.fold(1L) { acc, size -> acc * size }
}