#include "evaluate.h"

#include <cctype>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <limits>
#include <string>
#include <windows.h>

namespace {

bool parseInput(const std::string& line, double& value) {
    const char* begin = line.c_str();
    char* end = nullptr;
    value = std::strtod(begin, &end);
    if (end == begin) {
        return false;
    }

    while (*end != '\0' && std::isspace(static_cast<unsigned char>(*end)) != 0) {
        ++end;
    }
    return *end == '\0';
}

} // namespace

int main() {
    SetConsoleCP(CP_UTF8);
    SetConsoleOutputCP(CP_UTF8);

    std::cout << "Введите x (> 0): ";
    std::string line;
    if (!std::getline(std::cin, line)) {
        std::cerr << "Ошибка: не удалось прочитать ввод.\n";
        return 1;
    }

    double x = 0.0;
    if (!parseInput(line, x)) {
        std::cerr << "Ошибка: введите одно число.\n";
        return 1;
    }

    double result = 0.0;
    const int status = evaluate(x, &result);
    if (status == EvaluateStatus::InvalidArgument) {
        std::cerr << "Ошибка: x должен быть конечным положительным числом.\n";
        return 1;
    }
    if (status == EvaluateStatus::Overflow) {
        std::cerr << "Ошибка: результат превышает диапазон типа double.\n";
        return 1;
    }

    std::cout << "f(x) = " << std::setprecision(std::numeric_limits<double>::max_digits10)
              << std::scientific << result << '\n';
    return 0;
}
