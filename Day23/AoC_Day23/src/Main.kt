import java.io.File
import java.util.*

val COSTS = mapOf('A' to 1, 'B' to 10, 'C' to 100, 'D' to 1000)
val ROOM_X = mapOf('A' to 2, 'B' to 4, 'C' to 6, 'D' to 8)

data class State(val hallway: CharArray, val rooms: List<List<Char>>, val energy: Int)

fun main() {
    val lines = File("input.txt").readLines()

    // Extracción automática de letras de tu input.txt
    // Las letras están en las columnas 3, 5, 7 y 9 de las líneas 2 y 3
    val row1 = lines[2].filter { it.isLetter() }
    val row2 = lines[3].filter { it.isLetter() }

    val initialRoomsP1 = listOf(
        listOf(row1[0], row2[0]), // Habitación A
        listOf(row1[1], row2[1]), // Habitación B
        listOf(row1[2], row2[2]), // Habitación C
        listOf(row1[3], row2[3])  // Habitación D
    )

    println("Parte 1: ${solve(initialRoomsP1)}")

    // Para la Parte 2, se insertan dos filas fijas en medio
    val extra = listOf(
        listOf('D', 'D'),
        listOf('C', 'B'),
        listOf('B', 'A'),
        listOf('A', 'C')
    )
    val initialRoomsP2 = initialRoomsP1.mapIndexed { i, room ->
        listOf(room[0], extra[i][0], extra[i][1], room[1])
    }

    println("Parte 2: ${solve(initialRoomsP2)}")
}

fun solve(initialRooms: List<List<Char>>): Int {
    val roomSize = initialRooms[0].size
    val start = State(CharArray(11) { '.' }, initialRooms, 0)
    val pq = PriorityQueue<State>(compareBy { it.energy })
    val visited = mutableMapOf<Pair<String, List<List<Char>>>, Int>()

    pq.add(start)

    while (pq.isNotEmpty()) {
        val curr = pq.poll()
        val stateKey = curr.hallway.concatToString() to curr.rooms
        if (visited.getOrDefault(stateKey, Int.MAX_VALUE) <= curr.energy) continue
        visited[stateKey] = curr.energy

        // ¿Objetivo alcanzado?
        if (curr.rooms.indices.all { i -> curr.rooms[i].all { it == 'A' + i } }) return curr.energy

        // 1. De Pasillo a Habitación
        for (i in curr.hallway.indices) {
            val amph = curr.hallway[i]
            if (amph == '.') continue

            val targetRoomIdx = amph - 'A'
            val targetX = ROOM_X[amph]!!

            if (canMoveToRoom(i, targetX, targetRoomIdx, curr)) {
                val dist = Math.abs(targetX - i)
                val roomPos = curr.rooms[targetRoomIdx].count { it == '.' } - 1
                val totalDist = dist + roomPos + 1

                val nextHallway = curr.hallway.copyOf().apply { this[i] = '.' }
                val nextRooms = curr.rooms.mapIndexed { ri, room ->
                    if (ri == targetRoomIdx) room.toMutableList().apply { this[roomPos] = amph } else room
                }
                pq.add(State(nextHallway, nextRooms, curr.energy + totalDist * COSTS[amph]!!))
            }
        }

        // 2. De Habitación a Pasillo
        for (ri in curr.rooms.indices) {
            val amphIdx = curr.rooms[ri].indexOfFirst { it != '.' }
            if (amphIdx == -1 || curr.rooms[ri].drop(amphIdx).all { it == 'A' + ri }) continue

            val amph = curr.rooms[ri][amphIdx]
            val startX = ROOM_X['A' + ri]!!

            for (destX in listOf(0, 1, 3, 5, 7, 9, 10)) {
                if (pathClear(startX, destX, curr.hallway)) {
                    val dist = Math.abs(startX - destX) + amphIdx + 1
                    val nextHallway = curr.hallway.copyOf().apply { this[destX] = amph }
                    val nextRooms = curr.rooms.mapIndexed { i, room ->
                        if (i == ri) room.toMutableList().apply { this[amphIdx] = '.' } else room
                    }
                    pq.add(State(nextHallway, nextRooms, curr.energy + dist * COSTS[amph]!!))
                }
            }
        }
    }
    return -1
}

fun pathClear(x1: Int, x2: Int, hallway: CharArray): Boolean {
    val range = if (x1 < x2) (x1 + 1)..x2 else (x2..x1 - 1)
    return range.all { hallway[it] == '.' }
}

fun canMoveToRoom(hallX: Int, roomX: Int, roomIdx: Int, state: State): Boolean {
    val amph = state.hallway[hallX]
    if (!state.rooms[roomIdx].all { it == '.' || it == amph }) return false
    return pathClear(hallX, roomX, state.hallway)
}