from tools import gen_prime_number, gen_prime_number_between, modular_inverse, crypt, ascii_encode, ascii_decode

class RsaEntity:
    def __init__(self, name):
        self.name = name.lower()
        self.private_key = None
        self.public_key = None
        self.gen_key()

    def gen_key(self):
        # 1. Générer deux grands nombres premiers
        big_number_a = gen_prime_number(60)
        big_number_b = gen_prime_number(70)

        n = big_number_a * big_number_b  # Produit des deux premiers
        phi = (big_number_a - 1) * (big_number_b - 1)  # Calcul de φ(n)

        # 2. Choisir un exposant public e (copremier avec φ)
        public_key_exponent = gen_prime_number(20)
        if modular_inverse(public_key_exponent, phi) is None:
            raise ValueError("Impossible de générer un exposant public valide")

        # 3. Calculer l'inverse modulaire pour obtenir la clé privée
        private_key_exponent = modular_inverse(public_key_exponent, phi)

        # 4. Stocker les clés
        self.public_key = (n, public_key_exponent)
        self.private_key = (n, private_key_exponent)

    def get_private_key(self):
        return self.private_key

    def get_public_key(self):
        return self.public_key

    def crypt_message(self, message):
        # Encodage ASCII du message
        encoded_message = ascii_encode(message)

        # Récupérer les paramètres de la clé publique
        n, e = self.public_key

        # Chiffrement avec l'exponentiation modulaire rapide
        crypted_message = crypt(encoded_message, e, n)

        return crypted_message

    def decrypt_message(self, message):
        # Récupérer les paramètres de la clé privée
        n, d = self.private_key

        # Déchiffrement avec l'exponentiation modulaire rapide
        decrypted_message = crypt(message, d, n)  # La fonction crypt est réutilisée ici

        # Décodage ASCII pour récupérer le message original
        decoded_message = ascii_decode(decrypted_message)

        return decoded_message

