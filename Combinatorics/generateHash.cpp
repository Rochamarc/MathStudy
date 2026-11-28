#include <iostream>
#include <vector>
#include <string>
#include <random>
#include <cstring>

std::string hashGenerator(int hash_length){
    std::vector<std::string> options = {
        "a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", 
        "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x",
        "y", "z", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"
    };

    // Final string
    std::string hashString;

    for(int i = 0; i <= hash_length; i++){
        static std::random_device rd;
        static std::mt19937 generator(rd());

        std::uniform_int_distribution<int> distribution(0, options.size() -1);

        std::string character = options[distribution(generator)];
        
        hashString += character;
    }

    // std::cout << hashString << std::endl;

    return hashString;
}

extern "C" void hashGeneratorWrapper(int hash_length, char* buffer, int size){
    std::string value = hashGenerator(hash_length);

    std::strncpy(buffer, value.c_str(), size - 1);
    buffer[size - 1] = '\0';
}