# 링크: https://acmicpc.net/problem/5525
import sys

input = sys.stdin.readline

# KMP 알고리즘 및 LPS 배열 알고리즘을 제대로 이해하기 위해 일부러 자세한 주석을 추가했습니다.

def cal_LPS_array(pattern):
    # LPS 배열 계산 함수
    lps = [0] * len(pattern)  # LPS 배열 초기화
    length = 0  # 현재 접두사와 접미사의 길이를 저장하는 변수
    i = 1  # 인덱스 i는 패턴의 두 번째 문자부터 시작

    while i < len(pattern):
        # 현재 문자가 접두사와 일치할 경우
        if pattern[i] == pattern[length]:
            length += 1  # 길이를 증가시킨다.
            lps[i] = length  # LPS 배열에 현재 길이 저장
            i += 1  # 다음 문자로 이동
        else:
            # 일치하지 않을 경우
            if length != 0:
                # 이전 접두사를 참조하여 길이를 줄인다.
                length = lps[length - 1]
            else:
                lps[i] = 0  # 일치하지 않으므로 0 저장
                i += 1  # 다음 문자로 이동

    return lps  # LPS 배열 반환

def kmp_search(text, pattern):
    # KMP 알고리즘을 사용한 문자열 검색 함수
    lps = cal_LPS_array(pattern)  # 1. 패턴에 대한 LPS 배열을 계산한다.
    text_index = 0  # 텍스트의 인덱스를 0으로 초기화
    pattern_index = 0  # 패턴의 인덱스를 0으로 초기화
    count = 0  # 패턴 발견 수를 세기 위한 카운트 초기화

    while text_index < len(text):  # 텍스트의 끝까지 반복
        # 현재 문자가 패턴의 현재 문자와 일치할 경우
        if pattern[pattern_index] == text[text_index]:
            text_index += 1  # 텍스트 인덱스 증가
            pattern_index += 1  # 패턴 인덱스 증가

        # 패턴의 마지막 문자에 도달했을 때
        if pattern_index == len(pattern):
            count += 1  # 2. 패턴을 발견했을 때 count를 증가시킨다.
            pattern_index = lps[pattern_index - 1]  # 패턴의 다음 시작 위치를 lps 배열을 통해 정한다.
        elif text_index < len(text) and pattern[pattern_index] != text[text_index]:
            # 불일치 발생 시
            if pattern_index != 0:
                # 앞의 일치하는 길이를 사용하여 패턴 인덱스 조정
                pattern_index = lps[pattern_index - 1]
            else:
                # 패턴 인덱스가 0일 경우 텍스트 인덱스를 증가
                text_index += 1

    return count  # 최종적으로 발견된 패턴의 개수를 반환한다.

n = int(input().strip())  # 1. 첫 번째 줄에서 n을 입력받는다.
m = int(input().strip())  # 2. 두 번째 줄에서 m을 입력받는다.
input_string = input().strip()[:m]  # 3. 세 번째 줄에서 입력 문자열을 읽고, m개 문자만 남긴다.

# Target string 생성 (IO가 n 번 반복되므로 "IO"가 n+1번 나타나야 한다)
target = "I" + "OI" * n  # 4. 타겟 문자열 생성: "I" 다음에 "OI"를 n번 붙인다.
count = kmp_search(input_string, target)  # 5. KMP 알고리즘을 호출하여 패턴을 검색

print(count)  # 6. 결과 출력