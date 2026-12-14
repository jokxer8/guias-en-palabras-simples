#include <iostream>
#include "catalogo.hpp"
int main() {
    const std::vector<std::string> lecturas{"El Caribe", "Aprender C++"};
    std::cout << "Lecturas: " << contar(lecturas) << '\n';
}
