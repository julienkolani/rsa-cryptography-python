from rsa import *

mr_robot = RsaEntity("Mr Robot")

public_key = mr_robot.get_public_key()
private_key = mr_robot.get_private_key()

print("Clé publique :", public_key)
print("Clé privée :", private_key)

message = "Hello RSA!"

# Chiffrement
crypted_message = mr_robot.crypt_message(message)
print("Message chiffré :", crypted_message)

# Déchiffrement
decrypted_message = mr_robot.decrypt_message(crypted_message)
print("Message déchiffré :", decrypted_message)
