import java.io.File

fun main() {
    val lines = File("input.txt").readLines()
    val template = lines[0]
    val rules = lines.drop(2).associate {it.split(" -> ").let {
        (a, b) -> a to b }
    }

    fun solve(steps: Int): Long {
        var pairCounts = mutableMapOf<String, Long>()
        for (i in 0 until template.length -1) {
            val pair = template.substring(i, i + 2)
            pairCounts[pair] = pairCounts.getOrDefault(pair, 0) + 1
        }
        repeat(steps) {
            val nextCounts = mutableMapOf<String, Long>()
            pairCounts.forEach { pair, count ->
                val insert = rules[pair]!!
                val p1 = "${pair[0]}$insert"
                val p2 = "$insert${pair[1]}"
                nextCounts[p1] = nextCounts.getOrDefault(p1, 0) + count
                nextCounts[p2] = nextCounts.getOrDefault(p2, 0) + count
            }
            pairCounts = nextCounts
        }
        val charCounts = mutableMapOf<Char, Long>()
        pairCounts.forEach { (pair, count) -> charCounts[pair[0]] = charCounts.getOrDefault(pair[0], 0) + count}
        charCounts[template.last()] = charCounts.getOrDefault(template.last(), 0) + 1
        return charCounts.values.maxOf {it} - charCounts.values.minOf { it }
    }

    println("Parte 1: ${solve(10)}")
    println("Parte 2: ${solve(40)}")
}