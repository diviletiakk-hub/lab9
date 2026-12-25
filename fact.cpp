#include <iostream>
#include <map>
#include <vector>
#include <string>

// Инверсия map: значение -> список ключей
std::map<int, std::vector<std::string>> invertMap(const std::map<std::string, int>& original) {
    std::map<int, std::vector<std::string>> result;
    for (const auto& [key, value] : original) {
        result[value].push_back(key);
    }
    return result;
}

int main() {
    std::map<std::string, int> data = {{"a", 1}, {"b", 2}, {"c", 1}};
    auto inverted = invertMap(data);

    for (const auto& [val, keys] : inverted) {
        std::cout << val << ": ";
        for (const auto& k : keys) std::cout << k << " ";
        std::cout << "\n";
    }
    return 0;
}