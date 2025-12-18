import java.io.File

//Leer input.txt y presentar resultados
fun main() {
// 1. Lectura de la entrada de datos (el archivo 'input.txt')
    val commands: List<String> = try {
        // Lee todas las líneas del archivo de entrada
        File("input.txt").readLines()
    } catch (e: Exception) {
        println("ERROR: No se pudo leer el archivo 'input.txt'.")
        println("Asegúrate de que el archivo existe en la ubicación correcta.")
        return
    }
    //2. Parte 1
    val resultPart1 = solveDay2Part1(commands)
    println("--- Resultado del AoC 2021 Día 2 Parte 1 ---")
    println("Posición Horizontal * Profundidad (Simple): $resultPart1")
    println("----------------------------------------------")

    // 3. Parte 2
    val resultPart2 = solveDay2Part2(commands)
    println("--- Resultado del AoC 2021 Día 2 Parte 2 ---")
    println("Posición Horizontal * Profundidad (Con Aim): $resultPart2")
    println("----------------------------------------------")
}//main



fun solveDay2Part1(commands: List<String>): Int {
    var horizontalPosition = 0
    var depth = 0

    commands.forEach {
        command -> //Dividir comando en instr y valor
        val parts = command.split(" ")
        val instruction = parts[0]
        val value = parts[1].toInt()

        when(instruction) {
            "forward" -> horizontalPosition += value
            "down" -> depth += value
            "up" -> depth -= value
        }
    }
    return horizontalPosition * depth
}


fun solveDay2Part2(commands: List<String>): Long {
    var horizontalPosition = 0L //Long para evitar overflow en result. final
    var depth = 0L
    var aim = 0L

    commands.forEach { command ->
        val parts = command.split(" ")
        val instruction = parts[0]
        val value = parts[1].toLong()

        when (instruction) {
            "down" -> aim += value
            "up" -> aim -= value
            "forward" -> {
                horizontalPosition += value
                depth += aim * value
            }
        }
    }
        return horizontalPosition * depth
    }
