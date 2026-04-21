import sympy
sep ='|'

def add_sep(message):
    message_list_format = []
    for character in message:
        message_list_format.append(character + sep)
    return "".join(message_list_format)

def ascii_encode(message):
    message_ascii = []
    message = add_sep(message)
    for character in message:
        code = ord(character)
        message_ascii.append(str(code))
    return int("".join(message_ascii))

def ascii_decode(message):
    decode_msg=[]
    split_ascii = (str(message)).split(str(ord(sep)))
    for value in split_ascii :
        if value != "":
            decode_msg.append(chr(int(value)))
    return "".join(decode_msg)

def gen_prime_number(size_of_prime_number=124):
    return sympy.randprime(10 ** (size_of_prime_number - 1), 10 ** size_of_prime_number - 1)

def is_prime(number):
    return sympy.isprime(number)

def gen_prime_number_between(start_value, end_value):
    return sympy.randprime(start_value, end_value)

def modular_inverse (e, φ):
    r1 = φ
    r2 = e
    t1 = 0
    t2 = 1
    while r2 > 0:
        q = r1 // r2
        r = r1 - q * r2
        t = t1 - q * t2

        r1 = r2
        r2 = r
        t1 = t2
        t2 = t

    if r1 != 1:
        return None

    if t1 < 0:
        t1 = t1 + φ

    return t1


def crypt(message, exposant, modulo):
    crypted = 1
    base = message % modulo

    while exposant > 0:
        if exposant % 2 == 1:
            crypted = (crypted * base) % modulo

        base = (base ** 2) % modulo
        exposant //= 2

    return crypted

def decrypt(message, exposant, modulo):
    decrypted = 1
    base = message % modulo

    while exposant > 0:
        if exposant % 2 == 1:
            decrypted = (decrypted * base) % modulo

        base = (base ** 2) % modulo
        exposant //= 2

    return decrypted

# Fonction pour générer tous les nombres premiers jusqu'à une limite donnée (Crible d'Ératosthène)
def generate_primes_up_to(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False  # 0 et 1 ne sont pas premiers
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, limit + 1, i):
                sieve[j] = False
    return [x for x in range(limit + 1) if sieve[x]]

# Vérification de primalité (Approche naïve)
def is_prime_naive(number):
    if number <= 1:
        return False
    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False
    return True

# Factorisation d'un nombre en utilisant les nombres premiers (via le Crible d'Ératosthène)
def factorize_with_primes(number):
    primes = generate_primes_up_to(int(number**0.5) + 1)
    factors = []
    for prime in primes:
        while number % prime == 0:
            factors.append(prime)
            number //= prime
    if number > 1:
        factors.append(number)
    return factors

# Calcul du PGCD (Approche naïve)
def gcd_naive(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Calcul du PPCM (Approche naïve)
def lcm_naive(a, b):
    return abs(a * b) // gcd_naive(a, b)

# Calcul du PGCD (Optimisé avec Crible d'Ératosthène pour les facteurs premiers)
def gcd_with_primes(a, b):
    factors_a = set(factorize_with_primes(a))
    factors_b = set(factorize_with_primes(b))
    common_factors = factors_a.intersection(factors_b)
    gcd = 1
    for factor in common_factors:
        gcd *= factor
    return gcd

# Calcul du PPCM (Optimisé avec PGCD)
def lcm_with_gcd(a, b):
    return abs(a * b) // gcd_naive(a, b)