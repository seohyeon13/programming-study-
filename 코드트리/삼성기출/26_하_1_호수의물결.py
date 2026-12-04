'''
1. T : 테스트케이스
2 n, m, k : 행, 열, 투석기의 수 

3. k줄에 걸쳐 투석기의 정보가 번호 순서대로 주어짐
4. i번째 줄
- i번 투석기가 놓인 열 ci, 발사시작 시각 (si), 발사 간격(di)
  돌의 무게 (ai), 날아가는 거리 (hi), 돌의 수(pi)


구하는 것 : 매 턴의 점수

'''
# from collections import deque

# T  = int(input()) # 테스트케이스 개수

# for tc in range(1, T+1):
#     n, m, k = map(int, input().split())
#     land = [[0]*m for _ in range(n)] # 맵 크기
#     landings = [[] for _ in range(51)] # 각 턴별 낙하 기록
#     last_landing = 0 # 마지막 낙하 턴

#     # 각 돌의 도착 지점이 어딘지 확인
#     for _ in range(k):
#         # 놓인 열, 발사 시작 시각, 발사 간격, 돌의 무게, 날라가는 거리, 돌의 수
#         ci, si, di, ai, hi, pi = map(int, input().split())

#         landing_r = n-hi
#         landing_c = ci

#         for i in range(pi): # 각 돌마다 몇 턴째에 떨어지는 계산
#             start_turn = si + i * di
#             landing_turn = start_turn + hi - 1
#             last_landing = max(last_landing, landing_turn)
#             if landing_turn <= 50:
#                 landings[landing_turn].append((landing_r, landing_c, ai))

#     scores = []
#     for turn in range(1, min(50, last_landing)+1):
#         wave = [[0]*m for _ in range(n)]

#         for landing_r, landing_c, weight in landings[turn]:
#             for r in range(n):
#                 for c in range(m):
#                     distance = abs(r-landing_r) + abs(c-landing_c)
#                     strength = max(0, 3*weight - 5 *distance)
#                     wave[r][c] += strength

#         score = 0

#         for r in range(n):
#             for c in range(m):
#                 score += max(0, wave[r][c]-land[r][c])

#         scores.append(score)

#         settled = [[0]*m for _ in range(n)]

#         for r in range(n):
#             for c in range(m):
#                 if land[r][c] == 0:
#                     continue

#                 muddy_neighbors = 0
#                 for dr, dc in [(-1,0), (1, 0), (0, -1), (0, 1)]:
#                     nr, nc = r + dr, c + dc

#                     if 0<= nr < n and 0<=nc<m:
#                         if land[nr][nc] > 0:
#                             muddy_neighbors += 1

#                 if muddy_neighbors == 4:
#                     decrease = 1
#                 else:
#                     decrease = 2

#                 settled[r][c] = max(0, land[r][c] - decrease)

#                 land = [[0]*m for _ in range(n)]

#                 for r in range(n):
#                     for c in range(1,m):
#                         land[r][c-1] = settled[r][c]

                

    
from collections import deque

directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

T = int(input())

for tc in range(1, T + 1):
    n, m, k = map(int, input().split())

    land = [[0] * m for _ in range(n)]  # 칸별 혼탁도
    landings = [[] for _ in range(51)]  # 턴별 낙하 기록
    last_landing = 0

    # 1. 돌마다 어디에, 몇 턴에 떨어지는지 기록
    for _ in range(k):
        ci, si, di, ai, hi, pi = map(int, input().split())

        landing_r = n - hi
        landing_c = ci

        for i in range(pi):
            start_turn = si + i * di
            landing_turn = start_turn + hi - 1
            last_landing = max(last_landing, landing_turn)

            if landing_turn <= 50:
                landings[landing_turn].append((landing_r, landing_c, ai))

    scores = []

    for turn in range(1, min(50, last_landing) + 1):
        # 2. 이번 턴에 떨어진 돌들의 물결 합산
        wave = [[0] * m for _ in range(n)]

        for landing_r, landing_c, weight in landings[turn]:
            for r in range(n):
                for c in range(m):
                    distance = abs(r - landing_r) + abs(c - landing_c)
                    strength = max(0, 3 * weight - 5 * distance)
                    wave[r][c] += strength

        # 3. 기존 혼탁도로 이번 턴 점수 계산
        score = 0

        for r in range(n):
            for c in range(m):
                score += max(0, wave[r][c] - land[r][c])

        scores.append(score)

        # 4. 기존 흙탕물 가라앉히기
        settled = [[0] * m for _ in range(n)]

        for r in range(n):
            for c in range(m):
                if land[r][c] == 0:
                    continue

                muddy_neighbors = 0

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < n and 0 <= nc < m:
                        if land[nr][nc] > 0:
                            muddy_neighbors += 1

                if muddy_neighbors == 4:
                    decrease = 1
                else:
                    decrease = 2

                settled[r][c] = max(0, land[r][c] - decrease)

        # 5. 가라앉기가 모두 끝난 뒤 왼쪽으로 한 칸 이동
        land = [[0] * m for _ in range(n)]

        for r in range(n):
            for c in range(1, m):
                land[r][c - 1] = settled[r][c]

        # 6. 이번 물결을 BFS로 묶어서 새 흙탕물 더하기
        visited = [[False] * m for _ in range(n)]

        for r in range(n):
            for c in range(m):
                if wave[r][c] == 0 or visited[r][c]:
                    continue

                q = deque([(r, c)])
                visited[r][c] = True
                cells = []
                total = 0

                while q:
                    cr, cc = q.popleft()
                    cells.append((cr, cc))
                    total += wave[cr][cc]

                    for dr, dc in directions:
                        nr, nc = cr + dr, cc + dc

                        if not (0 <= nr < n and 0 <= nc < m):
                            continue
                        if visited[nr][nc] or wave[nr][nc] == 0:
                            continue

                        visited[nr][nc] = True
                        q.append((nr, nc))

                average = total // len(cells)

                for cr, cc in cells:
                    land[cr][cc] += average

    print(f"#{tc}", *scores)
    



    


