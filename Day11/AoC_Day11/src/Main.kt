import java.io.File

fun main() {
    val inputFileName = "input.txt"
    val lines = try {
        File(inputFileName).readLines().filter { it.isNotBlank() }
    } catch (e: Exception) {
        println("Error leyendo el archivo")
        return
    }

    // Parte 1: Total de flashes tras 100 pasos
    val grid1 = parseGrid(lines)
    println("--- Resultado Parte 1 ---")
    println("Flashes totales tras 100 pasos: ${solveDay11Part1(grid1)}")

    // Parte 2: Paso en el que todos flashean al mismo tiempo
    val grid2 = parseGrid(lines)
    println("\n--- Resultado Parte 2 ---")
    println("Primer paso con destello simultáneo: ${solveDay11Part2(grid2)}")
}

fun parseGrid(lines: List<String>) = Array(10) { r ->
    lines[r].map { it.digitToInt() }.toIntArray()
}

/**
 * Lógica de la Parte 1
 */
fun solveDay11Part1(grid: Array<IntArray>): Int {
    var totalFlashes = 0
    repeat(100) {
        totalFlashes += simulateStep(grid)
    }
    return totalFlashes
}

/**
 * Lógica de la Parte 2
 */
fun solveDay11Part2(grid: Array<IntArray>): Int {
    var step = 0
    while (true) {
        step++
        val flashesInStep = simulateStep(grid)
        if (flashesInStep == 100) return step // Todos los pulpos (10x10) han flasheado
    }
}

/**
 * Ejecuta un único paso de la simulación.
 * @return El número de flashes ocurridos en este paso.
 */
fun simulateStep(grid: Array<IntArray>): Int {
    val flashed = Array(10) { BooleanArray(10) }

    // 1. Incrementar energía de todos en 1
    for (r in 0..9) {
        for (c in 0..9) {
            grid[r][c]++
        }
    }

    // 2. Procesar flashes recursivamente
    for (r in 0..9) {
        for (c in 0..9) {
            if (grid[r][c] > 9 && !flashed[r][c]) {
                triggerFlash(grid, r, c, flashed)
            }
        }
    }

    // 3. Reiniciar a 0 los que flashearon y contar
    var flashCount = 0
    for (r in 0..9) {
        for (c in 0..9) {
            if (flashed[r][c]) {
                grid[r][c] = 0
                flashCount++
            }
        }
    }
    return flashCount
}

/**
 * Función recursiva que maneja el destello de un pulpo y sus vecinos.
 */
fun triggerFlash(grid: Array<IntArray>, r: Int, c: Int, flashed: Array<BooleanArray>) {
    flashed[r][c] = true

    // Definir los 8 vecinos (incluye diagonales)
    for (dr in -1..1) {
        for (dc in -1..1) {
            if (dr == 0 && dc == 0) continue // Omitir el pulpo actual

            val nr = r + dr
            val nc = c + dc

            // Verificar límites del grid 10x10
            if (nr in 0..9 && nc in 0..9) {
                grid[nr][nc]++
                // Si el vecino supera 9 y no ha flasheado en este turno, dispara recursión
                if (grid[nr][nc] > 9 && !flashed[nr][nc]) {
                    triggerFlash(grid, nr, nc, flashed)
                }
            }
        }
    }
}