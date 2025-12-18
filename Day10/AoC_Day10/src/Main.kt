import java.io.File
import java.util.* // Necesario para usar java.util.Stack, ya que Kotlin no tiene una implementación nativa de Stack optimizada

/**
 * Función principal para ejecutar las soluciones del Día 10.
 */
fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines().filter { it.isNotBlank() }
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo '$inputFileName'.")
        return
    }

    // Parte 1 y filtrado para la Parte 2
    val (corruptionScore, incompleteStacks) = solveDay10Part1(lines)

    println("--- Resultado del AoC 2021 Día 10 Parte 1 ---")
    println("Puntaje total de corrupción: $corruptionScore")
    println("----------------------------------------------")

    // Parte 2
    val resultPart2 = solveDay10Part2(incompleteStacks)
    println("--- Resultado del AoC 2021 Día 10 Parte 2 ---")
    println("Puntaje medio de autocompletado: $resultPart2")
    println("----------------------------------------------")
}

// Mapas de ayuda para la sintaxis
private val OPENERS = setOf('(', '[', '{', '<')
private val CHUNK_MATCHING = mapOf(')' to '(', ']' to '[', '}' to '{', '>' to '<')
private val CORRUPTION_SCORE = mapOf(')' to 3, ']' to 57, '}' to 1197, '>' to 25137)
private val AUTOCOMPLETE_SCORE = mapOf('(' to 1L, '[' to 2L, '{' to 3L, '<' to 4L)

/**
 * Resuelve la Parte 1 (corrupción) y filtra las pilas para la Parte 2.
 * @return Pair(Puntaje de corrupción, Lista de Stacks de líneas incompletas)
 */
fun solveDay10Part1(lines: List<String>): Pair<Long, List<Stack<Char>>> {
    var corruptionScore = 0L
    val incompleteStacks = mutableListOf<Stack<Char>>()

    for (line in lines) {
        val stack = Stack<Char>()
        var isCorrupted = false

        for (char in line) {
            if (char in OPENERS) {
                // Es un delimitador de apertura: añadir a la pila
                stack.push(char)
            } else {
                // Es un delimitador de cierre
                if (stack.isEmpty()) {
                    // Pila vacía al intentar cerrar (teóricamente no debería pasar en la entrada)
                    isCorrupted = true
                    break
                }

                val lastOpener = stack.pop()
                val expectedOpener = CHUNK_MATCHING[char]

                if (lastOpener != expectedOpener) {
                    // Mismatch: Línea corrupta. Añadir el puntaje de error.
                    corruptionScore += CORRUPTION_SCORE[char]!!
                    isCorrupted = true
                    break // Pasar a la siguiente línea
                }
            }
        }

        // Si la línea no estaba corrupta y la pila no está vacía, es incompleta.
        if (!isCorrupted && !stack.isEmpty()) {
            incompleteStacks.add(stack)
        }
    }

    return Pair(corruptionScore, incompleteStacks)
}

/**
 * Resuelve la Parte 2 (autocompletado) a partir de las pilas incompletas.
 * @param incompleteStacks La lista de Stacks que quedan de las líneas incompletas.
 * @return El puntaje medio de autocompletado.
 */
fun solveDay10Part2(incompleteStacks: List<Stack<Char>>): Long {
    val scores = mutableListOf<Long>()

    for (stack in incompleteStacks) {
        var lineScore = 0L

        // Iterar sobre la pila en orden LIFO (de arriba a abajo)
        while (!stack.isEmpty()) {
            val requiredCloser = stack.pop()
            val charScore = AUTOCOMPLETE_SCORE[requiredCloser]!!

            // Aplicar la fórmula: Score = (Score * 5) + NewCharScore
            lineScore = (lineScore * 5) + charScore
        }
        scores.add(lineScore)
    }

    // Encontrar la puntuación media (el valor central después de ordenar)
    scores.sort()
    val middleIndex = scores.size / 2

    return scores[middleIndex]
}