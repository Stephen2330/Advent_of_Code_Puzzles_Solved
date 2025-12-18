import java.io.File

fun main() {
    var grid = File("input.txt").readLines().map { it.toCharArray() }.toTypedArray()
    val rows = grid.size
    val cols = grid[0].size
    var steps = 0

    while (true) {
        steps++
        var moved = false

        // Fase Este (>)
        var nextGrid = Array(rows) { r -> grid[r].copyOf() }
        for (r in 0 until rows) {
            for (c in 0 until cols) {
                if (grid[r][c] == '>' && grid[r][(c + 1) % cols] == '.') {
                    nextGrid[r][(c + 1) % cols] = '>'
                    nextGrid[r][c] = '.'
                    moved = true
                }
            }
        }
        grid = nextGrid

        // Fase Sur (v)
        nextGrid = Array(rows) { r -> grid[r].copyOf() }
        for (r in 0 until rows) {
            for (c in 0 until cols) {
                if (grid[r][c] == 'v' && grid[(r + 1) % rows][c] == '.') {
                    nextGrid[(r + 1) % rows][c] = 'v'
                    nextGrid[r][c] = '.'
                    moved = true
                }
            }
        }
        grid = nextGrid

        if (!moved) break
    }
    println("Parte 1 (Paso final): $steps")
    println("¡Felicidades! Has completado el Advent of Code 2021.")
}