class Solution(object):
    def findItinerary(self, tickets):

        adj = {}

        for src, dst in tickets:
            adj.setdefault(src, []).append(dst)

        # Reverse sorting so smallest destination is at the end
        for src in adj:
            adj[src].sort(reverse=True)

        res = []

        def dfs(src):
            while src in adj and adj[src]:
                dst = adj[src].pop()
                dfs(dst)

            res.append(src)

        dfs("JFK")

        return res[::-1]

