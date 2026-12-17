#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <ctime>
#include <sstream>

using namespace std;

struct LISResult {
    int maxLength;
    vector<int> sequence;
};

LISResult solveLIS(const vector<int>& arr, bool strict) {
    int n = arr.size();
    if (n == 0) return {0, {}};

    vector<int> dp(n, 1);
    vector<int> prev(n, -1);

    for (int i = 1; i < n; ++i) {
        for (int j = 0; j < i; ++j) {
            bool valid = strict ? (arr[j] < arr[i]) : (arr[j] <= arr[i]);
            if (valid && dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
                prev[i] = j;
            }
        }
    }

    int maxLen = 0;
    int endIdx = 0;
    for (int i = 0; i < n; ++i) {
        if (dp[i] > maxLen) {
            maxLen = dp[i];
            endIdx = i;
        }
    }

    vector<int> lisSeq;
    for (int curr = endIdx; curr != -1; curr = prev[curr]) {
        lisSeq.push_back(arr[curr]);
    }
    reverse(lisSeq.begin(), lisSeq.end());

    return {maxLen, lisSeq};
}

void printArray(const vector<int>& arr) {
    cout << "[ ";
    for (size_t i = 0; i < arr.size(); ++i) {
        cout << arr[i] << (i + 1 < arr.size() ? ", " : " ");
    }
    cout << "]\n";
}

int main() {
    srand(static_cast<unsigned int>(time(0)));
    int choice;

    cout << "==========================================================\n";
    cout << "  PROGRAM LARGEST MONOTONICALLY INCREASING SUBSEQUENCE\n";
    cout << "==========================================================\n";
    cout << "Pilih metode input data:\n";
    cout << "1. Input deret angka secara manual\n";
    cout << "2. Generate deret angka acak (Random)\n";
    cout << "3. Gunakan data uji bawaan (4, 1, 13, 7, 0, 2, 8, 11, 3)\n";
    cout << "Pilihan (1-3): ";
    cin >> choice;
    cin.ignore();

    vector<int> arr;

    if (choice == 1) {
        cout << "Masukkan deret bilangan bulat (pisahkan dengan spasi):\n> ";
        string line;
        getline(cin, line);
        stringstream ss(line);
        int num;
        while (ss >> num) {
            arr.push_back(num);
        }
    } else if (choice == 2) {
        int count, minVal, maxVal;
        cout << "Jumlah elemen: ";
        cin >> count;
        cout << "Nilai minimum: ";
        cin >> minVal;
        cout << "Nilai maksimum: ";
        cin >> maxVal;

        for (int i = 0; i < count; ++i) {
            arr.push_back(minVal + rand() % (maxVal - minVal + 1));
        }
    } else {
        arr = {4, 1, 13, 7, 0, 2, 8, 11, 3};
    }

    if (arr.empty()) {
        cout << "Deret kosong! Program dihentikan.\n";
        return 0;
    }

    char modeChar;
    cout << "Gunakan aturan Strictly Increasing (<) atau Non-Decreasing (<=)? (s/n, default s): ";
    cin >> modeChar;
    bool strictMode = (modeChar != 'n' && modeChar != 'N');

    LISResult res = solveLIS(arr, strictMode);

    cout << "\n----------------------- HASIL AKHIR ----------------------\n";
    cout << "Deret Input      : ";
    printArray(arr);
    cout << "Mode             : " << (strictMode ? "Strictly Increasing (<)" : "Non-Decreasing (<=)") << "\n";
    cout << "Panjang LIS      : " << res.maxLength << "\n";
    cout << "Subsequence (LIS): ";
    printArray(res.sequence);
    cout << "==========================================================\n";

    return 0;
}