# Informed-search

So sánh ba thuật toán tìm kiếm có thông tin: **Best-First Search (BestFS)**, **Greedy Best-First Search (GBFS)** và **A\*** trên đồ thị ngẫu nhiên 2D.

## Cấu trúc đồ thị

- Mỗi đỉnh được nối với **k láng giềng gần nhất** (mặc định k = 15)
- Trọng số cạnh = **khoảng cách Euclid** giữa 2 đỉnh
- Đồ thị **vô hướng**, **liên thông**
- Heuristic **h(n)** = khoảng cách đường chim bay từ đỉnh n đến đích (luôn admissible)

## Thuật toán

| Thuật toán | Công thức f(n) | Tính tối ưu |
|------------|---------------|-------------|
| BestFS (UCS) | f(n) = g(n) | ✅ Tối ưu |
| GBFS | f(n) = h(n) | ❌ Không tối ưu |
| A* | f(n) = g(n) + h(n) | ✅ Tối ưu |

## Yêu cầu

```
Python 3.x
matplotlib
numpy (tùy chọn)
```

## Chạy chương trình

```bash
python Informed_search.py
```

Mặc định: chạy **10 lần** trên đồ thị **1000 đỉnh**.

### Tùy chỉnh

```python
# Thay đổi số lần chạy và số đỉnh trong hàm main:
run_experiment(num_runs=10, num_nodes=1000)
```

## Kết quả

- **Thời gian thực thi** (ms): đo bằng `time.perf_counter()`
- **Bộ nhớ** (đỉnh): kích thước tối đa của hàng đợi ưu tiên
- **Biểu đồ**: lưu tại `bieu_do_thuc_nghiem.png`

### Kết quả trung bình 10 lần chạy (1000 đỉnh, 15 láng giềng)

| Thuật toán | Thời gian TB (ms) | Bộ nhớ TB (đỉnh) |
|------------|-------------------|-------------------|
| BestFS | ~1.45 | ~170 |
| GBFS | ~0.13 | ~102 |
| A* | ~0.16 | ~167 |

**GBFS nhanh nhất**, **tiết kiệm bộ nhớ nhất**. A* đảm bảo đường đi tối ưu với chi phí thời gian gần GBFS.

## Tác giả

20230496 - Trần Mạnh Quân
20230182 - Trần Anh Quân
  
