import java.io.File
import java.util.PriorityQueue

data class Node(val x: Int, val y: Int, val cost: Int): Comparable<Node> {
    override fun compareTo(other: Node) = this.cost.compareTo(other.cost)
}

fun main() {
    val rawGrid = File("input.txt").readLines().map {line -> line.map { it.digitToInt()}
    }

    fun solve(multiplier: Int): Int {
        val rows = rawGrid.size
        val cols = rawGrid[0].size
        val totalRows = rows * multiplier
        val totalCols = cols * multiplier
        val dist = Array(totalRows) {IntArray(totalCols) {Int.MAX_VALUE} }
        val pq = PriorityQueue<Node>()

        dist[0][0] = 0
        pq.add(Node(0, 0, 0))
        while (pq.isNotEmpty()) {
            val (x, y, d) = pq.poll()
            if (d > dist[y][x]) continue
            if (x == totalCols - 1 && y == totalRows - 1) return d
            for((dx, dy) in listOf(0 to 1, 0 to -1, 1 to 0, -1 to 0)) {
                val nx = x + dx
                val ny = y + dy

                if (nx in 0 until totalCols && ny in 0 until totalRows) {
                //Calcular riesgo para mapa extendido
                    val baseRisk = rawGrid[ny % rows][nx % cols]
                    val addedRisk = (ny / rows) + (nx / cols)
                    var finalRisk = (baseRisk + addedRisk)
                    while (finalRisk > 9) finalRisk -= 9

                    if (dist[y][x] + finalRisk < dist[ny][nx]) {
                        dist[ny][nx] = dist[y][x] + finalRisk
                        pq.add(Node(nx, ny, dist[ny][nx]))
                    }
                }
            }
        }
        return -1
    }
    println("Parte 1: ${solve(1)}")
    println("Parte 2: ${solve(5)}")
}