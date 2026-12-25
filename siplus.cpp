#include <iostream>
#include <vector>
#include <algorithm>

std::vector<std::vector<int>> batch_vector(const std::vector<int>& data, size_t size) {
    std::vector<std::vector<int>> result;
    
    if (size == 0) return result; // защита от деления на 0 / бесконечного цикла

    for (size_t i = 0; i < data.size(); i += size) {
        size_t end = std::min(i + size, data.size());
        result.push_back(std::vector<int>(data.begin() + i, data.begin() + end));
    }
    return result;
}

int main() {
    std::vector<int> data = {1, 2, 3, 4, 5, 6, 7, 8, 9};
    auto batches = batch_vector(data, 3);

    for (const auto& batch : batches) {
        for (int x : batch) {
            std::cout << x << " ";
        }
        std::cout << "\n";
    }
    return 0;
}