import java.io.File

fun main() {
    val lines = File("input.txt").readLines()
    val blocks = lines.chunked(18)
    val stack = mutableListOf<Pair<Int, Int>>()
    val constraints = mutableListOf<Triple<Int, Int, Int>>() // (idx1, idx2, diff)

    // Analizamos los parámetros variables de cada bloque
    blocks.forEachIndexed { i, block ->
        val div = block[4].split(" ").last().toInt()
        val xAdd = block[5].split(" ").last().toInt()
        val yAdd = block[15].split(" ").last().toInt()

        if (div == 1) {
            stack.add(i to yAdd)
        } else {
            val (prevIdx, prevAdd) = stack.removeAt(stack.size - 1)
            constraints.add(Triple(prevIdx, i, prevAdd + xAdd))
        }
    }

    val max = LongArray(14); val min = LongArray(14)
    for ((i, j, diff) in constraints) {
        // Para el máximo
        for (v in 9 downTo 1) {
            if (v + diff in 1..9) {
                max[i] = v.toLong(); max[j] = (v + diff).toLong()
                break
            }
        }
        // Para el mínimo
        for (v in 1..9) {
            if (v + diff in 1..9) {
                min[i] = v.toLong(); min[j] = (v + diff).toLong()
                break
            }
        }
    }
    println("Parte 1: ${max.joinToString("")}")
    println("Parte 2: ${min.joinToString("")}")
}