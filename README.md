**MPQUIC Experimental**

**Overview**
	 
   Project này tập trung vào việc triển khai và đánh giá giao thức QUIC trong môi trường mạng giả lập bằng Mininet. Mục tiêu chính là tái lập các kịch bản thực nghiệm từ nghiên cứu gốc và đánh giá khả năng triển khai thực tế của MPQUIC trên hạ tầng Linux/Go hiện đại.

**Key Features**

Mô phỏng mạng: Thiết lập hệ thống mạng gồm 2 đường truyền vật lý độc lập (đường truyền 10Mbps/22ms delay mỗi chiều) bằng Mininet.

Tự động hóa đo lường: Script Python để thiết lập topo, cấu hình card mạng , và thực hiện đo lường thời gian tải file.

**Project Structure**

mpquic_topo.py: Script Python chính để thiết lập Topo Mininet và chạy kịch bản đo lường.

mpquic_server / mpquic_client: Các file thực thi đã biên dịch cho mô hình mạng.

www/: Thư mục lưu trữ các file dữ liệu kiểm thử (1kB - 10MB).
