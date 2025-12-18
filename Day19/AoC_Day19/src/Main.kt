import java.io.File
import kotlin.math.abs

data class Vec3(val x: Int, val y: Int, val z: Int) {
    operator fun plus(v: Vec3) = Vec3(x + v.x, y + v.y, z + v.z)
    operator fun minus(v: Vec3) = Vec3(x - v.x, y - v.y, z - v.z)
    fun manhattan(v: Vec3) = abs(x - v.x) + abs(y - v.y) + abs(z - v.z)

    fun rotate(i: Int): Vec3 = when (i) {
        0 -> Vec3(x, y, z); 1 -> Vec3(x, z, -y); 2 -> Vec3(x, -y, -z); 3 -> Vec3(x, -z, y)
        4 -> Vec3(y, x, -z); 5 -> Vec3(y, z, x); 6 -> Vec3(y, -x, z); 7 -> Vec3(y, -z, -x)
        8 -> Vec3(z, x, y); 9 -> Vec3(z, y, -x); 10 -> Vec3(z, -x, -y); 11 -> Vec3(z, -y, x)
        12 -> Vec3(-x, y, -z); 13 -> Vec3(-x, z, y); 14 -> Vec3(-x, -y, z); 15 -> Vec3(-x, -z, -y)
        16 -> Vec3(-y, x, z); 17 -> Vec3(-y, z, -x); 18 -> Vec3(-y, -x, -z); 19 -> Vec3(-y, -z, x)
        20 -> Vec3(-z, x, -y); 21 -> Vec3(-z, y, x); 22 -> Vec3(-z, -x, y); 23 -> Vec3(-z, -y, -x)
        else -> error("!")
    }
}

fun main() {
    val scanners = File("input.txt").readText().trim().split("\n\n").map { block ->
        block.lines().drop(1).map { line ->
            val (x, y, z) = line.split(",").map { it.toInt() }
            Vec3(x, y, z)
        }.toSet()
    }

    val resolvedBeacons = scanners[0].toMutableSet()
    val scannerPositions = mutableListOf(Vec3(0, 0, 0))
    val remaining = scanners.drop(1).toMutableList()

    while (remaining.isNotEmpty()) {
        var foundIdx = -1
        for (idx in remaining.indices) {
            val candidate = remaining[idx]
            var found = false
            for (rot in 0..23) {
                val rotated = candidate.map { it.rotate(rot) }
                val offsets = mutableMapOf<Vec3, Int>()
                for (b1 in resolvedBeacons) {
                    for (b2 in rotated) {
                        val offset = b1 - b2
                        offsets[offset] = offsets.getOrDefault(offset, 0) + 1
                        if (offsets[offset]!! >= 12) {
                            resolvedBeacons.addAll(rotated.map { it + offset })
                            scannerPositions.add(offset)
                            foundIdx = idx
                            found = true; break
                        }
                    }
                    if (found) break
                }
                if (found) break
            }
            if (found) break
        }
        remaining.removeAt(foundIdx)
    }

    println("Parte 1: ${resolvedBeacons.size}")
    var maxDist = 0
    for (s1 in scannerPositions) for (s2 in scannerPositions) maxDist = maxOf(maxDist, s1.manhattan(s2))
    println("Parte 2: $maxDist")
}