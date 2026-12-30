# finfield-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) các
con số trong abstract [arXiv:2612.45490](https://arxiv.org/abs/2612.45490)
— *Learning Coordinate Systems in Finite-Field Neural Networks: Sample
Complexity, Representation and Arithmetic Limitations* (Athanasios
Angelakis; nộp 28/12/2026). Chỉ đọc abstract; không tái lập thí nghiệm
gốc. Mô hình đồ chơi ghi rõ là đồ chơi.

## Abstract công bố gì

- **Thiết lập**: tách ảnh hưởng chọn phép chiếu, khớp ngưỡng và gộp
  modular trên **6 task tổng hợp** trên trường nguyên tố. Quy trình xếp
  hạng độ lớn phép chiếu theo tương quan tuyệt đối với nhãn, khớp ngưỡng
  trên cùng ví dụ, nhúng classifier vào mạng hidden widths **(5,5,3)**.
  Với modular XOR và so sánh độ lớn, yêu cầu khôi phục cả hai hướng (tới
  dấu và thứ tự) và phân loại đúng mọi đầu vào. Lấy mẫu đều không hoàn
  lại, nhãn không nhiễu, cận khớp (matching bounds) cho quy trình với
  quy tắc hòa đã chỉ định.
- **Ngân sách nhãn** trường hợp xấu nhất ở độ tin cậy 1−δ có cấp
  min{q^d, d·log q + q·log(1/δ)} với q ≥ 5 nguyên tố, d ≥ 2,
  0 < δ ≤ 1/2. Tại d=2, q ∈ {127, 251, 257, 509}, cận dưới chứng nhận
  cho thành công chung ở **1.024 nhãn vượt 97,1%** cho mỗi map khả nghịch
  cố định và mỗi task.
- **Thực nghiệm**: ở **128 nhãn**, accuracy test XOR trung bình
  **99,41%** nhưng chỉ **79/128 classifier exact** trên toàn miền; ở
  **1.024 nhãn**, cả **128/128 exact**. Thí nghiệm XOR riêng với basis
  cập nhật dense ngẫu nhiên chung: căn chỉnh trọng số khởi tạo cải thiện
  accuracy toàn miền trung bình dưới local search **+20,71 điểm phần
  trăm**. Tại **q=5, d=8**, classifier rộng hơn khôi phục mọi trục trên
  **16 map/task** với **2.000 nhãn** và đạt giới hạn toàn miền của readout
  modular: **77,07%** (bóng ℓ₁) và **72,66%** (bóng ℓ₂). Sàng lọc vét cạn
  xét **(q^d−1)/2** ứng viên, chi phí tăng hàm mũ theo d khi q cố định.

Abstract không nêu: hằng số ẩn và cơ số log trong cận cấp, accuracy nền
trước căn chỉnh, phân phối lỗi của 49 classifier không exact, số map/task
ở d=2 ngoài 128 classifier, hay chi phí tính toán của quy trình xếp hạng.

## Phát hiện kiểm chứng (Fraction chính xác)

1. **99,41% trung bình che 38,28% classifier chưa exact.** 79/128 =
   61,72% exact; 49 classifier còn lại mang toàn bộ khối lỗi
   128 × 0,59 = 75,52 điểm-phần-trăm, trung bình đồ chơi ~1,54 điểm mỗi
   classifier không exact (abstract nói accuracy *test* còn exactness
   trên *toàn miền*, nên đây là cận kiểu đồ chơi, không phải số công
   bố). Bài học: với yêu cầu "đúng mọi đầu vào", accuracy trung bình là
   chỉ số sai — 99,41% nghe như xong, thực ra hơn 1/3 hệ chưa xong.
2. **128/128 exact ở 1.024 nhãn khớp cận lý thuyết 97,1% nhưng không
   chứng minh nó.** Cận dưới Clopper–Pearson một phía 95% cho 128/128 là
   ~97,69% — cao hơn 97,1% chứng nhận, nhưng thực nghiệm 128 lần chạy
   không thể phân biệt xác suất thật 97,1% với 99%: tại p=97,1%, xác
   suất thấy 128/128 vẫn là 0,971^128 ≈ 2,3%. Số nhãn tăng 8 lần
   (128→1.024) mua exactness, không mua độ chắc thống kê tương xứng.
3. **1.024 nhãn là phần rất nhỏ của miền, và nhỏ dần theo q.** Tại d=2:
   q=127 miền 16.129 điểm, 1.024 nhãn = 6,35%; q=509 miền 259.081 điểm,
   1.024 nhãn chỉ 0,40%. Cùng một ngân sách nhãn cho cùng cận chứng nhận
   >97,1% ở cả bốn q — đúng tinh thần cận d·log q + q·log(1/δ) thay vì
   q^d, nhưng abstract không cho hằng số nên không suy ngược được ngân
   sách tối thiểu thật.
4. **Cận cấp giấu hằng số quyết định mọi con số thực dụng.** Đồ chơi log
   tự nhiên tại q=127, d=2, δ=1/2 cho thang ~97,7 — nhỏ hơn miền
   16.129 khoảng 165 lần, và nhỏ hơn ngân sách thực nghiệm 1.024 khoảng
   10 lần. Đổi cơ số log hay hằng số ẩn 10x là thang đổi tương ứng;
   "matching bounds" là khẳng định tiệm cận, không phải công thức chọn
   số nhãn.
5. **+20,71 điểm căn chỉnh hàm ý nền chưa căn chỉnh ≤ 79,29%.** Gain
   tương đối tối thiểu 20,71/79,29 ≈ 26,12%. Abstract không nêu accuracy
   nền hay sau căn chỉnh, nên không biết căn chỉnh đưa hệ tới gần exact
   hay chỉ từ yếu lên trung bình — cùng một +20,71 điểm tương thích cả
   hai câu chuyện.
6. **Khôi phục đúng trục ≠ phân loại đúng: readout là trần cấu trúc.**
   Tại q=5, d=8 (miền 390.625 điểm, 2.000 nhãn = 0,512% miền), mọi trục
   được khôi phục trên 16/16 map/task nhưng accuracy toàn miền bị chặn ở
   77,07% (ℓ₁) và 72,66% (ℓ₂) — chênh đúng 4,41 điểm, lỗi 22,93% vs
   27,34%. Đây là giới hạn của readout modular, không phải thiếu dữ
   liệu: thêm nhãn không phá được trần này.
7. **Sàng lọc vét cạn là nơi hàm mũ thật sự nằm.** (q^d−1)/2 ứng viên:
   8.064 tại q=127,d=2; 129.540 tại q=509,d=2; 195.312 tại q=5,d=8.
   Ngân sách nhãn tăng logarit theo q nhưng chi phí sàng lọc tăng theo
   q^d — tiết kiệm nhãn không đồng nghĩa tiết kiệm tính toán, và
   abstract tách bạch hai chi phí này.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 -m benchmarks.census
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

---

*English summary: exact-arithmetic (Fraction) census of the numbers in
the arXiv:2612.45490 abstract on finite-field neural networks — 99.41%
mean XOR accuracy at 128 labels hides only 79/128 exact classifiers;
128/128 exact at 1,024 labels gives a 95% CP lower bound of ~97.69%
vs the certified >97.1%; 1,024 labels cover 6.35% (q=127) down to 0.40%
(q=509) of the d=2 domain; the +20.71pp alignment gain implies a
baseline ≤79.29%; at q=5,d=8 perfect axis recovery still caps at
77.07%/72.66% readout limits; exhaustive screening costs (q^d−1)/2
candidates. Abstract only; original experiments not reproduced.*
