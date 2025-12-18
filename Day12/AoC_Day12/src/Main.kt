import java.io.File

fun main() {
    val adj = mutableMapOf<String, MutableList<String>>()
    File("input.txt").forEachLine { line ->
        val (a, b) = line.split("-")
        adj.getOrPut(a) { mutableListOf() }.add(b)
        adj.getOrPut(b) { mutableListOf() }.add(a)
    }

    fun countPaths(current: String, visited: Set<String>, part2: Boolean, doubleVisit: String?): Int {
        if (current == "end") return 1
        var total = 0
        for (neighbor in adj[current]!!) {
            if (neighbor == "start") continue
            if (neighbor[0].isUpperCase()) {
                total += countPaths(neighbor, visited, part2, doubleVisit)
            } else {
                if (neighbor !in visited) {
                    total += countPaths(neighbor, visited + neighbor, part2, doubleVisit)
                } else if (part2 && doubleVisit == null) {
                    total += countPaths(neighbor, visited, part2, neighbor)
                }
            }
        }
        return total
    }

    println("Parte 1: ${countPaths("start", setOf("start"), false, null)}")
    println("Parte 2: ${countPaths("start", setOf("start"), true, null)}")
}