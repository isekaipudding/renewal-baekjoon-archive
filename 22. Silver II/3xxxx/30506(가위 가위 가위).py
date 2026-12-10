# 링크: https://acmicpc.net/problem/30506
import sys

response = sys.stdin.readline

def request(message:str) -> None:
    sys.stdout.write(message + "\n")
    sys.stdout.flush()

K:int = int(response().rstrip())
machine_hand:list = []

for i in range(100):
    query:str = "2" * i + "0" + "2" * (99 - i)
    request(f"? {query}")

    k_prime:int = int(response().rstrip())
    diff:int = k_prime - K

    if diff == 0:
        machine_hand.append("0")
    elif diff == 1:
        machine_hand.append("2")
    else:
        machine_hand.append("5")

request(f"! {''.join(machine_hand)}")