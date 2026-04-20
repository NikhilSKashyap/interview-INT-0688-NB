#include <iostream>

/**
 * @brief Adds two integers.
 * @param a First integer.
 * @param b Second integer.
 * @return Sum of a and b.
 */
int add(int a, int b) {
    return a + b;
}

/**
 * @brief Entry point. Demonstrates add() with sample inputs.
 */
int main() {
    std::cout << add(3, 4) << "\n";    // 7
    std::cout << add(-1, 5) << "\n";   // 4
    std::cout << add(0, 0) << "\n";    // 0
    return 0;
}
