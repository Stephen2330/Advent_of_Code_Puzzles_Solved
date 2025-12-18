import java.io.File

/**
 * Función principal para ejecutar las soluciones del Día 6.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    // Inicializar el estado de la población
    val initialCounts = parseInputToCounts(lines.firstOrNull())

    // Parte 1: 80 días
    val resultPart1 = solveDay6(initialCounts.copyOf(), days = 80)
    println("--- Resultado del AoC 2021 Día 6 Parte 1 ---")
    println("Población total de peces después de 80 días: $resultPart1")
    println("----------------------------------------------")

    // Parte 2: 256 días (Requiere Long para manejar el número masivo)
    val resultPart2 = solveDay6(initialCounts.copyOf(), days = 256)
    println("--- Resultado del AoC 2021 Día 6 Parte 2 ---")
    println("Población total de peces después de 256 días: $resultPart2")
    println("----------------------------------------------")
}

/**
 * Parsea la línea de entrada (ej: "3,4,3,1,2") a un array de conteos de peces por etapa (0-8).
 */
fun parseInputToCounts(inputLine: String?): LongArray {
    // Array de tamaño 9 (índices 0 a 8) inicializado a 0
    val counts = LongArray(9) { 0L }

    if (inputLine.isNullOrEmpty()) return counts

    // Carga los contadores iniciales
    inputLine.split(',').map { it.toInt() }.forEach { timer ->
        counts[timer]++
    }
    return counts
}

/**
 * Simula el crecimiento de la población de peces linterna.
 * * @param initialCounts Array que contiene el número de peces en cada etapa (0-8).
 * @param days El número total de días a simular.
 * @return La población total de peces después de los días indicados (como Long).
 */
fun solveDay6(initialCounts: LongArray, days: Int): Long {
    // Usamos LongArray para prevenir desbordamientos, especialmente en la Parte 2.
    var counts = initialCounts

    repeat(days) {
        // 1. Guardar los peces que están listos para reproducirse (timer=0)
        val reproducingFish = counts[0]

        // 2. Mover todos los conteos un día hacia la izquierda (de 1->0, 2->1, ..., 8->7)
        for (i in 0 until 8) {
            counts[i] = counts[i + 1]
        }

        // La rotación en Kotlin es:
        // counts[0] = counts[1]
        // counts[1] = counts[2]
        // ...
        // counts[6] = counts[7]
        // counts[7] = counts[8]

        // 3. Manejar la reproducción

        // Los peces que se reprodujeron reinician su ciclo (timer=6)
        counts[6] += reproducingFish

        // Los peces nuevos nacen con un ciclo de 8 (timer=8)
        counts[8] = reproducingFish
    }

    // El resultado es la suma de todos los conteos en el array
    return counts.sum()
}