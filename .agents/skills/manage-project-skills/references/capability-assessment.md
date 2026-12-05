# Đánh giá độ bao phủ

Đối chiếu bằng chứng với công việc thực tế của project. Với mỗi năng lực, kiểm tra Project Skills, Global Skills khả dụng trong phiên, Rules, Knowledge, cùng workflow và công cụ hiện có như script, CI hoặc tài liệu vận hành. Một tổ hợp tài nguyên có thể bao phủ đầy đủ. Kiểm tra metadata trước, rồi mở phần hướng dẫn, scope hoặc lệnh cần thiết để xác nhận. Dùng các đường dẫn project chỉ ra và lối vào trực tiếp của workflow. Dừng khi đủ bằng chứng để kết luận và ghi giới hạn của phần kiểm kê.

| Năng lực | Câu hỏi đối chiếu |
| --- | --- |
| Hiểu project và kiến trúc | Có bản đồ hệ thống, ranh giới và quyết định kiến trúc để định hướng thay đổi? |
| Workflow triển khai | Có quy trình làm việc, lệnh phát triển và quy ước thay đổi phù hợp? |
| Phát triển theo công nghệ | Có hướng dẫn cho stack, phiên bản, quy ước và điểm tích hợp đang dùng? |
| Debug và phân tích nguyên nhân gốc | Có cách dùng log, tái hiện và khoanh vùng lỗi thường gặp? |
| Kiểm chứng thay đổi và hồi quy | Có cách chọn và chạy kiểm tra phù hợp với thay đổi, và biết kết quả nào cho phép bàn giao? |
| Review code và đảm bảo chất lượng | Có tiêu chí review, lint, kiểm tra kiểu hoặc cổng chất lượng phù hợp? |
| Bảo mật | Có quy trình xử lý dữ liệu, quyền, secrets hoặc dependency theo rủi ro project? |
| Hiệu năng | Có baseline, cách đo hoặc kiểm tra cho các luồng nhạy cảm về hiệu năng? |
| Xác minh UI và trình duyệt | Nếu có bề mặt UI, có cách kiểm tra các luồng và hành vi hiển thị quan trọng? |

Bổ sung năng lực đặc thù khi có bằng chứng. Khung này đánh giá khả năng thực hiện công việc. Số lượng skill và việc có skill mang tên năng lực chỉ là thông tin kiểm kê.

## Trạng thái và quyết định

- **Đủ** — Bằng chứng xác nhận các bước cần thiết đã có và phù hợp. Ghi cách tái sử dụng và lý do giữ.
- **Một phần** — Có nền tảng sử dụng được nhưng thiếu bước hoặc phạm vi cụ thể. Ghi phần còn thiếu và ảnh hưởng.
- **Thiếu** — Có nhu cầu xác nhận được và bằng chứng từ các nguồn liên quan cho thấy workflow cần thiết chưa có. Ghi phạm vi kiểm tra.
- **Không áp dụng** — Năng lực nằm ngoài công việc hoặc bề mặt của project. Ghi căn cứ.
- **Chưa xác minh** — Thiếu quyền đọc, bằng chứng hoặc điều kiện để kết luận. Ghi điều cần xác minh và tác động đến đề xuất.

Với khoảng trống có tác động thực tế, so sánh tái sử dụng tài nguyên hiện có, cải tiến skill, cài skill ngoài, đề xuất skill nội bộ ngắn gọn và hoãn. Chọn theo mức phù hợp với workflow, stack và agent, chi phí duy trì, phần trùng lặp, quyền và rủi ro bảo mật, provenance và license khi áp dụng. Ưu tiên hành động ít thay đổi nhất đáp ứng nhu cầu. Với skill nội bộ, nêu nhiệm vụ lặp lại, tài nguyên sẵn có nên tham chiếu và đích canonical dự kiến. Nếu đã đủ bằng chứng chọn hành động, kết thúc đánh giá mà không tra catalog.

- **Thiếu khả năng thực thi** — Xếp **Thiếu** ở năng lực **Kiểm chứng thay đổi và hồi quy** khi chưa có phép kiểm chạy được cho hành vi cần xác nhận. Build, lint, kiểm tay chỉ quan sát ứng dụng phản hồi, và kiểm tra migration độc lập vẫn có giá trị trong phạm vi riêng. Chỉ xếp **Một phần** cho năng lực này khi đã có một phần phép kiểm hành vi thực thi được. Ghi rõ test, fixture hoặc công cụ còn thiếu, ưu tiên xây phép kiểm có kết quả mong đợi và hoãn đề xuất Skill cho đến khi workflow có thể thực hiện.
- **Thiếu hướng dẫn** — Nếu đã có các thành phần thực thi cần thiết mà người thực hiện còn thiếu cách chọn, kết hợp hoặc diễn giải chúng, bổ sung hướng dẫn tại nguồn phù hợp. Cân nhắc Skill khi agent cần lặp lại trình tự có ý nghĩa qua nhiều tác vụ.

## Bàn giao

- Ghi phạm vi và bằng chứng theo từng năng lực, mức bao phủ, tài nguyên nên giữ cùng lý do, và các giả thuyết hoặc giới hạn chưa kiểm chứng.
- Ghi khoảng trống có ý nghĩa, hành động đề xuất và lý do chọn. Nếu không đề xuất thêm skill, chỉ rõ cách tài nguyên hiện có đáp ứng nhu cầu hoặc vì sao nên hoãn.
- Gộp trùng theo canonical đã xác minh. Báo tài nguyên legacy đã thấy với trạng thái chưa xác minh nếu thiếu bằng chứng về liên kết hoặc vai trò runtime. Một Global Skill chỉ được tính theo phạm vi khả dụng đã kiểm tra. Với kết luận về tích hợp native, ghi agent, phiên bản, môi trường và phương pháp kiểm tra.
- Với thay đổi đề xuất, ghi phạm vi, đích dự kiến và cách xác minh. Kết thúc bằng câu hỏi phê duyệt nêu từng thao tác và đích. Việc chỉ báo lại rằng workspace ở chế độ đọc không thay thế câu hỏi phê duyệt. Bằng chứng đọc tĩnh chỉ xác nhận điều quan sát được trong nguồn.
