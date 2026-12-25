#include <iostream>
#include <vector>
#include <cmath>

// Проверка на простоту
bool isPrime(int n) {
    if (n < 2) return false;
    for (int i = 2; i <= std::sqrt(n); ++i) {
        if (n % i == 0) return false;
    }
    return true;
}

// Функция возвращает первые count простых чисел
std::vector<int> getFirstPrimes(int count) {
    std::vector<int> primes;
    int num = 2;
    while ((int)primes.size() < count) {
        if (isPrime(num)) {
            primes.push_back(num);
        }
        num++;
    }
    return primes;
}

int main() {
    const int N = 20;
    std::vector<int> primes = getFirstPrimes(N);

    std::cout << "Первые " << N << " простых чисел:\n";
    for (int p : primes) {
        std::cout << p << " ";
    }
    std::cout << "\n";

    return 0;
}