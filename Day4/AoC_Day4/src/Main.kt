import java.io.File


fun main() {
    val inputFileName = "input.txt"
    val lines: List<String> = try {
        File(inputFileName).readLines().filter { it.isNotBlank() } //ignorar lineas blanco
    } catch (e: Exception) {
        println("No se leyó archivo '$inputFileName'")
        return
    }

    if (lines.isEmpty()) {
        println("Archivo de entrada vacío")
        return
    }

    //1. Parseo numeros sorteados y tableros
    val drawnNumbers = lines.first().split(',').map { it.toInt() }
    val initialBoards = parseBoards(lines.drop(1))

    //Parte 1
    val resultPart1 = solveDay4Part1(drawnNumbers, initialBoards.map { it.copy() }) //copy para no modificar original
    println("Parte 1 - Puntuación primer tablero ganador: $resultPart1")
    //Parte 2
    val resultPart2 = solveDay4Part2(drawnNumbers, initialBoards.map { it.copy() })
    println("Parte 2 - Puntuación último tablero ganador: $resultPart2")


}

//Data class y bingo-logic
//Tablero bingo 5x5
data class Board (
    val numbers: List<List<Int>>,
    val marks: MutableList<MutableList<Boolean>> = MutableList(5) { MutableList(5) { false } }
) {
    //Func para marcar un número en tablero
    fun markNumber(number: Int) {
        numbers.forEachIndexed { r, row ->
            row.forEachIndexed { c, num ->
                if (num == number) {
                    marks[r][c] = true
                    return
                }
            }
        }
    }
    fun hasBingo(): Boolean {
        //Verificar filas
        if (marks.any {row -> row.all { it}}) return true
        //Verificar cols
        for (c in 0 until 5) {
            if (marks.all {row -> row[c]}) return true
        }
        return false
    }

    //Suma de numeros NO MARCADOS
    fun getUnmarkedSum(): Int {
        var sum = 0
        for (r in 0 until 5) {
            for (c in 0 until 5) {
                if (!marks[r][c]) {
                    sum += numbers[r][c]
                }
            }
        }
        return sum
    }
}

fun parseBoards(lines: List<String>): List<Board> {
    val boards = mutableListOf<Board>()

    //Tableros representados por bloques de 5 líneas
    lines.chunked(5).forEach {boardLines ->
        val numbers = boardLines.map {line ->
            // \\s+ es importante para dividir por uno o más espacios
            line.trim().split(Regex("\\s+")).map { it.toInt() }
        }
        boards.add(Board(numbers))
    }
    return boards
}


//Parte 1: 1st winner
fun solveDay4Part1(drawnNumbers: List<Int>, boards: List<Board>): Int {
    for (number in drawnNumbers) {
        for(board in boards) {
            board.markNumber(number)
            if (board.hasBingo()) {
                //Bingo encontrado
                return board.getUnmarkedSum() * number
            }
        }
    }
    return 0 //En caso de no haber ganador
}

//Parte 2: Last winner
fun solveDay4Part2(drawnNumbers: List<Int>, initialBoards: List<Board>): Int {
    var boards = initialBoards.toMutableList()
    val wonBoards = mutableSetOf<Board>() //Conjunto para rastreo de tableros que ya ganaron
    for (number in drawnNumbers) {
        for (board in boards) {
            //Marcar tableros que no hayan ganado
        if(board !in wonBoards) {
            board.markNumber(number)
            if (board.hasBingo()) {
                //Ultimo tablero activo en ganar
                if (boards.size - wonBoards.size == 1) {
                    //Ultimo tablero ganador.
                    return board.getUnmarkedSum() * number
                }
                wonBoards.add(board)
            }
        }
        }
    }
return 0 //En caso de haber error
}
