from typing import Dict, List

from services.primes_service import get_first_five_prime_numbers


def show_first_five_prime_numbers() -> Dict[str, List[int]]:
    prime_numbers = get_first_five_prime_numbers()
    return {"prime_numbers": prime_numbers}
