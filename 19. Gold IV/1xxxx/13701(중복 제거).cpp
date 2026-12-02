// 링크: https://acmicpc.net/problem/13701
#include <iostream>
#include <vector>

using namespace std;

// bitset 기초 문제입니다.

vector<bool> bitset(1 << 25, false);

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    
    while(cin >> n) {
        if (!bitset[n]) {
            cout << n << ' ';
            bitset[n] = true;
        }
    }

    return 0;
}