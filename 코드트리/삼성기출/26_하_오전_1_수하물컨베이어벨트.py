dr = [1, 0, -1, 0] # 하, 좌, 상, 우
dc = [0, -1, 0, 1] 

N = int(input())

# 컨베이어 벨트 이동 번호
arr = [list(map(int, input().split())) for _ in range(N)]

B = int(input())

turns = [[] for _ in range(201)] # 턴수 별 수하물 정보 저장
max_turn = 0

for b in range(B):
    ti, ri, ci, wi = map(int, input().split())
    turns[ti].append((b+1, ri-1, ci-1, wi)) # 수하물 번호, 행, 열, 무게
    max_turn = max(max_turn, ti)

belt = [[0]*N for _ in range(N)] # 수하물 놓는 위치 저장
load_cnt = 0 # 처리한 수하물 갯수

waiting = []
for turn in range(1, min(200, max_turn)+1): # 턴 반복 1부터 ~ 
    # 1. 수하물 이동
    for r in range(N):
        for c in range(N):
            if belt[r][c] == 0:
                continue
            d = arr[r][c]-1
            nr = r + dr[d]
            nc = c + dc[d]

            if 0>nr or N<=nr or 0>nc or N<=nc:
                continue
            if arr[nr][nc] == 9:
                load_cnt += 1

    # 2. 적재 및 파손
    # 3. 수하물 투입
    if turn <= max_turn: # 현재 턴이 마지막에 올릴 턴보다 작으면
        waiting.append((turns[turn])) # 일단 후보에 등록 (가능하니까)

    # 대기 상태에 있는 수하물 정보 빼오기
    for id, r, c, w in waiting:
        if belt[r][c] == 0:
            belt[r][c] = (id, w) 
        else:
            waiting.append(())




                





