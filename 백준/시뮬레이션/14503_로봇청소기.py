# 방향 (상, 우, 하, 좌)
dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]


def clean(cur_r, cur_c, cur_d):
    global cnt
    while True:
        if room[cur_r][cur_c] == 0:
            cnt+= 1
            room[cur_r][cur_c] = 2 # 청소 끝
        clean_around = False # 주변 4칸 청소 유무 확인
        for d in range(4):
            nr = cur_r + dr[d]
            nc = cur_c + dc[d]

            if room[nr][nc] == 0 and 0<=nr<N and 0<=nc<M:
                clean_around = True
                break

        if not clean_around:
            back_d = (cur_d+2)%4
            back_r = cur_r + dr[back_d]
            back_c = cur_c + dc[back_d]

            if not( 0<= back_r<N and 0<=back_c<M):
                return
            if room[back_r][back_c] == 1:
                return

            cur_r, cur_c = back_r, back_c
            continue

        # 반시계 방향 회전
        cur_d = (cur_d+3)%4

        nr = cur_r + dr[cur_d]
        nc = cur_c + dc[cur_d]

        if 0<= nr < N and 0<= nc<M and room[nr][nc] == 0:
            cur_r, cur_c = nr, nc

# N : 행, M : 열
N, M = map(int, input().split())

cnt = 0
# 현재 로봇청소기가 바라보는 방향 
r, c, d = map(int, input().split())

room = [list(map(int, input().split())) for _ in range(N)]

clean(r,c,d)

print(cnt)