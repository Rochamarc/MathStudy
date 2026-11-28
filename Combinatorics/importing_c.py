import ctypes


biblioteca = ctypes.CDLL("./generateHash.so")

biblioteca.hashGeneratorWrapper.argtypes = [
    ctypes.c_int,
    ctypes.c_char_p,
    ctypes.c_int
]

biblioteca.hashGeneratorWrapper.restype = None

buffer = ctypes.create_string_buffer(250)


hashes = []

for i in range(37**14):
    # key = generate_simple_hash(10)

    # This is my hash
    simpleHash = biblioteca.hashGeneratorWrapper(10, buffer, 256)
    simpleHash = buffer.value.decode("utf-8")

    # print(key)

    print(simpleHash)

    # sleep(0.1)

    if simpleHash in hashes:
        print("YUPIIIIII")
        print(f"We have a match at {i}")
        break

    hashes.append(simpleHash)

