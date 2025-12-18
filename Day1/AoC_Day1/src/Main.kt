import java.io.File

fun main() {
    val input = File("AoC_Day1/input.txt")
        .readLines()
        .map { it.toInt() }

    // ---------- Part 1 ----------
    var increases = 0
    for (i in 1 until input.size) {
        if (input[i] > input[i - 1]) {
            increases++
        }
    }

    // ---------- Part 2 ----------
    var increasesWindow = 0
    for (i in 3 until input.size) {
        val prev = input[i - 1] + input[i - 2] + input[i - 3]
        val curr = input[i] + input[i - 1] + input[i - 2]
        if (curr > prev) {
            increasesWindow++
        }
    }

    println("Part 1: $increases")
    println("Part 2: $increasesWindow")
}
