import java.io.File
import kotlin.math.abs

fun main() {
    val input = File("input.txt").readText().trim()
    val (xRange, yRange) = input.substringAfter("target area: ").split(", ")
    val x1 = xRange.substringAfter("x=").split("..")[0].toInt()
    val x2 = xRange.substringAfter("x=").split("..")[1].toInt()
    val y1 = yRange.substringAfter("y=").split("..")[0].toInt()
    val y2 = yRange.substringAfter("y=").split("..")[1].toInt()

    // Parte 1: Altura máxima (truco matemático)
    val maxY = abs(y1) * (abs(y1) - 1) / 2
    println("Parte 1: $maxY")

    // Parte 2: Simulación de todas las velocidades posibles
    var count = 0
    for (vx0 in 1..x2) {
        for (vy0 in y1..abs(y1)) {
            var x = 0; var y = 0
            var vx = vx0; var vy = vy0
            while (x <= x2 && y >= y1) {
                x += vx; y += vy
                if (x in x1..x2 && y in y1..y2) {
                    count++; break
                }
                if (vx > 0) vx-- else if (vx < 0) vx++
                vy--
            }
        }
    }
    println("Parte 2: $count")
}