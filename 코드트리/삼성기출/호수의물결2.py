from collections import deque

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

T = int(input())

for tc in range(1, T+1):
    # 행, 열, 투석기의 수
    n, m, k = map(int, input().split())
    last_turn = 0 # 돌이 떨어지는 가장 나중 턴
    turns = [[] for _ in range(51)]  # 턴은 1부터 ~ 50까지
    soil = [[0]*m for _ in range(n)] # 혼탁도 저장

    for _ in range(k):
        # 열, 발사 시각, 발사 간격, 무게, 거리, 돌 개수
        ci, si, di, ai, hi, pi = map(int, input().split())

        landing_r = n - hi
        landing_c = ci

        for i in range(pi):
            starting_turn = si + di*i
            landing_turn = starting_turn + hi -1

            last_turn = max(last_turn, landing_turn)

<<<<<<< HEAD
            if last_turn <= 50:
=======
            if landing_turn <= 50:
>>>>>>> 12f4ac7f0038bbd20965214c33356a5f2651719f
                turns[landing_turn].append((landing_r, landing_c, ai))

    scores = []

    for turn in range(1, min(50, last_turn)+1):
        wave = [[0]*m for _ in range(n)] # 물결 세기 저장

        for landing_r, landing_c, weight in turns[turn]:
            for r in range(n):
                for c in range(m):
<<<<<<< HEAD
                    distance = abs(c-landing_r) + abs(r-landing_c)
=======
                    distance = abs(r-landing_r) + abs(c-landing_c)
>>>>>>> 12f4ac7f0038bbd20965214c33356a5f2651719f
                    wave_strength = max(0, 3*weight - 5*distance)
                    wave[r][c] += wave_strength

        # 3. 점수 계산
        score = 0
        # max(0, 물결 세기 - 혼탁도) 
        for r in range(n):
            for c in range(m):
<<<<<<< HEAD
                score += max(0, wave[r][c]+soil[r][c])
=======
                score += max(0, wave[r][c]-soil[r][c])
>>>>>>> 12f4ac7f0038bbd20965214c33356a5f2651719f

        scores.append(score)

        down_soil = [[0]*m for _ in range(n)]

        for r in range(n):
            for c in range(m):
                if soil[r][c] == 0:
                    continue

                # 만약 혼탁도 있다면
                muddy = 0

                for d in range(4):
                    nr = r + dx[d]
                    nc = c + dy[d]

                    if 0<=nr<n and 0<=nc<m:
<<<<<<< HEAD
                        if soil[r][c]:
=======
                        if soil[nr][nc] > 0:
>>>>>>> 12f4ac7f0038bbd20965214c33356a5f2651719f
                            muddy += 1

                if muddy == 4:
                    down_soil[r][c] = max(0, soil[r][c]-1)
                else:
                    down_soil[r][c] = max(0, soil[r][c]-2)

        soil = [[0]*m for _ in range(n)]

        for r in range(n):
            for c in range(1, m):
                soil[r][c-1] = down_soil[r][c]

        visited = [[0]*m for _ in range(n)]

        for r in range(n):
            for c in range(m):
                if wave[r][c] == 0 or visited[r][c]:
                    continue

                q = deque()
                q.append((r,c))
                visited[r][c] = 1
                cells = []
                total = 0

                while q:
                    cur_r, cur_c = q.popleft()
                    cells.append((cur_r, cur_c))
                    total += wave[cur_r][cur_c]

                    for d in range(4):
                        nr = cur_r + dx[d]
                        nc = cur_c + dy[d]

                        if 0>nr or n<=nr or 0>nc or m<=nc:
                            continue
                        if visited[nr][nc] or wave[nr][nc] == 0:
                            continue

                        visited[nr][nc] = 1
                        q.append((nr, nc))

                avg = total // len(cells)

                for cur_r, cur_c in cells:
                    soil[cur_r][cur_c] += avg
        
    print(f'#{tc}', *scores)