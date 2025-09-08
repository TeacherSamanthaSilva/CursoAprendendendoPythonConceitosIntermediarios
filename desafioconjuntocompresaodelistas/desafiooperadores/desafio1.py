def primo(n):
    """
    Verifica se um número é primo.

    Args:
        n: O número a ser verificado.

    Returns:
        True se o número for primo, False caso contrário.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

# Testando a função
for n in [1, 5, 10, 13, 15, 17]:
    print(n, 'é número primo?', primo(n))