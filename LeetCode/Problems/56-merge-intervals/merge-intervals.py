class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()  # 시작점 기준 오름차순 정렬
        answer = []

        for i in range(len(intervals) - 1):
            cur = intervals[i]
            nxt = intervals[i + 1]

            # 연결되어 있다면, 시작점을 더 작은 값, 종료점을 더 큰 값으로 갱신하고
            # 연결이 끊길 때 answer에 추가한다.
            if nxt[0] <= cur[1]:
                nxt[0] = cur[0]
                nxt[1] = max(cur[1], nxt[1])
            else:
                answer.append(cur)
        
        answer.append(intervals[-1])

        return answer
