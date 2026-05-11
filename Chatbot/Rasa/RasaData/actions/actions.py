import os
import random
from typing import Any, Dict, List, Text

import mysql.connector
from mysql.connector import Error
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

try:
    from dotenv import find_dotenv, load_dotenv

    load_dotenv(find_dotenv(usecwd=True))
except ImportError:
    pass

class ActionGioiThieuSoTay(Action):
    def name(self) -> Text:
        return "action_answer_from_database"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Sổ tay sinh viên là tài liệu chính thức của trường, giúp sinh viên hiểu rõ về:
• Quy định, quy chế học tập và rèn luyện
• Thông tin về tổ chức và cơ cấu của trường
• Chương trình đào tạo và điều kiện tốt nghiệp
• Quyền lợi và nghĩa vụ của sinh viên
• Các dịch vụ và hỗ trợ dành cho sinh viên
• Hoạt động đoàn thể và câu lạc bộ
Đây là tài liệu quan trọng mà mọi sinh viên cần nắm rõ để chủ động trong quá trình học tập."""
        dispatcher.utter_message(text=text)
        return []

class ActionKenhThongTinChinhThuc(Action):
    def name(self) -> Text:
        return "kenh_thong_tin_chinh_thuc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Các kênh thông tin chính thức của PTIT:
• Website chính thức: https://ptithcm.edu.vn
• Email sinh viên: @student.ptithcm.edu.vn
• Hệ thống đăng ký học: uis.ptithcm.edu.vn
• Fanpage Facebook chính thức
• Các bảng thông báo tại trường
• Email và điện thoại các phòng ban
Sinh viên cần thường xuyên theo dõi các kênh này để cập nhật thông tin kịp thời."""
        dispatcher.utter_message(text=text)
        return []

class ActionYNghiaLogo(Action):
    def name(self) -> Text:
        return "y_nghia_logo/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Logo PTIT có ý nghĩa:
• Hình tròn và vuông: Tượng trưng Thiên - Địa - Nhân
• Ba vòng tròn quyện vào nhau: Thể hiện gắn kết Đào tạo - Nghiên cứu - Sản xuất
• Quyển sách mở và mô hình nguyên tử: Biểu tượng cho đào tạo và nghiên cứu
• Chữ PTIT: Viết tắt tiếng Anh, đại diện cho Bưu chính (P), Viễn thông (T), Công nghệ thông tin (IT)
• Màu đỏ và ngôi sao vàng: Biểu trưng cho cờ Tổ quốc Việt Nam"""
        dispatcher.utter_message(text=text)
        return []

class ActionMoHinhToChuc(Action):
    def name(self) -> Text:
        return "mo_hinh_to_chuc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Cơ cấu tổ chức PTIT cơ sở TP.HCM:
• Lãnh đạo: TS. Tân Hạnh - Phó Giám đốc phụ trách
• 5 Phòng chức năng:
  - Phòng Tổ chức Hành chính Quản trị
  - Phòng Đào tạo & Khoa học Công nghệ
  - Phòng Giáo vụ
  - Phòng Công tác Sinh viên
  - Phòng Kinh tế Tài chính
• 1 Trung tâm: Khảo thí & Đảm bảo Chất lượng Giáo dục
• 5 Khoa đào tạo:
  - Khoa Cơ bản 2
  - Khoa Công nghệ Thông tin 2
  - Khoa Kỹ thuật Điện tử 2
  - Khoa Viễn thông 2
  - Khoa Quản trị Kinh doanh 2"""
        dispatcher.utter_message(text=text)
        return []

class ActionThongTinPhongBan(Action):
    def name(self) -> Text:
        return "thong_tin_phong_ban/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin các phòng ban chính:
• Phòng TCHCQT: Quản lý tổ chức, cơ sở vật chất, dịch vụ
• Phòng ĐT&KHCN: Quản lý tuyển sinh, tốt nghiệp, nghiên cứu
• Phòng Giáo vụ: Quản lý đào tạo, xét học vụ
• Phòng CTSV: Quản lý sinh viên, học bổng, hỗ trợ
• Phòng KTTC: Quản lý tài chính, học phí
• TT.KT&ĐBCLGD: Quản lý khảo thí, đảm bảo chất lượng"""
        dispatcher.utter_message(text=text)
        return []

class ActionChuongTrinhDaoTao(Action):
    def name(self) -> Text:
        return "chuong_trinh_dao_tao/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Chương trình đào tạo PTIT:
• Bậc đào tạo: Tiến sĩ (4 ngành), Thạc sĩ (5 ngành), Đại học (12 ngành)
• Thời gian:
  - Ngành kỹ thuật: 4.5 năm (9 học kỳ)
  - Ngành kinh tế: 4 năm (8 học kỳ)
• Khối lượng:
  - 4.5 năm: 150-155 tín chỉ
  - 4 năm: 125-130 tín chỉ
• Yêu cầu: Hoàn thành GDTC, GDQP, kỹ năng mềm
• Các ngành đào tạo chính:
  - CNTT và An toàn thông tin
  - Điện tử - Viễn thông
  - Quản trị kinh doanh
  - Marketing
  - Kế toán
  - IoT và Tự động hóa"""
        dispatcher.utter_message(text=text)
        return []

class ActionNoiQuyLopHoc(Action):
    def name(self) -> Text:
        return "noi_quy_lop_hoc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Nội quy lớp học:
• Trang phục: Gọn gàng, lịch sự
• Giờ giấc: Ra vào đúng giờ
• Trật tự: Giữ trật tự, không gây ồn
• Thiết bị: Không tự ý di chuyển/điều chỉnh
• Nghiêm cấm:
  - Xúc phạm người khác
  - Gian lận học tập/thi cử
  - Mang chất cấm
  - Gây bẩn, gây rối
  - Đánh bạc, ma túy, rượu bia
  - Dùng điện thoại/ăn quà vặt trong giờ học
• Vi phạm: Bị kỷ luật và bồi thường vật chất"""
        dispatcher.utter_message(text=text)
        return []

class ActionNhiemVuLopTruong(Action):
    def name(self) -> Text:
        return "nhiem_vu_lop_truong/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Nhiệm vụ của Ban cán sự lớp:
• Tổ chức thực hiện nhiệm vụ học tập, rèn luyện theo kế hoạch
• Đôn đốc sinh viên chấp hành nội quy, quy chế
• Xây dựng nếp sống văn minh, tự giác
• Đại diện lớp liên hệ với các đơn vị trong Học viện
• Phối hợp với Chi đoàn tổ chức hoạt động
• Họp định kỳ với Phòng CTSV
• Tham gia đầy đủ các buổi họp của Nhà trường"""
        dispatcher.utter_message(text=text)
        return []

class ActionKyLuatSinhVien(Action):
    def name(self) -> Text:
        return "ky_luat_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Kỷ luật sinh viên:
• Gian lận thi cử: Xử lý theo quy chế thi THPT
• Thi hộ hoặc nhờ thi hộ:
  - Lần 1: Đình chỉ học tập 1 năm
  - Lần 2: Buộc thôi học
• Sử dụng văn bằng, chứng chỉ giả:
  - Buộc thôi học
  - Thu hồi văn bằng đã cấp"""
        dispatcher.utter_message(text=text)
        return []

class ActionTheSinhVien(Action):
    def name(self) -> Text:
        return "the_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thẻ sinh viên:
• Mục đích: Quản lý sinh viên, nâng cao trách nhiệm, an ninh
• Cấp phát:
  - Lần đầu: Miễn phí khi nhập học
  - Cấp lại: Có lệ phí, làm lại hợp đồng
• Phạm vi sử dụng:
  - Ra vào Học viện
  - Thẻ dự thi
  - Thẻ thư viện
  - Thẻ KTX
  - Xác nhận nhân thân
• Trách nhiệm:
  - Giữ gìn, đeo thẻ trong khuôn viên
  - Xuất trình khi được yêu cầu
  - Không cho mượn/thay đổi thông tin
  - Không lợi dụng danh nghĩa
  • Trường hợp mất thẻ:
  - Đến phòng CTSV để xin cấp lại
  - Sinh viên khi bị mất thẻ hoặc đổi thẻ (do thay đổi thông tin ghi trên thẻ hoặc bị hư hỏng, mất mát trong quá trình sử dụng) phải làm lại hợp đồng phát hành thẻ.
  """
        dispatcher.utter_message(text=text)
        return []

class ActionQuyDinhRaVaoCong(Action):
    def name(self) -> Text:
        return "quy_dinh_ra_vao_cong/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Quy định ra vào cổng trường:
• Trang phục: Ăn mặc lịch sự, nghiêm túc, gọn gàng
• Thẻ sinh viên: Bắt buộc đeo thẻ khi ra vào cổng
• Xe cộ: Xe máy/xe đạp phải xuống xe, tắt máy, dắt bộ
• Tốc độ: Không quá 10 km/h trong khuôn viên
• Đỗ xe: Đúng nơi quy định
• Xuất trình thẻ khi được yêu cầu bởi bảo vệ
• Giữ trật tự, không gây ồn trong khuôn viên
• Tuân thủ hướng dẫn của bảo vệ và cán bộ trường
Lưu ý: Sinh viên quên thẻ cần liên hệ phòng CTSV để được hỗ trợ."""
        dispatcher.utter_message(text=text)
        return []

class ActionLienChiDoanHocVien(Action):
    def name(self) -> Text:
        return "lien_chi_doan_hoc_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin về Liên chi đoàn PTIT:
• Cơ cấu tổ chức: Trực thuộc Đoàn Học viện Công nghệ Bưu chính Viễn thông
• Các Liên chi đoàn theo khoa:
- LCD Khoa Công nghệ Thông tin
- LCD Khoa Viễn thông 
- LCD Khoa Điện tử
- LCD Khoa Quản trị Kinh doanh
- LCD Công nghệ Đa phương tiện
- LCD An toàn Thông tin
- LCD Kế toán
- LCD Marketing
• Chức năng: Tổ chức hoạt động đoàn, phát triển đoàn viên, giáo dục lý tưởng
• Liên hệ: 
- Email: doanthanhnien@ptithcm.edu.vn
- Fanpage: facebook.com/doanthanhnien.ptithcm
- Địa chỉ: Số 97 Đường Man Thiện, Phường Hiệp Phú, TP. Thủ Đức
Sinh viên có thể liên hệ LCD của khoa mình để tham gia hoạt động đoàn."""
        dispatcher.utter_message(text=text)
        return []



class ActionEmailSinhVien(Action):
    def name(self) -> Text:
        return "email_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Email sinh viên:
• Địa chỉ đăng nhập: http://mail.student.ptithcm.edu.vn
• Cấu trúc email: [Mã sinh viên]@student.ptithcm.edu.vn
• Email lớp: [Tên lớp]@student.ptithcm.edu.vn
• Mật khẩu mặc định: 12345678
• Lưu ý:
  - Thay đổi mật khẩu ngay lần đầu
  - Gõ đầy đủ đuôi @student.ptithcm.edu.vn
  - Mất mật khẩu: Mang thẻ SV đến P.CTSV
  - Bắt buộc dùng email này khi liên hệ
  - Thường xuyên kiểm tra thông báo"""
        dispatcher.utter_message(text=text)
        return []

class ActionNoiQuyKyTucXa(Action):
    def name(self) -> Text:
        return "noi_quy_ky_tuc_xa/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Nội quy Ký túc xá:
• Nghĩa vụ sinh viên nội trú:
  - Đăng ký tạm trú theo quy định
  - Chấp hành quy định giờ giấc
  - Tiết kiệm điện nước
  - Phòng chống cháy nổ
  - Nộp phí đúng hạn
  - Tham gia hoạt động văn hóa, thể thao
• Nghiêm cấm:
  - Cải tạo phòng, câu điện
  - Uống rượu bia, nấu ăn trong phòng
  - Tụ tập đông người
  - Đưa người lạ vào phòng
  - Tàng trữ vật cấm
  - Tổ chức đánh bạc, mại dâm"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqBieuMauLayODau(Action):
    def name(self) -> Text:
        return "faq_bieu_mau_lay_o_dau/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Địa điểm lấy biểu mẫu:
• Trực tuyến:
  - Website: ptithcm.edu.vn/bieu-mau
  - Portal sinh viên
  - Email từ phòng ban
• Trực tiếp:
  - Phòng CTSV (A1-101)
  - Phòng Đào tạo (A2-102)
  - Văn phòng khoa
• Thời gian:
  - Giờ hành chính
  - Trực tuyến 24/7"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqBieuMauHuongDan(Action):
    def name(self) -> Text:
        return "faq_bieu_mau_huong_dan/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Hướng dẫn điền biểu mẫu:
• Thông tin cơ bản:
  - Họ tên đầy đủ
  - MSSV
  - Lớp, khoa
  - Số điện thoại
• Nội dung:
  - Viết rõ ràng, ngắn gọn
  - Nêu lý do chính đáng
  - Kèm minh chứng
• Xác nhận:
  - Chữ ký sinh viên
  - Xác nhận lớp trưởng
  - Phê duyệt CVHT
• Nộp đơn:
  - Đúng phòng ban
  - Đúng thời hạn
  - Giữ biên nhận"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqDoanThanhNien(Action):
    def name(self) -> Text:
        return "faq_doan_thanh_nien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Hoạt động Đoàn Thanh niên:
• Tổ chức:
  - BCH Đoàn trường
  - Đoàn khoa
  - Chi đoàn lớp
• Hoạt động chính:
  - Tình nguyện xã hội
  - Văn nghệ, thể thao
  - Học thuật, nghiên cứu
• Quyền lợi:
  - Rèn luyện kỹ năng
  - Cộng điểm rèn luyện
  - Ưu tiên học bổng
• Nghĩa vụ:
  - Đóng đoàn phí
  - Tham gia sinh hoạt
  - Thực hiện nhiệm vụ"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqDiaChi(Action):
    def name(self) -> Text:
        return "faq_dia_chi/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Địa chỉ các cơ sở PTIT:
• Cơ sở chính:
  - 97 Man Thiện, P.Hiệp Phú, TP.Thủ Đức
  - ĐT: (028) 3897 2222
• Ký túc xá:
  - KTX khu A: 97 Man Thiện
  - KTX khu B: Đông Hòa, Dĩ An
• Phòng ban:
  - Đào tạo: A2-101
  - CTSV: A1-101
  - Tài chính: A1-102
• Các khoa:
  - CNTT: A3-201
  - QTKD: A2-301
  - Viễn thông: A3-401"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqMangXh(Action):
    def name(self) -> Text:
        return "faq_mang_xh/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Kênh mạng xã hội chính thức:
• Facebook:
  - Fanpage: PTIT.HCM
  - Group: SV PTIT HCM
• Website:
  - Portal: portal.ptit.edu.vn
  - Thư viện: lib.ptit.edu.vn
• Youtube:
  - Kênh PTIT Media
  - Kênh Đoàn-Hội
• Zalo:
  - OA: PTIT.HCM
  - Group: Sinh viên PTIT
• Email:
  - contact@ptit.edu.vn
  - support@ptit.edu.vn"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqCauLacBo(Action):
    def name(self) -> Text:
        return "faq_cau_lac_bo/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin chung về CLB:
• Thời gian hoạt động:
  - Học kỳ chính: T2-T7
  - Giờ sinh hoạt: 17h30-21h00
• Quy trình tham gia:
  - Đăng ký online
  - Phỏng vấn/Casting
  - Thử thách đầu vào
• Quyền lợi:
  - Phát triển kỹ năng
  - Mở rộng quan hệ
  - Cộng điểm rèn luyện
• Nghĩa vụ:
  - Tham gia đều đặn
  - Đóng phí CLB
  - Tuân thủ nội quy"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqClbVanHoa(Action):
    def name(self) -> Text:
        return "faq_clb_van_hoa/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """CLB Văn hóa Nghệ thuật:
• CLB Guitar:
  - Học đàn miễn phí
  - Biểu diễn văn nghệ
  - Show thường niên
• Đội Văn nghệ:
  - Ca hát, nhảy múa
  - Tổ chức sự kiện
  - Giao lưu văn nghệ
• CLB Nghệ thuật:
  - Vẽ, nhiếp ảnh
  - Làm phim
  - Triển lãm nghệ thuật"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqClbTheDuc(Action):
    def name(self) -> Text:
        return "faq_clb_the_duc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """CLB Thể dục Thể thao:
• CLB Bóng đá:
  - Tập luyện: T3, T5, T7
  - Giải nội bộ
  - Giao hữu liên trường
• CLB Bóng chuyền:
  - Tập luyện: T2, T4, T6
  - Đội tuyển nam/nữ
  - Giải đấu thường niên
• CLB Cầu lông:
  - Tập luyện hàng ngày
  - Huấn luyện miễn phí
  - Giải phong trào"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqKyNang(Action):
    def name(self) -> Text:
        return "faq_ky_nang/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Các khóa học kỹ năng:
• Kỹ năng mềm:
  - Giao tiếp
  - Thuyết trình
  - Làm việc nhóm
• Kỹ năng học tập:
  - Quản lý thời gian
  - Ghi chép hiệu quả
  - Tư duy phản biện
• Kỹ năng nghề nghiệp:
  - Viết CV
  - Phỏng vấn
  - Khởi nghiệp
• Chứng chỉ:
  - IELTS
  - Tin học
  - Kỹ năng mềm"""
        dispatcher.utter_message(text=text)
        return []
class ActionFaqPhuongPhapPower(Action):
    def name(self) -> Text:
        return "phuong_phap_hoc_power/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Chi tiết phương pháp POWER:
• P - Prepare (Chuẩn bị):
  - Lập kế hoạch học tập
  - Chuẩn bị tài liệu
  - Đọc trước bài học
• O - Organize (Tổ chức):
  - Sắp xếp thời gian
  - Phân loại tài liệu
  - Tạo môi trường học
• W - Work (Làm việc):
  - Tập trung trong lớp
  - Ghi chép đầy đủ
  - Thực hành nhiều
• E - Evaluate (Đánh giá):
  - Tự kiểm tra
  - Làm bài tập
  - Ôn tập định kỳ
• R - Rethink (Suy nghĩ lại):
  - Điều chỉnh phương pháp
  - Học hỏi kinh nghiệm
  - Cải thiện liên tục"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqPhuongPhapHocPower(Action):
    def name(self) -> Text:
        return "faq_phuong_phap_power/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Chi tiết phương pháp POWER:
• P - Prepare (Chuẩn bị):
  - Lập kế hoạch học tập
  - Chuẩn bị tài liệu
  - Đọc trước bài học
• O - Organize (Tổ chức):
  - Sắp xếp thời gian
  - Phân loại tài liệu
  - Tạo môi trường học
• W - Work (Làm việc):
  - Tập trung trong lớp
  - Ghi chép đầy đủ
  - Thực hành nhiều
• E - Evaluate (Đánh giá):
  - Tự kiểm tra
  - Làm bài tập
  - Ôn tập định kỳ
• R - Rethink (Suy nghĩ lại):
  - Điều chỉnh phương pháp
  - Học hỏi kinh nghiệm
  - Cải thiện liên tục"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqKeHoach(Action):
    def name(self) -> Text:
        return "faq_ke_hoach/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Lập kế hoạch học tập:
• Ngắn hạn (tuần):
  - Thời khóa biểu
  - Deadline bài tập
  - Lịch ôn tập
• Trung hạn (học kỳ):
  - Đăng ký môn học
  - Lịch thi giữa kỳ
  - Dự án nhóm
• Dài hạn (năm học):
  - Mục tiêu học tập
  - Chứng chỉ cần đạt
  - Hoạt động ngoại khóa
• Lưu ý:
  - Cân đối thời gian
  - Ưu tiên deadline
  - Dự phòng rủi ro"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqClbDanhSach(Action):
    def name(self) -> Text:
        return "faq_clb_danh_sach/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Câu lạc bộ tại PTIT:
• Văn hóa Nghệ thuật:
  - Đội Văn nghệ
  - CLB Guitar (PGC)
• Thể dục Thể thao:
  - CLB Bóng chuyền
  - CLB Bóng rổ
  - CLB Cờ
• Học thuật:
  - CLB Lập trình (ITMC)
  - CLB Điện tử (E-Club)
  - CLB Tiếng Anh
  - CLB An toàn thông tin
• Công tác xã hội:
  - Đội Sinh viên tình nguyện
  - CLB Kết nối
• Kỹ năng mềm:
  - CLB 37 độ Sinh viên
  - CLB Truyền thông (CMC)
  - CLB Kỹ năng (BMA)"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqClbDiaDiem(Action):
    def name(self) -> Text:
        return "faq_clb_dia_diem/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Địa điểm sinh hoạt các CLB:
• Văn nghệ: Sảnh Hội trường A
• Guitar: Phòng Tin học ngoại ngữ
• Bóng chuyền: Sân bóng chuyền Học viện
• Bóng rổ: Sân TT TDTT Thủ Đức
• ITMC: Phòng 2E01
• E-Club: Phòng thực hành 2D06
• Tình nguyện: Phòng I06
• CLB Kết nối: Sảnh Hội trường A
• CLB 37 độ: Phòng I06"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqClbHoatDong(Action):
    def name(self) -> Text:
        return "faq_clb_hoat_dong/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Hoạt động các CLB:
• Văn nghệ & Guitar:
  - Tập luyện thường xuyên
  - Thực hiện MV
  - Tổ chức sự kiện văn nghệ
  - Dạy nhạc miễn phí
• Thể thao:
  - Tập luyện định kỳ
  - Tham gia giải đấu
  - Tổ chức giải nội bộ
• Học thuật:
  - Dạy lập trình căn bản
  - Workshop kỹ thuật
  - Cuộc thi học thuật
• Tình nguyện & Kết nối:
  - Đảm bảo an ninh KTX
  - Hỗ trợ sự kiện
  - Hoạt động thiện nguyện
• Truyền thông:
  - Đào tạo MC
  - Thiết kế, dựng video
  - Hỗ trợ truyền thông"""
        dispatcher.utter_message(text=text)
        return []

class ActionChaoHoi(Action):
    def name(self) -> Text:
        return "chao_hoi/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        # Lấy thời gian hiện tại để chào phù hợp
        import datetime
        current_hour = datetime.datetime.now().hour
        
        if 4 <= current_hour < 11:
            greeting = "Chào buổi sáng"
        elif 11 <= current_hour < 13:
            greeting = "Chào buổi trưa"
        elif 13 <= current_hour < 18:
            greeting = "Chào buổi chiều"
        else:
            greeting = "Chào buổi tối"

        text = f"""{greeting}! 👋
Tôi là trợ lý ảo PTIT, tôi có thể giúp bạn:
• Thông tin về trường PTIT
• Chương trình đào tạo
• Quy chế, quy định học tập
• Học bổng, vay vốn
• Hoạt động sinh viên
• Và nhiều thông tin khác!

Hãy cho tôi biết bạn cần hỗ trợ gì nhé!"""
        dispatcher.utter_message(text=text)
        return []

class ActionTamBiet(Action):
    def name(self) -> Text:
        return "tam_biet/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Tạm biệt bạn! 👋
Rất vui được hỗ trợ bạn. Nếu cần thêm thông tin, hãy quay lại chat với tôi nhé!
Chúc bạn học tập tốt! 😊"""
        dispatcher.utter_message(text=text)
        return []

class ActionKhongCoThongTin(Action):
    def name(self) -> Text:
        return "khong_co_thong_tin/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Xin lỗi, hiện tại tôi chưa có thông tin về vấn đề này. 😅
Bạn có thể:
• Kiểm tra lại cách hỏi
• Tìm hiểu thông tin trên website: ptithcm.edu.vn
• Liên hệ trực tiếp phòng ban liên quan
• Hoặc hỏi tôi về chủ đề khác

Tôi luôn sẵn sàng hỗ trợ bạn! 😊"""
        dispatcher.utter_message(text=text)
        return []

class ActionDaoTaoTinChi(Action):
    def name(self) -> Text:
        return "dao_tao_tin_chi/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Đào tạo theo tín chỉ:
• Quy định theo Thông tư 08/2021/TT-BGDĐT
• Thời gian:
  - Tối thiểu: 3.5-4 năm
  - Tối đa: 8-9 năm
• Khối lượng:
  - 4.5 năm: 150-155 tín chỉ
  - 4 năm: 125-130 tín chỉ
• Yêu cầu: Hoàn thành GDTC, GDQP, kỹ năng mềm
• Đặc điểm:
  - Linh hoạt trong đăng ký học phần
  - Tự chủ trong kế hoạch học tập
  - Có thể học vượt hoặc kéo dài"""
        dispatcher.utter_message(text=text)
        return []

class ActionDangKyMonHoc(Action):
    def name(self) -> Text:
        return "dang_ky_mon_hoc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Quy trình đăng ký môn học:
1. Thông báo ĐKMH (6 tuần trước học kỳ)
2. Liên hệ cố vấn học tập tư vấn
3. Đăng ký môn học trực tuyến (3 tuần trước)
4. Xem và điều chỉnh TKB (1 tuần trước)
5. Điều chỉnh kế hoạch nếu cần (tuần đầu)
6. Đóng học phí (tuần 2-6)

Lưu ý:
• Đăng ký qua hệ thống uis.ptithcm.edu.vn
• Không đóng học phí = chưa đăng ký
• Có thể điều chỉnh trong tuần đầu"""
        dispatcher.utter_message(text=text)
        return []

class ActionHocBongVayVon(Action):
    def name(self) -> Text:
        return "hoc_bong_vay_von/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Học bổng và vay vốn:
• Học bổng đầu vào:
  - 50-100% học phí năm đầu
  - Duy trì khi đạt loại giỏi
• Học bổng khuyến khích:
  - Tối đa 120% học phí/học kỳ
  - Cần tích lũy đủ tín chỉ
• Học bổng chính sách:
  - 100% học phí cho đối tượng chính sách
  - Hỗ trợ 700 triệu/năm
• Học bổng tài trợ:
  - 200 triệu cho sinh viên khó khăn
  - Hỗ trợ tối đa 10 triệu/sinh viên
• Vay vốn:
  - Theo quy định Nhà nước
  - Lãi suất ưu đãi
  - Thủ tục đơn giản"""
        dispatcher.utter_message(text=text)
        return []

class ActionCongTacSinhVien(Action):
    def name(self) -> Text:
        return "cong_tac_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Quy trình một cửa:
1. Nhận mẫu đơn và hướng dẫn
2. Nộp hồ sơ tại P.CTSV
3. Kiểm tra và đối chiếu lệ phí
4. Hoàn thiện nếu thiếu
5. Nhận kết quả qua email
6. Lưu trữ hồ sơ

Dịch vụ:
• Xác nhận sinh viên
• Giải đáp thắc mắc
• Tiếp nhận phản ánh
• Hỗ trợ chế độ chính sách"""
        dispatcher.utter_message(text=text)
        return []

class ActionBieuMauSinhVien(Action):
    def name(self) -> Text:
        return "bieu_mau_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Biểu mẫu sinh viên:
• Địa chỉ tải: http://ptithcm.edu.vn/bieu-mau
• Các loại biểu mẫu:
  - Đơn xin nghỉ học
  - Đơn xin chuyển ngành
  - Đơn bảo lưu kết quả
  - Đơn xác nhận sinh viên
  - Đơn xin cấp bảng điểm
  - Đơn xin miễn giảm học phí
• Hướng dẫn:
  - Điền đầy đủ thông tin
  - Nộp tại phòng CTSV
  - Đính kèm giấy tờ cần thiết"""
        dispatcher.utter_message(text=text)
        return []

class ActionSuMangPtit(Action):
    def name(self) -> Text:
        return "su_mang_ptit/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Tầm nhìn: Đến năm 2030, PTIT sẽ là trường đại học hàng đầu Việt Nam về quy mô và chất lượng đào tạo, nghiên cứu khoa học. Là hình mẫu tiên phong về chuyển đổi số trong giáo dục đại học.
        
Sứ mạng: Sáng tạo và chuyển giao tri thức cho xã hội. Gắn kết đào tạo nguồn nhân lực chất lượng cao với nghiên cứu phát triển và chuyển giao khoa học công nghệ.

Giá trị cốt lõi: 'Tri thức – Sáng tạo — Đạo đức – Trách nhiệm'

Mục tiêu đến 2025:
• Trở thành trường đại học hàng đầu về công nghệ số
• Là đơn vị chủ lực cung cấp nhân lực cho chuyển đổi số
• Tiên phong đổi mới với hệ sinh thái số

Chiến lược phát triển:
1. Phát triển quy mô: 20.000 SV chính quy
2. Nâng cao chất lượng: Đạt chuẩn quốc tế
3. Trung tâm nghiên cứu: Hàng đầu quốc gia
4. Hình mẫu chuyển đổi số
5. Tự chủ và bền vững"""
        dispatcher.utter_message(text=text)
        return []

class ActionNghiaVuSinhVien(Action):
    def name(self) -> Text:
        return "nghia_vu_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Nghĩa vụ sinh viên:
• Học tập:
  - Thực hiện kế hoạch và chương trình học
  - Tham gia đầy đủ các hoạt động giáo dục
  - Thực hiện nghiêm túc quy chế thi cử
• Rèn luyện:
  - Rèn luyện đạo đức, tác phong
  - Tham gia hoạt động xã hội
  - Giữ gìn và bảo vệ tài sản
• Kỷ luật:
  - Chấp hành nội quy, quy định
  - Đóng học phí đúng hạn
  - Khai báo thông tin trung thực
• Văn hóa:
  - Tôn trọng giảng viên, cán bộ
  - Đoàn kết, giúp đỡ bạn bè
  - Giữ gìn uy tín nhà trường"""
        dispatcher.utter_message(text=text)
        return []

class ActionQuyenLoiSinhVien(Action):
    def name(self) -> Text:
        return "quyen_loi_sinh_vien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Quyền lợi sinh viên:
• Học tập:
  - Sử dụng trang thiết bị, thư viện
  - Tham gia nghiên cứu khoa học
  - Nhận văn bằng khi tốt nghiệp
• Chế độ:
  - Nhận học bổng, trợ cấp
  - Miễn giảm học phí theo quy định
  - Vay vốn học tập
• Hoạt động:
  - Tham gia đoàn thể, câu lạc bộ
  - Sử dụng các dịch vụ y tế
  - Tham gia hoạt động văn hóa
• Quyền khác:
  - Được tôn trọng và đối xử bình đẳng
  - Được bảo vệ thông tin cá nhân
  - Được khiếu nại, tố cáo"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqPtitThanhLapNamNao(Action):
    def name(self) -> Text:
        return "faq_ptit_thanh_lap_nam_nao/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """PTIT được thành lập từ năm 1953:
• Ban đầu là Trường Điện và Vô tuyến điện
• 1961: Đổi tên thành Trường Bưu điện
• 1980: Thành lập Viện Khoa học Kỹ thuật Bưu điện
• 1997: Thành lập Học viện Công nghệ Bưu chính Viễn thông
• 2004: Thành lập cơ sở tại TP.HCM"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqChuongTrinh(Action):
    def name(self) -> Text:
        return "faq_chuong_trinh/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin chi tiết chương trình đào tạo:
• Ngành CNTT:
  - 150 tín chỉ, 4.5 năm
  - Chuyên ngành: Công nghệ phần mềm, Hệ thống thông tin, Mạng máy tính và truyền thông
• Ngành ATTT:
  - 150 tín chỉ, 4.5 năm
  - Chuyên ngành: An toàn hệ thống thông tin, An ninh mạng máy tính
• Ngành QTKD:
  - 125 tín chỉ, 4 năm
  - Chuyên ngành: Quản trị doanh nghiệp, Thương mại điện tử
• Ngành Marketing:
  - 125 tín chỉ, 4 năm
  - Chuyên ngành: Marketing số, Truyền thông Marketing
• Ngành Kỹ thuật điện tử - viễn thông:
  - 150 tín chỉ, 4.5 năm
  - Chuyên ngành: Mạng và dịch vụ Internet, Thông tin vô tuyến và di động
• Ngành Công nghệ IoT:
  - 150 tín chỉ, 4.5 năm
  - Chuyên ngành: IoT và Dữ liệu lớn, Tự động hóa thông minh"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqPtitLichSuPhatTrien(Action):
    def name(self) -> Text:
        return "faq_ptit_lich_su_phat_trien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Lịch sử phát triển PTIT:
• 1953: Thành lập Trường Điện và Vô tuyến điện
• 1961: Đổi tên thành Trường Bưu điện
• 1980: Thành lập Viện Khoa học Kỹ thuật Bưu điện
• 1997: Thành lập Học viện Công nghệ Bưu chính Viễn thông
• 2004: Thành lập cơ sở tại TP.HCM
• 2014: Mở rộng đào tạo ngành CNTT, QTKD
• 2020: Trở thành trường trọng điểm về ICT"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqPhongBan(Action):
    def name(self) -> Text:
        return "faq_phong_ban/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin chi tiết các phòng ban:
• Phòng Đào tạo & KHCN:
  - Địa điểm: Tầng 1, nhà A2
  - Nhiệm vụ: Quản lý đào tạo, NCKH
• Phòng Công tác Sinh viên:
  - Địa điểm: Tầng 1, nhà A1
  - Nhiệm vụ: Quản lý sinh viên, học bổng
• Phòng Giáo vụ:
  - Địa điểm: Tầng 2, nhà A2
  - Nhiệm vụ: Xét học vụ, điểm số
• Phòng Tài chính:
  - Địa điểm: Tầng 1, nhà A1
  - Nhiệm vụ: Thu học phí, thanh toán"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqTheSv(Action):
    def name(self) -> Text:
        return "faq_the_sv/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin chi tiết về thẻ sinh viên:
• Quy trình làm thẻ:
  - Nộp ảnh 3x4 nền xanh
  - Điền form thông tin
  - Chờ 2 tuần để nhận thẻ
• Trường hợp mất thẻ:
  - Làm đơn tại P.CTSV
  - Nộp lệ phí làm lại
  - Thời gian chờ: 1 tuần
• Sử dụng thẻ:
  - Xuất trình khi vào trường
  - Dùng để mượn sách
  - Dùng làm thẻ ATM (nếu liên kết)"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqKyTucXa(Action):
    def name(self) -> Text:
        return "faq_ky_tuc_xa/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thông tin chi tiết về KTX:
• Đăng ký ở:
  - Nộp hồ sơ tại văn phòng KTX
  - Ưu tiên SV năm nhất và hoàn cảnh khó khăn
  - Đóng phí theo học kỳ
• Cơ sở vật chất:
  - Phòng 8 người
  - Có điều hòa, nóng lạnh
  - Wifi miễn phí
  - Căn tin, siêu thị
• Chi phí:
  - Phí KTX: 300k/tháng
  - Điện nước: Tính riêng
  - Đặt cọc: 500k
• Địa điểm:
  - KTX khu A: 97 Man Thiện
  - KTX khu B: Đông Hòa, Dĩ An
• Nội quy:
  - Đăng ký tạm trú theo quy định
  - Chấp hành quy định giờ giấc
  - Không nấu ăn trong phòng
  - Không đưa người lạ vào phòng"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqHocBongDieuKien(Action):
    def name(self) -> Text:
        return "faq_hoc_bong_dieu_kien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Điều kiện nhận học bổng:
• Học bổng đâù vào:
  - Dành cho sinh viên có kết quả cao trong kỳ thi THPT quốc gia hoặc các kỳ thi học sinh giỏi quốc gia, quốc tế dành cho học sinh THPT, đã trúng tuyển và đã nhập học tại Học viện Cơ sở theo quy định về tuyển sinh.
• Học bổng khuyến khích:
  - Điểm TB từ 3.2 trở lên
  - Điểm rèn luyện từ 80
  - Không nợ môn
  - Tích lũy đủ số tín chỉ theo kế hoạch
• Học bổng tài trợ:
  - Điểm TB từ 3.0
  - Hoàn cảnh khó khăn
  - Tích cực hoạt động
  - Được giới thiệu bởi khoa/trường
• Học bổng vượt khó:
  - Điểm TB từ 2.5
  - Hoàn cảnh đặc biệt khó khăn
  - Có xác nhận địa phương
  - Tích cực tham gia hoạt động"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqHocBongDanhSach(Action):
    def name(self) -> Text:
        return "faq_hoc_bong_danh_sach/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Danh sách các loại học bổng:
• Học bổng khuyến khích học tập:
  - Loại xuất sắc: 120% học phí
  - Loại giỏi: 100% học phí
  - Loại khá: 80% học phí
• Học bổng tài trợ doanh nghiệp:
  - Viettel: 10-30 triệu/năm
  - VNPT: 12-24 triệu/năm
  - FPT: 15-45 triệu/năm
• Học bổng đặc biệt:
  - Học bổng vượt khó: 5-10 triệu/năm
  - Học bổng nghiên cứu: 20-30 triệu/đề tài
  - Học bổng trao đổi quốc tế: 100% chi phí
• Học bổng khác:
  - Học bổng khuyết tật
  - Học bổng dân tộc thiểu số
  - Học bổng con thương binh liệt sĩ"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqHocBongGiaTri(Action):
    def name(self) -> Text:
        return "faq_hoc_bong_gia_tri/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Giá trị các loại học bổng:
• Học bổng khuyến khích:
  - Xuất sắc: 8-10 triệu/kỳ (120% học phí)
  - Giỏi: 6-8 triệu/kỳ (100% học phí)
  - Khá: 4-6 triệu/kỳ (80% học phí)
• Học bổng doanh nghiệp:
  - Viettel: 30-50 triệu/năm
  - VNPT: 24-36 triệu/năm
  - FPT: 45 triệu/năm
• Học bổng đặc biệt:
  - Trao đổi quốc tế: 100% chi phí
  - Nghiên cứu: 20-30 triệu/đề tài
  - Vượt khó: 5-10 triệu/năm
• Điều kiện duy trì:
  - Duy trì kết quả học tập
  - Tham gia hoạt động theo yêu cầu
  - Báo cáo định kỳ với nhà tài trợ"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqVayVonDanhSach(Action):
    def name(self) -> Text:
        return "faq_vay_von_danh_sach/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Các khoản vay dành cho sinh viên:
• Vay ngân hàng CSXH:
  - Tối đa 2.5 triệu/tháng
  - Lãi suất 0.55%/tháng
• Vay tín chấp SV:
  - Tối đa 20 triệu/kỳ
  - Lãi suất ưu đãi
• Vay hỗ trợ học tập:
  - Tối đa 50 triệu
  - Trả góp trong 5 năm"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqVayVonDieuKien(Action):
    def name(self) -> Text:
        return "faq_vay_von_dieu_kien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Điều kiện vay vốn:
• Vay NHCSXH:
  - Là sinh viên chính quy
  - Hoàn cảnh khó khăn
  - Có xác nhận địa phương
• Vay tín chấp:
  - Điểm TB từ 2.5
  - Không nợ môn
  - Có người bảo lãnh
• Yêu cầu hồ sơ:
  - Đơn xin vay vốn
  - Giấy xác nhận SV
  - Sổ hộ khẩu, CMND
  - Giấy xác nhận khó khăn"""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqVayVonThuTuc(Action):
    def name(self) -> Text:
        return "faq_vay_von_thu_tuc/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Thủ tục vay vốn:
• Bước 1: Chuẩn bị hồ sơ
  - Đơn vay vốn
  - Giấy tờ tùy thân
  - Xác nhận sinh viên
• Bước 2: Nộp hồ sơ
  - Tại địa phương
  - Hoặc ngân hàng
• Bước 3: Phê duyệt
  - Thời gian: 7-10 ngày
  - Thông báo qua SMS
• Bước 4: Nhận tiền
  - Tại quầy
  - Hoặc chuyển khoản"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhKyThuatDienTuVienThong(Action):
    def name(self) -> Text:
        return "nganh_ky_thuat_dien_tu_vien_thong/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Kỹ thuật điện tử - viễn thông:
• Các chuyên ngành:
  - Mạng và dịch vụ Internet
  - Thông tin vô tuyến và di động
  - Hệ thống IoT
• Kiến thức và kỹ năng:
  - Thiết kế hệ thống điện tử - viễn thông
  - Vận hành mạng và thiết bị viễn thông
  - Phát triển ứng dụng và dịch vụ
  - Tích hợp hệ thống IoT
• Cơ hội việc làm:
  - Kỹ sư thiết kế/vận hành mạng
  - Chuyên viên phát triển dịch vụ
  - Kỹ sư IoT
  - Nghiên cứu viên"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhCongNgheKyThuatDienDienTu(Action):
    def name(self) -> Text:
        return "nganh_cong_nghe_ky_thuat_dien_dien_tu/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Công nghệ kỹ thuật điện, điện tử:
• Các chuyên ngành:
  - Điện tử máy tính - Xử lý tín hiệu và truyền thông
  - Kỹ thuật Rô bốt
  - Thiết kế vi mạch
• Kiến thức và kỹ năng:
  - Thiết kế mạch điện tử
  - Lập trình nhúng
  - Tự động hóa
  - Thiết kế vi mạch số
• Cơ hội việc làm:
  - Kỹ sư thiết kế mạch
  - Chuyên viên lập trình nhúng
  - Kỹ sư tự động hóa
  - Kỹ sư vi mạch"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhCongNgheThongTin(Action):
    def name(self) -> Text:
        return "nganh_cong_nghe_thong_tin/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Công nghệ thông tin:
• Các chuyên ngành:
  - Công nghệ phần mềm
  - Hệ thống thông tin
  - Mạng máy tính và truyền thông dữ liệu
• Kiến thức và kỹ năng:
  - Lập trình và phát triển phần mềm
  - Thiết kế và quản trị cơ sở dữ liệu
  - Quản trị mạng và bảo mật
  - Phân tích thiết kế hệ thống
• Cơ hội việc làm:
  - Lập trình viên
  - Kỹ sư phần mềm
  - Quản trị viên hệ thống
  - Chuyên viên phân tích dữ liệu"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhCongNgheDaPhuongTien(Action):
    def name(self) -> Text:
        return "nganh_cong_nghe_da_phuong_tien/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Công nghệ đa phương tiện:
• Các chuyên ngành:
  - Phát triển ứng dụng đa phương tiện
  - Thiết kế đa phương tiện
• Kiến thức và kỹ năng:
  - Thiết kế đồ họa
  - Lập trình ứng dụng đa phương tiện
  - Sản xuất nội dung số
  - Xử lý hình ảnh và âm thanh
• Cơ hội việc làm:
  - Chuyên viên thiết kế đồ họa
  - Lập trình viên multimedia
  - Chuyên viên sản xuất nội dung số
  - Giám đốc sáng tạo"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhAnToanThongTin(Action):
    def name(self) -> Text:
        return "nganh_an_toan_thong_tin/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành An toàn thông tin:
• Các chuyên ngành:
  - Bảo mật hệ thống
  - An ninh mạng
  - Quản trị an toàn dữ liệu
• Kiến thức và kỹ năng:
  - Bảo mật và mã hóa
  - Phát hiện và phòng ngừa tấn công
  - Quản lý rủi ro an ninh mạng
  - Điều tra số và ứng cứu sự cố
• Cơ hội việc làm:
  - Chuyên gia bảo mật
  - Kỹ sư an ninh mạng
  - Chuyên viên điều tra số
  - Quản trị viên bảo mật"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhQuanTriKinhDoanh(Action):
    def name(self) -> Text:
        return "nganh_quan_tri_kinh_doanh/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Quản trị kinh doanh:
• Các chuyên ngành:
  - Quản trị Marketing
  - Quản trị doanh nghiệp
  - Thương mại điện tử
• Kiến thức và kỹ năng:
  - Quản trị doanh nghiệp
  - Chiến lược kinh doanh
  - Marketing và bán hàng
  - Quản lý dự án
• Cơ hội việc làm:
  - Giám đốc điều hành
  - Quản lý dự án
  - Chuyên viên tư vấn
  - Khởi nghiệp kinh doanh"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhMarketing(Action):
    def name(self) -> Text:
        return "nganh_marketing/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Marketing:
• Các chuyên ngành:
  - Internet Marketing
  - Truyền thông Marketing
  - Phân tích dữ liệu Marketing số
• Kiến thức và kỹ năng:
  - Truyền thông và quảng cáo
  - Quản trị thương hiệu
  - Phân tích dữ liệu marketing
  - Chiến lược tiếp thị số
• Cơ hội việc làm:
  - Giám đốc marketing
  - Chuyên viên quảng cáo
  - Quản lý thương hiệu
  - Chuyên gia phân tích dữ liệu"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhKeToan(Action):
    def name(self) -> Text:
        return "nganh_ke_toan/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Kế toán:
• Các chuyên ngành:
  - Kế toán quốc tế
  - Kiểm toán
  - Kế toán doanh nghiệp
• Kiến thức và kỹ năng:
  - Kế toán tài chính
  - Kiểm toán và phân tích
  - Quản trị tài chính
  - Thuế và pháp luật
• Cơ hội việc làm:
  - Kế toán trưởng
  - Kiểm toán viên
  - Chuyên viên tư vấn thuế
  - Phân tích tài chính"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhKyThuatDieuKhienTuDong(Action):
    def name(self) -> Text:
        return "nganh_ky_thuat_dieu_khien_tu_dong/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Kỹ thuật Điều khiển và Tự động hóa:
• Các chuyên ngành:
  - Điều khiển và Tự động hóa
  - Rô bốt và Trí tuệ nhân tạo
• Kiến thức và kỹ năng:
  - Thiết kế hệ thống điều khiển
  - Tự động hóa công nghiệp
  - Lập trình PLC
  - Ứng dụng AI trong Rô bốt
• Cơ hội việc làm:
  - Kỹ sư tự động hóa
  - Chuyên gia AI và Rô bốt
  - Kỹ sư điều khiển
  - Quản lý dự án công nghiệp"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhCongNgheIot(Action):
    def name(self) -> Text:
        return "nganh_cong_nghe_iot/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Công nghệ Internet vạn vật (IoT):
• Các lĩnh vực chuyên sâu:
  - Kết nối thiết bị thông minh
  - Cảm biến và thu thập dữ liệu
  - Phân tích dữ liệu lớn
• Kiến thức và kỹ năng:
  - Thiết kế hệ thống IoT
  - Lập trình nhúng
  - Xử lý dữ liệu thời gian thực
  - Bảo mật IoT
• Cơ hội việc làm:
  - Kỹ sư IoT
  - Chuyên gia phân tích dữ liệu
  - Kỹ sư phát triển hệ thống
  - Chuyên gia tích hợp hệ thống"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhCnttChatLuongCao(Action):
    def name(self) -> Text:
        return "nganh_cntt_chat_luong_cao/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Công nghệ thông tin – Chất lượng cao:
• Các chuyên ngành:
  - Công nghệ phần mềm
  - Trí tuệ nhân tạo
• Đặc điểm chương trình:
  - Đào tạo theo chuẩn quốc tế
  - Giảng dạy bằng tiếng Anh
  - Thực tập tại doanh nghiệp lớn
• Kiến thức và kỹ năng:
  - Phát triển phần mềm nâng cao
  - Machine Learning và AI
  - Big Data và Cloud Computing
• Cơ hội việc làm:
  - Kỹ sư phần mềm cao cấp
  - Chuyên gia AI/ML
  - Kiến trúc sư phần mềm
  - Quản lý dự án công nghệ"""
        dispatcher.utter_message(text=text)
        return []

class ActionNganhMarketingChatLuongCao(Action):
    def name(self) -> Text:
        return "nganh_marketing_chat_luong_cao/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Ngành Marketing – Chất lượng cao:
• Chuyên ngành chính:
  - Digital Marketing
• Đặc điểm chương trình:
  - Đào tạo theo chuẩn quốc tế
  - Giảng dạy bằng tiếng Anh
  - Thực hành với doanh nghiệp
• Kiến thức và kỹ năng:
  - Tiếp thị số chuyên sâu
  - Quản lý thương hiệu
  - Truyền thông đa phương tiện
  - Phân tích dữ liệu marketing
• Cơ hội việc làm:
  - Giám đốc Marketing số
  - Chuyên gia SEO/SEM
  - Quản lý chiến dịch số
  - Chuyên gia content marketing"""
        dispatcher.utter_message(text=text)
        return []

class ActionCoVanHocTap(Action):
    def name(self) -> Text:
        return "co_van_hoc_tap/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Cố vấn học tập là người hỗ trợ sinh viên trong quá trình học tập và rèn luyện:
• Hướng dẫn đăng ký môn học, lập kế hoạch học tập
• Tư vấn định hướng nghề nghiệp, chọn nơi thực tập, đề tài khóa luận
• Theo dõi tình hình học tập, điểm rèn luyện, hỗ trợ giải quyết khó khăn
• Hỗ trợ liên hệ gia đình, bảo vệ quyền lợi sinh viên
• Giải đáp thắc mắc về quy chế, quy định đào tạo
Sinh viên nên chủ động liên hệ với cố vấn học tập khi cần hỗ trợ về học tập, định hướng nghề nghiệp hoặc các vấn đề cá nhân liên quan đến quá trình học tại trường."""
        dispatcher.utter_message(text=text)
        return []

class ActionFaqBieuMauDanhSach(Action):
    def name(self) -> Text:
        return "faq_bieu_mau_danh_sach/response"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        text = """Danh sách biểu mẫu thường dùng cho sinh viên:
• Đơn xin nghỉ học (nghỉ ốm, nghỉ việc riêng, bảo lưu)
• Đơn xin xác nhận (xác nhận sinh viên, bảng điểm, thực tập)
• Đơn học vụ (đăng ký tốt nghiệp, phúc khảo, hoãn thi)
• Đơn hành chính (làm lại thẻ, đổi chỗ ở KTX, rút hồ sơ)
• Đơn xin chuyển ngành, đơn xin miễn giảm học phí
• Đơn xin cấp bảng điểm, đơn xác nhận hoàn thành chương trình
Bạn có thể tải các biểu mẫu này tại website trường hoặc nhận trực tiếp tại phòng CTSV, phòng Đào tạo hoặc văn phòng khoa."""
        dispatcher.utter_message(text=text)
        return []

class ActionAnswerFromDB(Action):

    def name(self) -> Text:
        return "action_answer_from_database"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        try:
            # intent hiện tại (ví dụ: "kenh_thong_tin_chinh_thuc", "y_nghia_logo", ...)
            intent_name = tracker.latest_message['intent'].get('name')
            
            if not intent_name:
                dispatcher.utter_message(text="Xin lỗi, không thể xác định được ý định của bạn.")
                return []

            conn = mysql.connector.connect(
                host=os.getenv("DB_HOST", "localhost"),
                port=int(os.getenv("DB_PORT", "3306")),
                user=os.getenv("DB_USER", "root"),
                password=os.getenv("DB_PASSWORD", ""),
                database=os.getenv("DB_NAME", "ChatboxDb"),
            )
            cursor = conn.cursor()

            # Truy vấn: tìm answer theo intent (MucLuc trong bảng question)
            query = """
                SELECT a.NoiDungDapAn
                FROM answer a
                JOIN question q ON a.IdQuestion = q.Id
                WHERE q.MucLuc = %s
                """

            cursor.execute(query, (intent_name,))
            results = cursor.fetchall()
            
            if results:
                for row in results:
                    dispatcher.utter_message(text=row[0])
            else:
                dispatcher.utter_message(text="Xin lỗi, mình chưa có thông tin cho chủ đề này.")
                
        except Error as e:
            print(f"Lỗi MySQL: {e}")
            dispatcher.utter_message(text="Xin lỗi, có lỗi xảy ra khi truy cập cơ sở dữ liệu.")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")
            dispatcher.utter_message(text="Xin lỗi, có lỗi xảy ra khi xử lý yêu cầu của bạn.")
        finally:
            # Đảm bảo đóng kết nối
            try:
                if 'cursor' in locals():
                    cursor.close()
                if 'conn' in locals():
                    conn.close()
            except:
                pass

        return []