from collections import deque
dr = [0, -1, 1, 0, 0]
dc = [0, 0, 0, -1, 1]
N, r, c, d = map(int, input().split())

# 1. 맵 저장
ocean = [list(map(int, input().split())) for _ in range(N)]

# 2. 현재 위치 좌표 다시 저장
r -= 1
c -= 1

# 3. 방향 우선순위 저장
priority_d = {
    1 : (1,3,4,2),
    2 : (2,4,3,1),
    3 : (3,2,1,4),
    4 : (4,1,2,3),
}

def bfs(r, c):
    dist = [[-1]*N for _ in range(N)]
    dist[r][c] = 0
    q = deque()
    q.append((r,c))

    while q:
        cur_r, cur_c = q.popleft()

        for nd in range(1,5):
            nr = cur_r + dr[nd]
            nc = cur_c + dc[nd]
            if not(0<=nr<N and 0<=nc<N):
                continue
            if not ocean[nr][nc] and dist[nr][nc] == -1:
                dist[nr][nc] = dist[cur_r][cur_c]+1
                q.append((nr,nc))

    return dist

sea_cnt = 0
for i in range(N):
    for j in range(N):
        if ocean[i][j] == 0:
            sea_cnt += 1
# 반복 시작 (인접탐험, 가까운 바다 이동)
visited = [[0]*N for _ in range(N)]
visited[r][c] = 1 # 시작 좌표 방문 표시
answer = [(r+1,c+1)] # 시작 좌표 출력 리스트에 넣기

# 바다 탐색해야하니까. 바다 길이만큼 반복
while len(answer) < sea_cnt:
    # 1. 현재 위치에서 우선순위대로 한칸 이동
    for nd in priority_d[d]:
        nr = r + dr[nd]
        nc = c + dc[nd]
        if not(0<=nr<N and 0<=nc<N):
            continue
        if not ocean[nr][nc] and not visited[nr][nc]:
            r = nr
            c = nc
            d = nd
            break
    # 2. 가장 가까운 바다로 이동 (방문 가능한 바다 없다면..)
    else:
        dist = bfs(r,c)
        target = None
        for i in range(N):
            for j in range(N):
                # 거리 측정 x or 방문했으면
                if dist[i][j] >= 0 and not visited[i][j]: 
                    candidate = (dist[i][j], i, j)
                    if target is None or candidate < target:
                        target = candidate

        if target is None:
            break

        distance, target_r, target_c = target
        dist = bfs(target_r, target_c)

        while (r, c) != (target_r, target_c):
            for nd in (3,2,4,1):
                nr = r + dr[nd]
                nc = c + dc[nd]

                if not(0<=nr<N and 0<=nc<N):
                    continue
                if not ocean[nr][nc] and dist[nr][nc] == dist[r][c] -1:
                    r, c, d = nr, nc, nd
                    break

    visited[r][c] = 1
    answer.append((r+1, c+1))

for r, c in answer:
    print(r, c)






