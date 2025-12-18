import java.io.File
import kotlin.math.ceil

data class Element(var value: Int, var depth: Int)

fun parseSnail(s: String): MutableList<Element> {
    val res = mutableListOf<Element>()
    var depth = 0
    s.forEach { c ->
        when (c) {
            '[' -> depth++
            ']' -> depth--
            in '0'..'9' -> res.add(Element(c.digitToInt(), depth))
        }
    }
    return res
}

fun reduce(num: MutableList<Element>) {
    while (true) {
        val explodeIdx = num.indexOfFirst { it.depth > 4 }
        if (explodeIdx != -1) {
            if (explodeIdx > 0) num[explodeIdx - 1].value += num[explodeIdx].value
            if (explodeIdx + 2 < num.size) num[explodeIdx + 2].value += num[explodeIdx + 1].value
            num[explodeIdx] = Element(0, num[explodeIdx].depth - 1)
            num.removeAt(explodeIdx + 1)
            continue
        }
        val splitIdx = num.indexOfFirst { it.value >= 10 }
        if (splitIdx != -1) {
            val v = num[splitIdx].value
            val d = num[splitIdx].depth
            num[splitIdx] = Element(v / 2, d + 1)
            num.add(splitIdx + 1, Element(ceil(v / 2.0).toInt(), d + 1))
            continue
        }
        break
    }
}

fun magnitude(num: MutableList<Element>): Int {
    while (num.size > 1) {
        for (i in 0 until num.size - 1) {
            if (num[i].depth == num[i + 1].depth) {
                num[i] = Element(num[i].value * 3 + num[i + 1].value * 2, num[i].depth - 1)
                num.removeAt(i + 1)
                break
            }
        }
    }
    return num[0].value
}

fun main() {
    val lines = File("input.txt").readLines()

    // Parte 1
    var current = parseSnail(lines[0])
    for (i in 1 until lines.size) {
        current.forEach { it.depth++ }
        current.addAll(parseSnail(lines[i]).onEach { it.depth++ })
        reduce(current)
    }
    println("Parte 1: ${magnitude(current)}")

    // Parte 2
    var maxMag = 0
    for (i in lines.indices) {
        for (j in lines.indices) {
            if (i == j) continue
            val sum = parseSnail(lines[i]).onEach { it.depth++ }
            sum.addAll(parseSnail(lines[j]).onEach { it.depth++ })
            reduce(sum)
            maxMag = maxOf(maxMag, magnitude(sum))
        }
    }
    println("Parte 2: $maxMag")
}