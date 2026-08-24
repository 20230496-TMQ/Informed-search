import math
import random
import time
import heapq
import matplotlib.pyplot as plt

def generate_graph(num_nodes=1000, k_neighbors=15):
    """
    Sinh đồ thị ngẫu nhiên trên mặt phẳng 2D.
    Mỗi đỉnh sẽ được nối với k_neighbors đỉnh gần nhất để đảm bảo tính liên thông.
    """
    nodes = {i: (random.uniform(0, 1000), random.uniform(0, 1000)) for i in range(num_nodes)}
    goal = num_nodes - 1
    
    # Tính khoảng cách Euclid giữa 2 đỉnh
    def dist(u, v):
        return math.hypot(nodes[u][0] - nodes[v][0], nodes[u][1] - nodes[v][1])
    
    graph = {i: {} for i in range(num_nodes)}
    for i in range(num_nodes):
        distances = [(dist(i, j), j) for j in range(num_nodes) if i != j]
        distances.sort()
        for d, j in distances[:k_neighbors]:
            graph[i][j] = d
            graph[j][i] = d  # Đồ thị vô hướng
            
    # Heuristic h(n): khoảng cách đường chim bay từ đỉnh n đến đích
    h = {i: dist(i, goal) for i in range(num_nodes)}
    
    return graph, h

def search_algorithm(graph, h, start, goal, algo_type="A*"):
    """
    Thuật toán tìm kiếm tổng quát trên đồ thị có trọng số.
    Lưu ý về đánh số đỉnh: đề bài quy ước đỉnh 1..n,
    trong khi code Python đánh số 0..n-1.
        - "đỉnh 1" trong đề   ↔   start = 0   trong code
        - "đỉnh n" trong đề   ↔   goal = n-1  trong code
    """
    open_set = []
    heapq.heappush(open_set, (0, start))

    g_score = {i: float('inf') for i in graph}
    g_score[start] = 0
    visited = set()

    max_queue_size = 0
    start_time = time.perf_counter()

    while open_set:
        max_queue_size = max(max_queue_size, len(open_set))
        current_f, current = heapq.heappop(open_set)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            break

        for neighbor, weight in graph[current].items():
            if neighbor in visited:
                continue

            tentative_g_score = g_score[current] + weight

            # Chỉ cập nhật nếu tìm được đường đi chi phí thấp hơn
            if tentative_g_score < g_score[neighbor]:
                g_score[neighbor] = tentative_g_score

                if algo_type == "BestFS":
                    # BestFS ở đây thực chất là Uniform-Cost Search (UCS):
                    # không dùng heuristic, mở rộng theo chi phí g tăng dần.
                    f_score = tentative_g_score               # f = g
                elif algo_type == "GBFS":
                    # Greedy Best-First Search: chỉ dựa vào heuristic h.
                    f_score = h[neighbor]                     # f = h
                else:
                    # A*: kết hợp chi phí thực tế g và heuristic h.
                    f_score = tentative_g_score + h[neighbor] # f = g + h

                heapq.heappush(open_set, (f_score, neighbor))

    end_time = time.perf_counter()
    exec_time_ms = (end_time - start_time) * 1000

    return exec_time_ms, max_queue_size

def run_experiment(num_runs=10, num_nodes=1000):
    results = {
        "BestFS": {"time": [], "space": []},
        "GBFS": {"time": [], "space": []},
        "A*": {"time": [], "space": []}
    }

    print(f"Bắt đầu chạy thực nghiệm {num_runs} lần trên đồ thị {num_nodes} đỉnh...")
    for i in range(num_runs):
        graph, h = generate_graph(num_nodes=num_nodes, k_neighbors=15)
        start, goal = 0, num_nodes - 1

        for algo in ["BestFS", "GBFS", "A*"]:
            t, space = search_algorithm(graph, h, start, goal, algo)
            results[algo]["time"].append(t)
            results[algo]["space"].append(space)

    # ---- Phần kết luận (yêu cầu 3c) ----
    # In bảng trung bình thời gian / bộ nhớ của mỗi thuật toán qua num_runs lần chạy.
    print("\n" + "=" * 70)
    print(f"KẾT QUẢ TRUNG BÌNH SAU {num_runs} LẦN CHẠY TRÊN ĐỒ THỊ {num_nodes} ĐỈNH")
    print("=" * 70)
    print(f"{'Thuật toán':<10} | {'Thời gian TB (ms)':<20} | {'Bộ nhớ TB (đỉnh)':<20}")
    print("-" * 70)
    summary = {}
    for algo in results:
        avg_t = sum(results[algo]["time"]) / num_runs
        avg_s = sum(results[algo]["space"]) / num_runs
        summary[algo] = {"avg_time": avg_t, "avg_space": avg_s}
        print(f"{algo:<10} | {avg_t:<20.4f} | {avg_s:<20.2f}")
    print("=" * 70)

    fastest = min(summary, key=lambda k: summary[k]["avg_time"])
    smallest = min(summary, key=lambda k: summary[k]["avg_space"])
    print(f"=> Nhanh nhất (thời gian): {fastest}")
    print(f"=> Tiết kiệm bộ nhớ nhất:  {smallest}")
    print("=" * 70 + "\n")

    # Vẽ biểu đồ
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    runs = range(1, num_runs + 1)

    for algo in results:
        ax1.plot(runs, results[algo]["time"], marker='o', label=algo)
        ax2.plot(runs, results[algo]["space"], marker='o', label=algo)

    ax1.set_title("Độ phức tạp Thời gian (Time Complexity)")
    ax1.set_xlabel("Lần chạy đồ thị")
    ax1.set_ylabel("Thời gian (ms)")
    ax1.legend()
    ax1.grid(True)

    ax2.set_title("Độ phức tạp Không gian (Max Queue Size)")
    ax2.set_xlabel("Lần chạy đồ thị")
    ax2.set_ylabel("Số lượng đỉnh lưu trữ tối đa")
    ax2.legend()
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig("bieu_do_thuc_nghiem.png", dpi=150)
    print("Đã lưu biểu đồ vào 'bieu_do_thuc_nghiem.png'.")
    plt.show()

if __name__ == "__main__":
    run_experiment(10, 1000)