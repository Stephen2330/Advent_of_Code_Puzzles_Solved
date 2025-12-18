import java.io.File

fun main() {
    val lines = File("input.txt").readLines()
    val algo = lines[0].map { it == '#' }
    // Usamos un Set de Pairs para representar solo los píxeles encendidos
    var grid = mutableSetOf<Pair<Int, Int>>()
    lines.drop(2).forEachIndexed { r, line ->
        line.forEachIndexed { c, char -> if (char == '#') grid.add(r to c) }
    }

    fun solve(iterations: Int): Int {
        var currentGrid = grid.toSet()
        var backgroundIsOn = false

        repeat(iterations) {
            val nextGrid = mutableSetOf<Pair<Int, Int>>()

            // Expandimos el rango 1 unidad más allá de los píxeles conocidos
            val minR = currentGrid.minOf { it.first }; val maxR = currentGrid.maxOf { it.first }
            val minC = currentGrid.minOf { it.second }; val maxC = currentGrid.maxOf { it.second }

            for (r in (minR - 1)..(maxR + 1)) {
                for (c in (minC - 1)..(maxC + 1)) {
                    var index = 0
                    // Miramos la ventana 3x3
                    for (dr in -1..1) {
                        for (dc in -1..1) {
                            val nr = r + dr
                            val nc = c + dc
                            val bit = if (nr in minR..maxR && nc in minC..maxC) {
                                if (currentGrid.contains(nr to nc)) 1 else 0
                            } else {
                                if (backgroundIsOn) 1 else 0
                            }
                            index = (index shl 1) or bit
                        }
                    }
                    if (algo[index]) nextGrid.add(r to c)
                }
            }
            currentGrid = nextGrid
            // El truco del infinito: si algo[0] es '#' y algo[511] es '.', el fondo parpadea.
            backgroundIsOn = if (backgroundIsOn) algo[511] else algo[0]
        }
        return currentGrid.size
    }

    println("Parte 1: ${solve(2)}")
    println("Parte 2: ${solve(50)}")
}