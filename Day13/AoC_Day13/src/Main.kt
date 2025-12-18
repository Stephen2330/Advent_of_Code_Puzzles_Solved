import java.io.File

fun main() {
    val input = File("input.txt").readText().split("\n\n")
    var dots = input[0].lines().map {
        val (x, y) = it.split(",")
        x.toInt() to y.toInt()
    }.toSet()

    val instructions = input[1].lines().filter { it.startsWith("fold") }.map {
        val parts = it.substringAfter("fold along ").split("=")
        parts[0] to parts[1].toInt()
    }

    instructions.forEachIndexed { index, (axis, line) ->
        dots = dots.map { (x, y) ->
            if (axis == "x" && x > line) (2 * line - x) to y
            else if (axis == "y" && y > line) x to (2 * line - y)
            else x to y
        }.toSet()
        if (index == 0) println("Parte 1: ${dots.size}")
    }
    println("Parte 2: ")
    val maxX = dots.maxOf { it.first }
    val maxY = dots.maxOf { it.second }
    for (y in 0..maxY) {
        for (x in 0..maxX) {
            print(if (dots.contains(x to y)) "█" else " ")
        }
        println()
    }
}
