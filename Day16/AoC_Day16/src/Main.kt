import java.io.File

class BitStream(val bits: String) {
    var pointer = 0
    fun read(n: Int): String = bits.substring(pointer, (pointer + n).also { pointer = it })
    fun readInt(n: Int): Int = read(n).toInt(2)
    fun hasBits(): Boolean = pointer < bits.length - 6
}

fun main() {
    val hex = File("input.txt").readText().trim()
    val bits = hex.map {it.digitToInt(16).toString(2).padStart(4, '0')}.joinToString("")
    val stream = BitStream(bits)
    var versionSum = 0L

    fun parse(): Long {
        versionSum += stream.readInt(3)
        val typeId = stream.readInt(3)
        if (typeId == 4) {
            var res = ""
            while (true) {
                val chunk = stream.read(5)
                res += chunk.substring(1)
                if(chunk[0] == '0') break
            }
            return res.toLong(2)
        } else {
            val subValues = mutableListOf<Long>()
            if (stream.readInt(1) == 0) {
                val totalLength = stream.readInt(15)
                val end = stream.pointer + totalLength
                while (stream.pointer < end) subValues.add(parse())
            } else {
                repeat(stream.readInt(11)) {subValues.add(parse())}
            }
            return when (typeId) {
                0 -> subValues.sum()
                1 -> subValues.fold(1L) {a, b -> a * b}
                2 -> subValues.minOrNull()!!
                3 -> subValues.maxOrNull()!!
                5 -> if (subValues[0] > subValues[1]) 1 else 0
                6 -> if (subValues[0] < subValues[1]) 1 else 0
                7 -> if (subValues[0] == subValues[1]) 1 else 0
                else -> 0
            }
        }
    }
    val resultP2 = parse()
    println("Parte 1: suma versiones -> $versionSum")
    println("Parte 2: resultado -> $resultP2")
}