from typing import List

from repositories.primes_repository import get_prime_numbers


def get_first_five_prime_numbers() -> List[int]:
    return get_prime_numbers(5)
