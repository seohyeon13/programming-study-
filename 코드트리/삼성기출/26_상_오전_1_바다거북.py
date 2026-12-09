from collections import deque
# 이동 정보
dr = [0, 1, 0, -1] # 우 하 좌 상
dc = [1, 0, -1, 0]

# 입력
# N : 맵 크기, M : 바다거북 수, K : 화산 수
N, M, K = map(int, input().split())

# sea : 맵 
sea = [list(map(int, input().split())) for _ in range(N)]

# 거북이 정보
turtles = [list(map(int, input().split())) for _ in range(M)]

# 화산 정보
volcano = [list(map(int, input().split())) for _ in range(K)]

# 목표지점
goal = (N-1, N-1)

# 최종 출력 : 각 바다거북이 도착한 턴 수 
answer = [0]*M

# 거북이 이동 표시
move = [[0]*N for _ in range(N)]
# 방문 배열
visited = [[0]*N for _ in range(N)]

# 2. 압력
pressure = [0]*K

volcano_pos = [[-1]*N for _ in range(N)]
for i in range(K):
    vol_r, vol_c, P = volcano[i]
    volcano_pos[vol_r][vol_c] = i

def find_next(turtle_r, turtle_c):
    dist = [[-1]*N for _ in range(N)] # 거리 배열
    goal_r, goal_c = goal
    dist[goal_r][goal_c] = 0 # 목표지점은 거리 0 
    q = deque()
    q.append((goal_r, goal_c))

    while q:
        r, c = q.popleft()

        for d in range(4):
            nr = r + dr[d]
            nc = c + dc[d]

            if not(0<=nr<N and 0<=nc<N):
                continue
            if sea[nr][nc] == 1 or move[nr][nc] != 0:# 산호초이거나, 이동할 수 없으면
                continue
            if dist[nr][nc] != -1: # 이미 기록했을 경우
                continue

            dist[nr][nc] = dist[r][c] + 1
            q.append((nr,nc))

    next_step = None
    best_dist = N*N

    for d in range(4):
        nr = turtle_r + dr[d]
        nc = turtle_c + dc[d]

        if not(0<=nr<N and 0<=nc<N):
            continue

        # 거리 같으면 우선순위가 높은 방향 유지
        if 0<=dist[nr][nc] < best_dist:
            best_dist = dist[nr][nc]
            next_step = (nr,nc)

    return next_step

for i in range(M):
    r, c = turtles[i]
    move[r][c] = -(i+1)

for turn in range(1, 101): # 최대 100번
    # 1. 이동
    for i in range(M): # 바다 거북 1번부터 빼오기
        if turtles[i] is None: # 도착햇거나 화석이 된 거북이 ㅜㅜ
            continue
        turtle_r, turtle_c = turtles[i]
        next_step = find_next(turtle_r, turtle_c)

        if next_step == None:
            continue
        nr, nc = next_step
        move[turtle_r][turtle_c] = 0

        if next_step == goal: # 목적지면
            answer[i] = turn
            turtles[i] = None
        else:
            move[nr][nc] = -(i+1)
            turtles[i][0]= nr
            turtles[i][1] = nc

    for i in range(K):
        pressure[i] += 10

    # 3. 화산 분출 , 연쇄 반응
    hot = [[0]*N for _ in range(N)] # 열기 전파 확인용
    activate = [0]*K # 화산 활동 유무 확인용
    # now_activate = -1 # 현재 활동중인 화산 
    q = deque()

        # 연쇄 반응
    for i in range(K):
        vol_r, vol_c, P = volcano[i]

        if pressure[i] >= P:
            activate[i] = 1
            q.append(i)
        # if activate[i] == 0: # 아직 분출하지 않았으면
        #     if pressure[i] + hot[vol_r][vol_c] >= P:
        #         activate[i] = 1
        #         now_activate = i # 현재 활동중인 화산 
    while q:
        i = q.popleft()
        vol_r, vol_c, P = volcano[i]
         # 화산이 위치한 칸에 P만큼 열기 발생
        hot[vol_r][vol_c] += P
        # hot_val = hot[cur_r][cur_r]
        # 열기 이동
        for d in range(4):
            nr = vol_r + dr[d]
            nc = vol_c + dc[d]
            hot_val = P // 2

            while hot_val > 0 and 0<=nr<N and 0<=nc<N:
                if sea[nr][nc] == 1:
                    break
                hot[nr][nc] += hot_val

                other_vol = volcano_pos[nr][nc]

                if other_vol != -1 and not activate[other_vol]:
                    other_P = volcano[other_vol][2]

                    if pressure[other_vol] + hot[nr][nc] >= other_P:
                        activate[other_vol] = 1
                        q.append(other_vol)
                nr += dr[d]
                nc += dc[d]
                hot_val //= 2

    # 화석화
    for i in range(M):
        if turtles[i] == None:
            continue

        r, c = turtles[i]
        if hot[r][c] >= 20:
            move[r][c] = 1
            turtles[i] = None

    for i in range(K):
        if activate[i]:
            pressure[i] = 0

for ans in answer:
    if ans == 0:
        print(-1)
    else:
        print(ans)
    


            
        
            





    