from collections import deque

dr = [-1, 1, 0, 0] # 상하좌우
dc = [0, 0, -1, 1]

# 입력
# N : 좌표, K : 청소기 갯수, L : 테스트 횟수
N, K, L = map(int, input().split())

grid = [list(map(int, input().split())) for _ in range(N)]

cleaner_pos = [list(map(int, input().split())) for _ in range(K)]

# 청소기 이동 확인용
move = [[0]*N for _ in range(N)]

for i in range(K):
    r, c = cleaner_pos[i]
    move[r][c] = -(i) # 초기 청소기 위치 저장

def check_dist(robot_r, robot_c):
    dist = [[-1]*N for _ in range(N)]
    visited = [[0]*N for _ in range(N)]

    q = deque()
    q.append((robot_r, robot_c))
    visited[robot_r][robot_c] = 1
    dist[robot_r][robot_c] = 0
    best = None

    while q:
        r, c = q.popleft()
        distance = dist[r][c]

        if best != None and distance > best[0]:
            break

        if grid[r][c] > 0:
            candidate = (distance, r, c)
            if (best == None) or candidate < best:
                best = candidate
        
        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            if not (0<=nr<N and 0<=nc<N):
                continue
            if grid[nr][nc] == -1 or move[nr][nc] <0:
                continue
            if dist[nr][nc] != -1:
                continue

            dist[nr][nc] = distance + 1
            q.append((nr, nc))

    if best is None:
        return None

    dis, target_r, target_c = best 
    return target_r, target_c



for _ in range(L): # L번만큼 반복
    # 1. 이동
    # 로봇별로 각각 이동
    for i in range(K):
        robot_r, robot_c = cleaner_pos[i]
        nr, nc = check_dist(robot_r, robot_c)
