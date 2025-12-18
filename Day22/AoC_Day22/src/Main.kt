import java.io.File
import kotlin.math.max
import kotlin.math.min

data class Cube(val on: Boolean, val x1: Long, val x2: Long, val y1: Long, val y2: Long, val z1: Long, val z2: Long) {
    val volume: Long get() = (x2 - x1 + 1) * (y2 - y1 + 1) * (z2 - z1 + 1)

    fun intersect(other: Cube, newState: Boolean): Cube? {
        val nx1 = max(x1, other.x1); val nx2 = min(x2, other.x2)
        val ny1 = max(y1, other.y1); val ny2 = min(y2, other.y2)
        val nz1 = max(z1, other.z1); val nz2 = min(z2, other.z2)
        if (nx1 > nx2 || ny1 > ny2 || nz1 > nz2) return null
        return Cube(newState, nx1, nx2, ny1, ny2, nz1, nz2)
    }
}

fun main() {
    val lines = File("input.txt").readLines()
    val cubes = lines.map { line ->
        val on = line.startsWith("on")
        val coords = line.substringAfter(" ").split(",")
        val x = coords[0].substringAfter("=").split("..").map { it.toLong() }
        val y = coords[1].substringAfter("=").split("..").map { it.toLong() }
        val z = coords[2].substringAfter("=").split("..").map { it.toLong() }
        Cube(on, x[0], x[1], y[0], y[1], z[0], z[1])
    }

    fun solve(limit: Boolean): Long {
        val finalCubes = mutableListOf<Cube>()
        for (c in cubes) {
            if (limit && (abs(c.x1) > 50)) continue
            val intersections = mutableListOf<Cube>()
            for (f in finalCubes) {
                // Si hay intersección, añadimos un cubo con signo opuesto para anular el área
                val inter = c.intersect(f, !f.on)
                if (inter != null) intersections.add(inter)
            }
            finalCubes.addAll(intersections)
            if (c.on) finalCubes.add(c)
        }
        return finalCubes.sumOf { if (it.on) it.volume else -it.volume }
    }

    println("Parte 1: ${solve(true)}")
    println("Parte 2: ${solve(false)}")
}

fun abs(n: Long) = if (n < 0) -n else n