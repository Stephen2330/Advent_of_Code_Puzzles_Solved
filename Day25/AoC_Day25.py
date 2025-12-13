def code_at_position(row, col):
    """
    Calcula el código en la posición (row, col)
    usando el patrón diagonal del puzzle.
    """
    # Determinar el índice en la secuencia diagonal
    n = row + col - 1  # sum index
    index = n * (n - 1) // 2 + col  # posición en la secuencia, 1-based

    code = 20151125
    for _ in range(1, index):
        code = (code * 252533) % 33554393
    return code

if __name__ == "__main__":
    # tu input
    row = 2978  # Sacado del input.txt
    col = 3083  # Sacado del input.txt

    result = code_at_position(row, col)
    print("Day 25 - Código en la posición:", result)
