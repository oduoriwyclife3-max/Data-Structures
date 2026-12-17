
#include <iostream>
#include <queue>
#include <vector>

using namespace std;

class Graph {
private:
    int numVertices;
    vector<vector<int>> adj;

    void dfsHelper(int u, vector<bool>& visited) const {
        visited[u] = true;
        cout << u << ' ';

        for (int v : adj[u]) {
            if (!visited[v]) {
                dfsHelper(v, visited);
            }
        }
    }

public:
    explicit Graph(int vertices) : numVertices(vertices), adj(vertices) {}

    void addEdge(int u, int v) {
        adj[u].push_back(v);
        adj[v].push_back(u);
    }

    void bfs(int start) const {
        vector<bool> visited(numVertices, false);
        queue<int> q;

        visited[start] = true;
        q.push(start);

        cout << "BFS starting from vertex " << start << ": ";
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            cout << u << ' ';

            for (int v : adj[u]) {
                if (!visited[v]) {
                    visited[v] = true;
                    q.push(v);
                }
            }
        }
        cout << '\n';
    }

    void dfs(int start) const {
        vector<bool> visited(numVertices, false);
        cout << "DFS starting from vertex " << start << ": ";
        dfsHelper(start, visited);
        cout << '\n';
    }
};

int main() {
    /*
          0
         / \
        1   2
       / \   \
      3   4   5
    */
    Graph g(6);
    g.addEdge(0, 1);
    g.addEdge(0, 2);
    g.addEdge(1, 3);
    g.addEdge(1, 4);
    g.addEdge(2, 5);

    g.bfs(0);
    g.dfs(0);

    return 0;
}
