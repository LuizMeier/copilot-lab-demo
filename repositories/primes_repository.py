from typing import List


def get_prime_numbers(total: int) -> List[int]:
    primes: List[int] = []
    number = 2

    while len(primes) < total:
        is_prime = True
        divisor = 2

        while divisor * divisor <= number:
            if number % divisor == 0:
                is_prime = False
                break
            divisor += 1

        if is_prime:
            primes.append(number)

        number += 1

    return primes
