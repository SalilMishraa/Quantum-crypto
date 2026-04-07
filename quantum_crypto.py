from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import numpy as np


def generate_quantum_key(n_bits):
    qc = QuantumCircuit(n_bits, n_bits)

    # Put all qubits in superposition
    for i in range(n_bits):
        qc.h(i)

    # Measure
    qc.measure(range(n_bits), range(n_bits))

    simulator = AerSimulator()
    result = simulator.run(qc, shots=1).result()
    counts = result.get_counts()

    key = list(counts.keys())[0]
    return key


def text_to_binary(text):
    return ''.join(format(ord(c), '08b') for c in text)


def binary_to_text(binary):
    chars = [binary[i:i+8] for i in range(0, len(binary), 8)]
    return ''.join(chr(int(c, 2)) for c in chars)


def xor_encrypt(message, key):
    return ''.join(
        str(int(m) ^ int(k))
        for m, k in zip(message, key)
    )


def encrypt_message(message):
    binary_msg = text_to_binary(message)
    key = generate_quantum_key(len(binary_msg))
    encrypted = xor_encrypt(binary_msg, key)

    return encrypted, key, binary_msg


def decrypt_message(cipher, key):
    decrypted_binary = xor_encrypt(cipher, key)
    return binary_to_text(decrypted_binary)