// 링크 : https://acmicpc.net/problem/20501
#include <cstdio>
#include <vector>
#include <bitset>

using namespace std;

int main(){
    int n;
    scanf("%d",&n);

    static char buffer[2001];
    vector< bitset<2000> > B(n);
    for(int i = 0; i < n; i++){
        scanf("%2000s", buffer);
        // vector로 이런 식으로도 가능하군요. 제가 아직 C++ 숙련도가 부족한가 봅니다.
        B[i] = bitset<2000>(buffer);
    }

    int q;  scanf("%d",&q);
    while(q--){
        int a, b;
        scanf("%d%d",&a,&b);

        // bits1과 bits2의 AND 결과에서 1의 개수 세기
        auto common = B[a-1] & B[b-1];
        printf("%zu\n", common.count());
    }
    return 0;
}