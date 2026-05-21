# Script Lồng Tiếng: Object-Centric Learning (2-3 phút)

## SCENE 1: Một cảnh phức tạp
**Thời gian video: 0:00 - 0:25**

"Hãy nhìn vào một cảnh phức tạp với nhiều vật thể. Object-Centric Learning bắt đầu bằng một ý tưởng rất tự nhiên: thay vì xem cả bức ảnh như một khối, mô hình cố gắng nhận ra từng đối tượng riêng biệt."

---

## SCENE 2: Pixels
**Thời gian video: 0:25 - 0:50**

"Cách truyền thống là tách hình ảnh thành rất nhiều điểm ảnh nhỏ. Mỗi điểm chỉ là một con số màu sắc, nên mô hình phải tự tìm cấu trúc ẩn bên trong. Nó thấy pixel, nhưng chưa thấy vật thể."

---

## SCENE 3: Slots
**Thời gian video: 0:50 - 1:20**

"Bây giờ ta chia ảnh thành các phần có nghĩa hơn. Các slot giống như những chiếc hộp trống, mỗi hộp chờ nhận một đối tượng. Từ đống pixel ban đầu, mô hình bắt đầu gom chúng lại thành các biểu diễn riêng."

---

## SCENE 4: Attention
**Thời gian video: 1:20 - 1:50**

"Mỗi slot sẽ cạnh tranh để giải thích một vùng của ảnh. Slot nào khớp hơn sẽ nhận được nhiều chú ý hơn, và dần dần tập trung vào đúng đối tượng của mình. Đó là cách attention giúp phân chia scene một cách tự nhiên."

---

## SCENE 5: Object Vectors
**Thời gian video: 1:50 - 2:20**

"Khi đã có object vectors, mô hình làm việc tốt hơn trên các cảnh mới. Các vector này giữ được ý nghĩa của từng vật thể, nên mô hình dễ tổng quát hóa, dễ suy luận, và dễ hiểu điều gì sẽ đổi khi ta can thiệp vào một đối tượng."

---

## SCENE 6: Kết luận
**Thời gian video: 2:20 - 2:40**

"Và đó là ý chính của video này: từ pixels đến objects, rồi từ objects đến reasoning. Khi mô hình hiểu được từng đối tượng, nó tiến gần hơn tới cách con người quan sát và suy nghĩ về thế giới."

---

## Ghi âm hoặc TTS

Bạn có thể dùng Edge TTS tự động bằng:

```bash
python generate_narration.py
```

Nếu tự ghi âm, lưu 6 file MP3 trong thư mục `narration/` với tên:

1. `scene1.mp3`
2. `scene2.mp3`
3. `scene3.mp3`
4. `scene4.mp3`
5. `scene5.mp3`
6. `scene6.mp3`

---

## Gợi ý chỉnh sửa nhanh

- Muốn video chậm hơn: tăng các `wait()` trong `scene.py`
- Muốn video ngắn hơn: rút narration trong `generate_narration.py`
- Muốn đổi tông giọng: chỉnh `VOICE` và `RATE`