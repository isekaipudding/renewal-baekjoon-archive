# 링크: https://acmicpc.net/problem/20665
import sys

input = sys.stdin.readline

def hhmm_to_min(hhmm:str) -> int:
    """HHMM 형태 문자열을 09:00 기준 분 단위 정수로 변환한다.
    예: '0900' -> 0, '0910' -> 10, '2100' -> 720
    """
    h = int(hhmm[:2])
    m = int(hhmm[2:])
    return (h * 60 + m) - (9 * 60) # 09:00을 0으로 맞춘다


N, T, P = map(int, input().split())

# 각 예약자에 대해 정보 저장
starts:list = []
ends:list = []
durs:list = []      # end - start
for _ in range(T):
    # 여기서 바로 정수로 입력했기 때문에 반례가 발생합니다.
    # 그러므로 정수로 입력한 다음 함수를 통해 정수로 변환합니다.
    s_str, e_str = map(str, input().split())
    s_min = hhmm_to_min(s_str)
    e_min = hhmm_to_min(e_str)
    # 예약 시간이 0분(시작=끝)일 수도 있다고 문제 조건상 완전히 금지하진 않았지만
    # 그런 경우는 좌석 점유 시간이 실질적으로 0이라 결과에 영향이 없습니다.
    starts.append(s_min)
    ends.append(e_min)
    durs.append(e_min - s_min)

# 시간별 이벤트(입실/퇴실) 목록 만들기
arrivals:set = {}   # time -> [index, ...] 입실자 인덱스 리스트
departures:set = {} # time -> [index, ...] 퇴실자 인덱스 리스트
times_set:set = {0, 720} # 09:00과 21:00은 항상 고려합니다

for i in range(T):
    s:int = starts[i]
    e:int = ends[i]
    if s < e:
        # 정상적으로 양수 시간 동안 앉는 사람만 이벤트에 반영
        arrivals.setdefault(s, []).append(i)
        departures.setdefault(e, []).append(i)
        times_set.add(s)
        times_set.add(e)
    else:
        # s == e 인 경우는 실제로 앉아 있는 시간이 0이므로
        # 시뮬레이션에 영향을 주지 않게 이벤트에 추가하지 않습니다.
        # (좌석 점유 구간이 존재하지 않음)
        pass

# 시뮬레이션 준비
times_sorted:list = sorted(times_set) # 이벤트 시각들을 정렬
occupied_seats:set = set()            # 현재 점유된 좌석 번호들
seat_of:list = [-1 for _ in range(T)] # 각 사람 i가 배정받은 좌석 번호
result:int = 0                        # 민규가 좌석 P를 쓸 수 있는 총 시간(분)

# 좌석 배정 규칙 (입실할 때 호출)
def assign_seat(person_index: int):
    """person_index 예약자를 현재 빈 좌석 중 규칙에 따라 배정하고 occupied_seats에 추가."""
    # 아무도 안 앉아 있으면 무조건 1번
    if not occupied_seats:
        seat:int = 1
        occupied_seats.add(seat)
        seat_of[person_index] = seat
        return

    best_dist:int = -1
    best_seat:int = 0
    # 비어 있는 좌석 후보를 다 본다
    for s in range(1, N + 1):
        if s in occupied_seats:
            continue
        # 이 좌석에서 가장 가까운 기존 사람까지 거리
        # (현재 앉은 좌석들의 번호와의 최소 거리)
        md = min(abs(s - occ) for occ in occupied_seats)
        # 거리 큰 것을 우선, 같으면 좌석 번호 작은 것을 우선
        if md > best_dist or (md == best_dist and s < best_seat):
            best_dist = md
            best_seat = s

    seat = best_seat
    occupied_seats.add(seat)
    seat_of[person_index] = seat


# 실제 시뮬레이션
# [아이디어]
# for 각 시간 t (마지막 시간은 제외):
#   (1) t에 퇴실하는 사람 먼저 처리 -> 좌석 비움
#   (2) t에 입실하는 사람 처리 -> 좌석 규칙대로 앉힘
#   (3) 현재 상태 기준으로 [t, 다음 시간) 동안 좌석 P가 비어 있으면 
#       그 길이만큼 result +=
#
# 주의 -> 같은 시각에 여러 명이 "같이" 입실한다면
#         '짧은 이용 시간(=durs[i])' 순으로 앉힌다.

for index_t in range(len(times_sorted) - 1):
    t = times_sorted[index_t]
    next_t = times_sorted[index_t + 1]

    # (1) 퇴실 처리 (이 시각부터 그 사람은 자리를 안 씀)
    if t in departures:
        for person_index in departures[t]:
            seat_num = seat_of[person_index]
            # 혹시라도 seat_num이 -1인 경우(0분 예약 등)는 무시
            if seat_num != -1 and seat_num in occupied_seats:
                occupied_seats.remove(seat_num)
                seat_of[person_index] = -1  # 정리

    # (2) 입실 처리
    if t in arrivals:
        # [같은 시각에 오는 사람들]
        # 이용 시간(퇴실-입실)이 짧은 순서로 배정해야 합니다.
        coming = arrivals[t]
        coming.sort(key=lambda index_person: (durs[index_person], index_person))
        for person_index in coming:
            assign_seat(person_index)

    # (3) 현재 시각 t부터 next_t 직전까지 좌석 P가 비어 있는지 확인
    if P not in occupied_seats:
        result += (next_t - t)

# 결과 출력
print(result)