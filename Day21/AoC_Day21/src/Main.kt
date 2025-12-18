import java.io.File

fun main() {
    val input = File("input.txt").readLines()
    val p1Start = input[0].substringAfter("position: ").trim().toInt()
    val p2Start = input[1].substringAfter("position: ").trim().toInt()

    // --- PARTE 1: Dado Determinista ---
    println("Parte 1: ${solvePart1(p1Start, p2Start)}")

    // --- PARTE 2: Dado de Dirac (Cuántico) ---
    println("Parte 2: ${solvePart2(p1Start, p2Start)}")
}

fun solvePart1(p1Start: Int, p2Start: Int): Long {
    var p1Pos = p1Start
    var p2Pos = p2Start
    var p1Score = 0
    var p2Score = 0
    var dieValue = 0
    var rolls = 0

    fun roll(): Int {
        rolls++
        dieValue = if (dieValue == 100) 1 else dieValue + 1
        return dieValue
    }

    while (true) {
        // Turno Jugador 1
        val move1 = roll() + roll() + roll()
        p1Pos = (p1Pos + move1 - 1) % 10 + 1
        p1Score += p1Pos
        if (p1Score >= 1000) return p2Score.toLong() * rolls

        // Turno Jugador 2
        val move2 = roll() + roll() + roll()
        p2Pos = (p2Pos + move2 - 1) % 10 + 1
        p2Score += p2Pos
        if (p2Score >= 1000) return p1Score.toLong() * rolls
    }
}

fun solvePart2(p1Start: Int, p2Start: Int): Long {
    val memo = mutableMapOf<List<Int>, Pair<Long, Long>>()

    // Posibles sumas de 3 dados de 3 caras y cuántas veces ocurre cada suma
    // 3 dados de 1..3 dan sumas de 3 a 9
    val rollsDistribution = mutableMapOf<Int, Int>()
    for (d1 in 1..3) for (d2 in 1..3) for (d3 in 1..3) {
        val s = d1 + d2 + d3
        rollsDistribution[s] = rollsDistribution.getOrDefault(s, 0) + 1
    }

    fun play(p1: Int, s1: Int, p2: Int, s2: Int): Pair<Long, Long> {
        if (s1 >= 21) return 1L to 0L
        if (s2 >= 21) return 0L to 1L

        val state = listOf(p1, s1, p2, s2)
        if (memo.containsKey(state)) return memo[state]!!

        var totalWins = 0L to 0L

        for ((rollSum, frequency) in rollsDistribution) {
            val nextPos = (p1 + rollSum - 1) % 10 + 1
            val nextScore = s1 + nextPos

            // Invertimos el orden en la llamada porque ahora es el turno del jugador 2
            val (w2, w1) = play(p2, s2, nextPos, nextScore)

            totalWins = (totalWins.first + w1 * frequency) to (totalWins.second + w2 * frequency)
        }

        memo[state] = totalWins
        return totalWins
    }

    val finalWins = play(p1Start, 0, p2Start, 0)
    return maxOf(finalWins.first, finalWins.second)
}