Nghiên cứu sâu để xây dựng web Document OCR & AI Filing System chuẩn chỉ
Kết luận chiến lược
Nếu làm bài bản, đây không nên là một “web upload tài liệu có OCR”, mà nên được thiết kế như một hệ thống hồ sơ số cá nhân và doanh nghiệp nhỏ: ingest tài liệu, chuẩn hóa OCR, phân loại, trích xuất dữ liệu cấu trúc, tìm kiếm ngữ nghĩa, nhắc việc theo hạn, và chat với kho tài liệu nhưng vẫn giữ kiểm soát truy cập chặt chẽ. Paperless-ngx là baseline rất tốt vì nó đã có OCR, full-text search, auto-tagging, hỗ trợ nhiều loại file, lưu trữ gốc song song với bản PDF/A lưu trữ dài hạn, và có web app hiện đại; sản phẩm của bạn nên vượt baseline đó ở ba điểm: AI extraction theo schema, workflow/nhắc việc, và chat có nguồn chứng minh. 

Stack hợp lý nhất cho bản “chuẩn chỉ” là: Next.js App Router + Tailwind + shadcn/ui ở frontend; FastAPI làm backend chính nếu bạn muốn gom OCR/AI về Python cho đỡ rời rạc; PostgreSQL làm source of truth; MinIO/S3 cho object storage; Redis + queue worker cho pipeline OCR/AI bất đồng bộ; OCRmyPDF + Tesseract/PaddleOCR cho self-host OCR; Google Document AI/Vision làm fallback managed OCR/parser cho trường hợp khó; Postgres full-text + pg_trgm + pgvector cho search giai đoạn đầu; chỉ thêm Meilisearch khi bạn thật sự cần autocomplete, typo tolerance và faceting ở mức sản phẩm lớn. Những lựa chọn này bám sát khả năng chính thức của Next.js App Router, Tailwind/shadcn, Postgres full-text/RLS/JSONB, pgvector, MinIO SSE/versioning/object lock, Meilisearch, và các bộ OCR/parser nêu trên. 

Khuyến nghị thực chiến là đi theo hướng modular monolith + async pipeline, không đẩy lên microservices quá sớm. OCR, embedding, classification, extraction, indexing, reminder scheduling đều là những tác vụ dài và tốn tài nguyên; frontend và API chỉ nên nhận yêu cầu, ký URL upload, và theo dõi trạng thái công việc, còn toàn bộ xử lý nặng phải chạy qua hàng đợi. FastAPI có background tasks cho việc nhẹ sau response; NestJS có queue chính thức cho nhu cầu scale; nhưng với OCR/AI thật sự, bạn nên dùng worker chuyên trách thay vì nhét vào request cycle. 

Chuẩn tham chiếu và phạm vi sản phẩm
Paperless-ngx cho thấy mức sàn mà người dùng đã quen kỳ vọng: tổ chức tài liệu bằng tags/correspondents/types, OCR để biến ảnh/PDF scan thành text có thể search/select, hỗ trợ hơn 100 ngôn ngữ qua Tesseract, lưu tài liệu ở dạng PDF/A cho lưu trữ dài hạn bên cạnh file gốc, hỗ trợ PDF, ảnh, plain text, và cả tài liệu Office; ngoài ra còn có auto-matching bằng machine learning để gán tag/correspondent/type dựa trên dữ liệu đã gán trước đó. Đây là điểm rất quan trọng: người dùng không chỉ cần “scan ra chữ”, họ cần một thư viện hồ sơ sống, càng dùng càng thông minh hơn. 

Vì vậy, phạm vi sản phẩm nên được định nghĩa rộng hơn OCR. Hệ thống cần quản lý ít nhất các nhóm hồ sơ như: hóa đơn, hợp đồng, giấy bảo hành, giấy tờ xe, biên lai, hồ sơ nhân sự, CV/chứng chỉ, giấy tờ công ty, hồ sơ học tập và giấy tờ cá nhân. Với nhóm tài liệu có cấu trúc cao như hóa đơn, expense, form, ID, hay résumé/CV, các parser chuyên dụng hoặc extractor theo schema sẽ đem lại giá trị lớn hơn OCR thuần. Google Document AI có sẵn Enterprise Document OCR cho text + layout, Invoice Parser để lấy invoice number/supplier/amount/date/due date, Form Parser cho key-value/tables/checkboxes, và Custom Extractor cho tài liệu đặc thù như résumé. 

Một khác biệt quan trọng để sản phẩm của bạn “hay hơn Paperless” là quản lý hành động sau tài liệu. Ví dụ, sau khi trích xuất ngày hết hạn bảo hành, hệ thống tự tạo reminder; sau khi đọc hóa đơn sửa xe, hệ thống gán loại chi tiêu và vendor; sau khi đọc hợp đồng, hệ thống phát hiện chữ ký hoặc kỳ gia hạn và gợi ý việc cần làm. Custom extractor của Document AI còn có thể thêm field kiểm tra chữ ký hợp đồng; còn phía LLM, tool/function calling cho phép agent gọi các tác vụ nội bộ như tạo reminder, thêm tag, gửi email, hoặc sinh checklist. 

Kiến trúc hệ thống đề xuất
Kiến trúc phù hợp nhất là tách rõ interactive path và processing path. Interactive path phục vụ UI, quyền truy cập, danh sách tài liệu, tìm kiếm, preview, chat; processing path phục vụ mọi bước nặng như OCR, page render, trích xuất metadata, embeddings, indexing, và notification scheduling. Ở frontend, Next.js App Router dùng Server Components, Suspense và Server Functions, rất hợp cho dashboard, list page, detail page, streaming UI, và cache dữ liệu đọc nhiều. Tailwind là lớp styling nhanh và chuẩn; shadcn/ui cho bộ component accessible nhưng vẫn giữ quyền sở hữu code trong repo thay vì “black box” component library. 

Với upload file lớn, không nên đẩy file đi xuyên qua Next.js Server Actions. Tài liệu chính thức của Next.js nêu rõ Server Actions mặc định giới hạn request body ở mức 1MB để tránh tiêu hao tài nguyên và rủi ro DDoS; trong khi S3/MinIO hỗ trợ presigned URL cho PUT upload trực tiếp từ trình duyệt. Vì vậy flow đúng là: frontend xin presigned URL từ backend, upload trực tiếp file lên bucket private, sau đó gọi API “complete upload” để tạo document record và enqueue job xử lý. Cách này giảm tải API, tránh memory spike, và scale tốt hơn rất nhiều. 

Next.js Web App

API Backend

MinIO or S3 via presigned URL

PostgreSQL

Redis Queue

OCR Worker

AI Extraction Worker

Indexing Worker

LLM Provider or Ollama

Optional Meilisearch

Email or Telegram Notifications



Hiển thị mã
Ở backend, bạn có hai đường đi tốt. Nếu ưu tiên hệ sinh thái OCR/AI Python, dùng FastAPI + worker Python sẽ giảm rất nhiều chi phí glue code, vì OCRmyPDF, Tesseract wrappers, PaddleOCR, document parsing, và phần lớn tooling AI/RAG đang thuận lợi ở Python. Nếu team TS mạnh, có thể dùng NestJS làm API chính và giữ worker Python riêng cho OCR/AI; NestJS queues là lựa chọn chắc tay cho scaling tác vụ nền. Dù chọn hướng nào, nguyên tắc vẫn giống nhau: API chỉ điều phối; worker mới làm việc nặng. 

Object storage nên chia ít nhất hai lớp: bucket gốc cho original files và bucket dẫn xuất cho thumbnail, PDF/A archive, page image, OCR JSON, embedding artifacts nếu có. MinIO/S3 nên bật server-side encryption cho dữ liệu at rest; nên bật versioning để chống overwrite/xóa nhầm; và với hồ sơ nhạy cảm hoặc hồ sơ cần lưu giữ thủ tục, nên cân nhắc object lock/WORM. MinIO tài liệu hóa rõ SSE, versioning, và object locking; versioning còn là điều kiện trước cho retention/object lock. 

Mô hình dữ liệu và chiến lược tìm kiếm
PostgreSQL nên là source of truth duy nhất cho trạng thái nghiệp vụ. Những gì phải nằm trong Postgres gồm: tenant/workspace, users/memberships, documents, document_versions, extracted_entities, reminders, workflows/rules, permissions, chats/conversations, audit events, và search chunks. Với dữ liệu trích xuất có cấu trúc không đồng nhất giữa các loại giấy tờ, dùng JSONB là hợp lý; Postgres hỗ trợ GIN index cho jsonb và cho phép tra cứu key/key-value hoặc jsonpath khá hiệu quả. Với multi-tenant và dữ liệu riêng tư, Row Level Security là nền móng quan trọng vì policy có thể áp cho SELECT/INSERT/UPDATE/DELETE và được đánh giá theo từng hàng trước khi hàm điều kiện của query người dùng chạy. 

Schema thực tế nên có ít nhất các bảng sau: documents, document_files, document_pages, document_text, document_entities, document_tags, document_reminders, document_acl, search_chunks, chat_sessions, chat_messages, audit_logs. Trong documents, bạn nên có các cột như document_type, status, source, checksum_sha256, mime_type, language, owner_id, workspace_id, issued_at, due_at, expires_at, vendor_name, total_amount, currency, search_text, extracted_json, ocr_confidence, classifier_confidence, needs_review. Phần cứng nhắc và query thường xuyên như ngày hiệu lực, hạn bảo hành, vendor, amount nên tách ra cột chuẩn hóa; phần linh hoạt như line items, điều khoản, bảng, custom fields thì để trong JSONB. Đây là cách cân bằng giữa tốc độ query và độ linh hoạt dữ liệu. 

Tìm kiếm nên triển khai theo ba lớp. Lớp đầu là PostgreSQL full-text search để xử lý nội dung OCR chuẩn, ranking, stemming và highlight; các tài liệu Postgres khuyến nghị GIN/GiST cho text search, và GIN gần như là lựa chọn mặc định nếu query thường xuyên. Lớp hai là pg_trgm để bắt lỗi gõ, tên vendor hơi lệch, biển số xe, số hợp đồng nhập gần đúng. Lớp ba là pgvector để hỗ trợ semantic search và retrieval cho chat, với HNSW cho tốc độ/recall tốt hơn IVFFlat nhưng tốn RAM và build chậm hơn; IVFFlat build nhanh hơn, ít tốn bộ nhớ hơn, nhưng trade-off query performance/recall thấp hơn. 

Với embedding, bạn có thể dùng model của OpenAI hoặc nhà cung cấp khác; tài liệu OpenAI nêu rõ embeddings phục vụ search/clustering và các model embedding mới có hiệu năng đa ngôn ngữ tốt hơn. Tuy nhiên, vì đây là dữ liệu nhạy cảm, design chuẩn là embedding chỉ là chỉ mục phụ, không thay thế ACL ở tầng SQL. Mỗi chunk vector phải lưu kèm document_id, workspace_id, owner_id, classification, retention state và permission metadata; OWASP RAG Security nhấn mạnh rằng ACL phải được lưu cùng từng chunk, được kiểm tra ở retrieval time, và phải xóa dây chuyền embeddings/chunks/cache khi document gốc bị xóa hoặc đổi quyền. 

Meilisearch là lựa chọn tốt khi bạn cần trải nghiệm tìm kiếm kiểu sản phẩm tiêu dùng: prefix search, typo tolerance, synonyms, faceting và response rất nhanh. Nhưng vì nó là chỉ mục thứ cấp ngoài Postgres, bạn sẽ phải đồng bộ ACL cẩn thận. Meilisearch có asynchronous indexing, filter/facet rõ ràng, và tenant token để giới hạn search theo rules/filter cho từng end-user. Vì vậy, lời khuyên thực tế là: giai đoạn đầu dùng Postgres FTS + pg_trgm + pgvector, rồi chỉ đưa Meilisearch vào khi autocomplete/faceting thực sự trở thành điểm nghẽn UX hoặc hiệu năng. 

OCR, AI pipeline và chất lượng dữ liệu
Pipeline ingest tốt nhất không phải “OCR mọi thứ”, mà là phân luồng tài liệu thông minh. Với PDF born-digital đã có text layer, nên tận dụng text sẵn có trước; OCRmyPDF hỗ trợ chế độ skip để bỏ qua các trang đã có text, redo để thay text layer OCR cũ bằng text tốt hơn, và force để rasterize toàn bộ và OCR lại khi tài liệu quá lỗi hoặc cần flatten. Paperless-ngx cũng dùng OCRmyPDF và cho thấy rõ cách cấu hình skip/redo/force; ngoài ra nó còn lưu song song tài liệu gốc với bản archive PDF/A, đây là pattern bạn nên học theo. 

Về engine OCR, nên coi đây là bộ định tuyến, không phải một lựa chọn duy nhất. Tesseract mạnh ở chỗ open-source, dựa trên LSTM và có mô hình cho hơn 100 ngôn ngữ; rất hợp khi cần self-host và tối ưu chi phí. PaddleOCR lại đáng chú ý cho nhận dạng đa ngôn ngữ và các tình huống khó như dot-matrix, digital display, industrial text; tài liệu hiện tại của PaddleOCR cho thấy PP-OCRv6 cải thiện cả tốc độ CPU lẫn độ chính xác ở một số kịch bản chuyên biệt. Google Cloud Vision OCR phù hợp khi cần managed OCR, dense document text detection và cả handwriting extraction. Google Document AI Enterprise OCR đi xa hơn Vision ở khả năng text + layout và các parser chuyên biệt. 

Với trích xuất cấu trúc, chiến lược tốt nhất là kết hợp parser chuyên biệt trước, LLM schema extraction sau. Ví dụ, hóa đơn/expense/form nên ưu tiên Document AI parser tương ứng vì nó trả ra đúng các field như invoice number, supplier, amount, invoice date, due date, line items, key-value pairs, checkbox. Các tài liệu đặc thù như CV, hồ sơ nội bộ, mẫu bảo hành, hoặc hợp đồng Việt Nam riêng doanh nghiệp có thể đi vào custom extractor hoặc LLM extraction theo schema riêng. 

Ở tầng LLM, bắt buộc phải dùng structured outputs hoặc extraction schema nghiêm ngặt, thay vì prompt “hãy trả JSON” kiểu tự do. OpenAI tài liệu hóa Structured Outputs để mô hình bám đúng JSON Schema; Gemini phân biệt rõ khi nào dùng Structured Outputs, khi nào dùng Function Calling; Ollama cũng đã hỗ trợ structured outputs cho use case parsing document và image extraction. Điều này rất quan trọng vì sản phẩm của bạn không chỉ “để đọc”, mà còn phải dùng dữ liệu trích xuất đó cho workflows, reminder, filter, search facets và analytics. 

Một pipeline chuẩn nên có thêm các bước “quality gate”: chấm OCR confidence, gắn nguồn trích xuất theo page/span, so sánh chéo giữa parser chuyên biệt và LLM, và đẩy các tài liệu “low confidence” vào review queue thay vì auto-file ngay. Với chat và extraction lặp lại nhiều cấu hình prompt giống nhau, bạn còn có thể tận dụng prompt caching để giảm chi phí và độ trễ; OpenAI tài liệu hóa việc prompt caching tự động giảm latency và cost khi nhiều request dùng chung prefix prompt. 

UI UX và cấu trúc page
UI/UX nên đi theo triết lý inbox-first, review-first, evidence-first. Người dùng không muốn bị ném vào một trang “danh sách file khô khan”; họ muốn thấy ngay cái gì vừa upload, cái gì đang OCR, cái gì cần xác nhận, cái gì sắp hết hạn, và cái gì có thể hành động được. Với Next.js App Router, bạn có thể làm dashboard/server-render rất mượt; với shadcn/ui, bạn dựng nhanh được bộ Table, Dialog, Drawer, Command, Calendar, Sheet, Tabs, Toast và Data Entry components mà vẫn giữ code trong repo để tinh chỉnh về sau. 

Một cấu trúc page đủ mạnh cho giai đoạn sản phẩm đầu tiên nên gồm các khu vực sau:

Đăng nhập, onboarding, tạo workspace: chọn ngôn ngữ OCR mặc định, múi giờ, loại hồ sơ thường dùng, kênh nhắc việc, và bucket lưu trữ nếu self-host.
Dashboard: số tài liệu mới, hàng đợi đang xử lý, tài liệu cần review, tài liệu sắp hết hạn, reminder sắp đến, recent activity.
Inbox và upload center: drag-drop nhiều file, camera/mobile upload, trạng thái upload/OCR/AI, retry, merge/split, và gợi ý loại tài liệu.
Document library: tìm kiếm, faceted filters, saved search, quick actions, bulk action, chế độ card/list, và grouping theo type/vendor/date.
Document detail: preview PDF/ảnh một bên, metadata trích xuất một bên, timeline sự kiện, confidence badges, tags, reminder, share, lịch sử chỉnh sửa, và audit.
Review queue: nơi người dùng duyệt các tài liệu confidence thấp, đối chiếu field AI extract với ảnh/PDF gốc rồi accept/correct.
Chat với kho tài liệu: hỏi đáp, trích dẫn nguồn, mở nhanh document/chunk liên quan, và tool-trigger như “tạo nhắc việc từ hợp đồng này”.
Reminders và automation: lịch việc, danh sách hết hạn, rule engine, webhook/email/Telegram.
Admin và settings: users/groups, ACL, retention, storage, OCR engines, AI providers, quotas, audit logs, và API keys.
Những page này phản ánh trực tiếp các năng lực mà Paperless-ngx đã chứng minh là người dùng thực sự cần: OCR-search, tag/type/correspondent, object-level permissions, share/email workflows. Bạn đang không “vẽ thêm page cho đẹp”, mà là map đúng bản chất của workflows document management. 

Về micro-UX, trang chi tiết tài liệu là nơi quyết định cảm nhận “xịn” hay “thô”. Ở đây nên có: preview có thể zoom/pan/select text; side panel hiển thị entity theo nhóm như “Thông tin chung”, “Thanh toán”, “Bảo hành”, “Pháp lý”; badge giải thích field đến từ parser nào; chip cảnh báo “sắp hết hạn”, “thiếu ngày”, “nghi trùng lặp”; nút “chấp nhận gợi ý AI”; và command palette để thao tác nhanh. Tìm kiếm nên hỗ trợ cả kiểu facet lẫn natural language query, nhưng kết quả luôn phải cho thấy vì sao match: match theo text, entity, semantic similarity hay reminder status. 

Chức năng nâng cao nên có ngay từ thiết kế
Tính năng nâng cao quan trọng nhất là auto-filing có học từ lịch sử. Paperless-ngx đã có “Auto” matching dùng neural network để học từ các tài liệu đã gán đúng; điều đó chứng minh nhu cầu thật của người dùng là càng dùng lâu càng đỡ phải gắn tag bằng tay. Bản của bạn nên nâng cấp ý tưởng này bằng cách tách rõ ba tầng: rules tĩnh, statistical suggestion, và LLM-backed extraction/classification. Rules tĩnh cho độ chắc chắn cao; statistical/ML cho các pattern lặp; LLM cho các tài liệu mới lạ hơn. 

Tính năng thứ hai là chat hành động được, không chỉ chat trả lời. OpenAI và Gemini đều tài liệu hóa function/tool calling để model có thể gọi hệ thống ngoài; điều đó cực hợp cho use case như: “tạo reminder trước 30 ngày khi hợp đồng này hết hạn”, “liệt kê hóa đơn sửa xe tháng trước”, “gắn tag bảo hành cho giấy này”, hoặc “gửi tài liệu này cho kế toán”. Điều quan trọng là model chỉ đề xuất hoặc gọi tool; mọi quyền vẫn do backend xác minh. 

Tính năng thứ ba là source attribution và provenance cho mọi câu trả lời AI. OWASP RAG Security khuyến nghị mỗi retrieval phải log identity/ACL metadata, mỗi phản hồi RAG phải trả về nguồn, và việc xóa đổi quyền trên document gốc phải được propagate sang vector store, response cache và derived indexes. Với tài liệu cá nhân/doanh nghiệp, đây không phải “nice to have” mà là tiêu chuẩn để sản phẩm có thể được tin dùng. 

Tính năng thứ tư là sharing và collaboration có giới hạn. Paperless-ngx đã có share links có hạn sử dụng, email sharing, global permissions và object-level permissions. Bản của bạn nên đi theo hướng tương tự nhưng thắt chặt hơn: link có expiry bắt buộc, revoke được, xem watermark khi cần, và audit đầy đủ ai đã mở/tải/chia sẻ tài liệu nào. 

Tính năng thứ năm là chi phí AI được kiểm soát ngay từ thiết kế. Dùng parser chuyên biệt trước, chỉ fallback sang LLM khi cần; cache prompt theo template chung; chunk/embedding chỉ sinh lại khi text hoặc ACL thật sự đổi; và log rõ model/provider/cost theo document. Prompt caching hiện đã có cơ chế chính thức để giảm cả latency lẫn chi phí khi nhiều request chia sẻ prefix tĩnh như system prompt, extraction schema và tool definitions. 

Bảo mật, vận hành và lộ trình triển khai
Đây là sản phẩm đụng trực tiếp đến giấy tờ cá nhân và doanh nghiệp, nên bảo mật phải được xem là kiến trúc, không phải “task hardening cuối sprint”. Mọi API private phải đi qua HTTPS; mọi endpoint nhận ID object phải kiểm tra object-level authorization; access control phải được thực thi tại từng endpoint chứ không chỉ ở UI. OWASP nêu rất rõ Broken Object Level Authorization là rủi ro hàng đầu cho API, còn REST Security Cheat Sheet nhấn mạnh HTTPS và access control cục bộ ở mỗi REST endpoint. Nếu dữ liệu multi-tenant, hãy kết hợp tầng ứng dụng với Postgres RLS để giảm rủi ro lọt dữ liệu chéo tenant. 

File upload là vùng tấn công lớn nhất của sản phẩm này. OWASP File Upload Cheat Sheet khuyến nghị allowlist extension, không tin Content-Type header, đổi tên file do ứng dụng sinh, giới hạn kích thước, lưu file ngoài webroot hoặc ở server khác, dùng antivirus/sandbox/CDR nếu có, và bảo vệ upload khỏi CSRF. Đồng thời, OWASP API4:2023 nhấn mạnh phải giới hạn kích thước upload, số thao tác trong request, records per page, memory/process/timeouts và cả spend limit các dịch vụ bên thứ ba, nếu không rất dễ bị DoS hoặc bùng hóa đơn cloud. 

Về secrets và audit, nên quản lý khóa API, presign secret, SMTP token, Telegram bot token, AI provider keys bằng secret manager hoặc ít nhất là vault hóa tập trung; OWASP coi secrets management tập trung, có audit và rotation là thực hành cốt lõi. Log ứng dụng phải bao quát create/update/delete/export/share/login/permission change/retrieval events; OWASP Logging Cheat Sheet xem audit trail cho thêm/sửa/xóa/xuất dữ liệu là use case rõ ràng, còn REST Security Cheat Sheet nhấn mạnh phải viết audit log quanh security events và không để rò rỉ chi tiết nội bộ trong error response. Một CSP tốt cũng nên được bật như lớp phòng thủ bổ sung trước XSS/clickjacking. 

Về vận hành, nên đóng gói dưới Docker Compose cho giai đoạn đầu với các service tách riêng: web, api, worker-ocr, worker-ai, redis, postgres, minio, và tùy chọn meilisearch. Backup phải tách thành ba dòng: database logical backup, object storage versioned backup/replication, và config/secrets backup. MinIO versioning giúp phục hồi overwrite/xóa nhầm; object lock/WORM giúp tăng khả năng chống ransomware hoặc chỉnh sửa trái phép đối với hồ sơ quan trọng. 

Lộ trình triển khai nên đi theo pha chức năng, không đi theo “đủ stack cho oách”. Pha đầu chỉ cần: upload trực tiếp qua presigned URL, OCR pipeline, document list/detail, full-text search, tags/types, reminder theo ngày hết hạn, và review queue. Pha sau mới thêm: semantic search bằng pgvector, chat với nguồn dẫn chứng, rules engine, email/Telegram automation, share links, và Meilisearch nếu cần product-search UX mạnh hơn. Pha trưởng thành mới nên thêm: custom extractors cho từng vertical, object lock/retention, policy-as-code, và cost governance cho AI/OCR. Cách đi này bám sát nguyên tắc vận hành an toàn của hệ document system: khóa chặt dữ liệu và pipeline trước, rồi mới mở rộng AI.