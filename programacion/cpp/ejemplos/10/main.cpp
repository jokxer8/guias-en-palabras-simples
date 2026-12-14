#include <fstream>
#include <iostream>
#include <string>

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Indica un archivo de lecturas\n";
        return 2;
    }
    std::ifstream entrada(argv[1]);
    if (!entrada) {
        std::cerr << "No se pudo abrir el archivo\n";
        return 1;
    }
    unsigned total = 0;
    std::string linea;
    while (std::getline(entrada, linea)) {
        if (linea.empty()) continue;
        std::cout << linea << '\n';
        ++total;
    }
    if (entrada.bad() || !entrada.eof()) {
        std::cerr << "La lectura no terminó correctamente\n";
        return 3;
    }
    std::cout << "Lecturas: " << total << '\n';
}
