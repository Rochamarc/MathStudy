#include <iostream>
#include <vector>
#include <string>
#include <random>
#include <unordered_set>

std::string hashGenerator(int hash_length){
    /*Generate one hash based on the hash_lentgh parameter
    */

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

int compare_elements(const std::vector<std::string>& hashes, const std::string& hash){
    // Return 0 or 1

    for (int i = 0; i < hashes.size(); i++){
        if (hashes[i] == hash) {
            return 1;
        }
    }

    return 0;
}

int main(void){
    int n_hashes = 1000000;
    std::unordered_set<std::string> hashes;

    for (int i = 0; i <= n_hashes; i++) {
        std::string hash = hashGenerator(5);

        std::cout << "Gerando hash número " << i 
                  << " de valor => " << hash << std::endl;
        
        auto result = hashes.insert(hash);

        // Detecting colision
        if (!result.second) {
            std::cout << "Colisao encontrada!" << std::endl;
            std::cout << "Hash: " << hash << std::endl;
            std::cout << "Quantidade de hashes geradas: "
                      << i + 1 << std::endl;

            return 0;
        }

        std::cout << "Nenhuma colisão encontrada." << std::endl;
    }

    std::cout << "O programa terminou de rodar e não foi encontrado o mesmo padrão duas vezes." << std::endl;

    return 0;
}