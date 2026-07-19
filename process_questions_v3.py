#!/usr/bin/env python3
"""Process and combine all question markdown files - Version 4 with FE files."""

import re
import os
from pathlib import Path

# List of all question files to process (PT + FE)
QUESTION_FILES = [
    # PT files
    "PT/18_mln122_q2_2_1514/18_mln122_q2_2_1514_questions.md",
    "PT/19_mln122_q2_3_1515/19_mln122_q2_3_1515_questions.md",
    "PT/20_mln122_q2_4_1531/20_mln122_q2_4_1531_questions.md",
    "PT/21_mln122_q2_5_2912/21_mln122_q2_5_2912_questions.md",
    "PT/28_mln122_q2_1_2187/28_mln122_q2_1_2187_questions.md",
    "PT/29_mln122_q1_6_1452/29_mln122_q1_6_1452_questions.md",
    "PT/30_mln122_q1_5_2835/30_mln122_q1_5_2835_questions.md",
    "PT/31_mln122_q1_3_1436/31_mln122_q1_3_1436_questions.md",
    "PT/32_mln122_q1_4_1437/32_mln122_q1_4_1437_questions.md",
    "PT/33_mln122_q1_1_1430/33_mln122_q1_1_1430_questions.md",
    "PT/34_mln122_sp_2025_bl3_quiz1_3799/34_mln122_sp_2025_bl3_quiz1_3799_questions.md",
    "PT/35_mln122_q2_6_2215/35_mln122_q2_6_2215_questions.md",
    "PT/36_mln122_sp_2025_bl3_quiz2_3830/36_mln122_sp_2025_bl3_quiz2_3830_questions.md",
    "Quiz/37_mln122_q1_su_2025_3942/37_mln122_q1_su_2025_3942_questions.md",
    # FE files
    "FE/0_mln122_sp_2025_re_3734/0_mln122_sp_2025_re_3734_questions.md",
    "FE/1_mln122_su25_c1_final_exam_4330/1_mln122_su25_c1_final_exam_4330_questions.md",
    "FE/2_mln122_su25_re_half2_4611/2_mln122_su25_re_half2_4611_questions.md",
    "FE/3_mln122_sp_2025_block_5_2_3870/3_mln122_sp_2025_block_5_2_3870_questions.md",
    "FE/4_mln122_sp_2025_block_5_1_3840/4_mln122_sp_2025_block_5_1_3840_questions.md",
    "FE/5_mln122_sp_2025_fe_3637/5_mln122_sp_2025_fe_3637_questions.md",
    "FE/6_mln122_su25_b5_1_466423_4931/6_mln122_su25_b5_1_466423_4931_questions.md",
    "FE/7_mln122_fa25_c1fe_5338/7_mln122_fa25_c1fe_5338_questions.md",
    "FE/8_mln122_su25_c2_final_exam_4341/8_mln122_su25_c2_final_exam_4341_questions.md",
    "FE/9_mln122_sp_2024_fe_1658/9_mln122_sp_2024_fe_1658_questions.md",
    "FE/10_mln122_sp_2024_re_1728/10_mln122_sp_2024_re_1728_questions.md",
    "FE/11_mln122_fa_2024_fe_c1_3030/11_mln122_fa_2024_fe_c1_3030_questions.md",
    "FE/12_mln122_fa_2024_fe_c2_3031/12_mln122_fa_2024_fe_c2_3031_questions.md",
    "FE/13_mln122_su_2024_fe_2402/13_mln122_su_2024_fe_2402_questions.md",
    "FE/14_mln122_fa_2024_re_3104/14_mln122_fa_2024_re_3104_questions.md",
    "FE/15_mln122_fa_2023_fe_1028/15_mln122_fa_2023_fe_1028_questions.md",
    "FE/16_mln122_su_2023_block_5_2_748/16_mln122_su_2023_block_5_2_748_questions.md",
    "FE/17_mln122_su_2023_block_5_1_727/17_mln122_su_2023_block_5_1_727_questions.md",
    "FE/22_mln122_fa_2023_feb5_1280/22_mln122_fa_2023_feb5_1280_questions.md",
    "FE/23_mln122_re_su_2023_560/23_mln122_re_su_2023_560_questions.md",
    "FE/24_mln122_fe_su_2023_350/24_mln122_fe_su_2023_350_questions.md",
    "FE/25_mln122_fe_su_2023_ver_2_467/25_mln122_fe_su_2023_ver_2_467_questions.md",
    "FE/26_mln122_sp_2023_fe_199/26_mln122_sp_2023_fe_199_questions.md",
    "FE/27_mln122_su_2023_2_65/27_mln122_su_2023_2_65_questions.md",
]

MANUAL_QUESTIONS = [
    # From PT/18 - Q2
    ("Quan điểm \"đổi mới phải luôn luôn quán triệt quan điểm \"dân là gốc\" vì lợi ích của nhân dân, dựa vào nhân dân, phát huy vai trò làm chủ, tinh thần trách nhiệm, sức sáng tạo và mọi người lực của nhân dân; phát huy sức mạnh đại đoàn kết dân tộc\" được đưa ra trong đại hội nào?",
     {"A": "Đại hội đảng X", "B": "Đại hội đảng XI", "C": "Đại hội đảng XII", "D": "Đại hội đảng XIII"}, "D"),

    ("Những ngành nào sẽ được nhà nước tư sản đầu tư thay cho giai cấp tư sản tư nhân?",
     {"A": "Những ngành phải mất chi phí đầu tư lớn, thu hồi vốn chậm nhưng lợi nhuận cao", "B": "Những ngành phải mất chi phí đầu tư không lớn, tuy nhiên thu hồi vốn nhanh và lợi nhuận cao", "C": "Những ngành phải mất chi phí đầu tư lớn, thu hồi vốn nhanh nhưng lợi nhuận ít", "D": "Những ngành phải mất chi phí đầu tư lớn tuy nhiên thu hồi vốn chậm và lợi nhuận ít"}, "B"),

    ("Lợi nhuận có nguồn gốc từ:",
     {"A": "Lao động quá khứ", "B": "Lao động không được trả công", "C": "Lao động phức tạp", "D": "Lao động giản đơn"}, "B"),

    ("Những biểu hiện của độc quyền nhà nước trong chủ nghĩa tư bản là:",
     {"A": "Sự kết hợp về nhân sự giữa tổ chức độc quyền cũng với nhà nước; sự hình thành, phát triển của sở hữu nhà nước; sự điều tiết kinh tế của nhà nước tư sản", "B": "Sự kết hợp nhân sự giữa tổ chức độc quyền cũng với nhà nước; sự hình thành, phát triển của sở hữu nhà nước", "C": "Sự kết hợp về nhân sự giữa tổ chức độc quyền với nhà nước; sự điều tiết kinh tế của nhà nước tư sản", "D": "Sự kết hợp về nhân sự giữa tổ chức độc quyền cùng với nhà nước; sự hình thành, phát triển của sở hữu nhà nước; sự điều tiết kinh tế đối ngoại của nhà nước tư sản"}, "A"),

    ("Nhận định \"tự do cạnh tranh để ra tập trung sản xuất và sự tập trung sản xuất này, phát triển tới một mức độ nhất định, lại dẫn tới độc quyền\" là của ai?",
     {"A": "C.Mác", "B": "V.I.Lênin", "C": "Ph.Ăngghen", "D": "A.Smith"}, "A"),

    ("Các luận điểm dưới đây, luận điểm nào sai?",
     {"A": "Các Phương thức sản xuất trước CNTB bóc lột sản phẩm thặng dư trực tiếp", "B": "Bóc lột sản phẩm thặng dư chỉ có ở CNTB", "C": "Sản xuất giá trị thặng dư tuyệt đối là hình thái chung nhất của sản xuất giá trị thặng dư", "D": "Giá trị thặng dư có nguồn gốc từ lao động sống"}, "B"),

    ("Xuất khẩu tư bản được coi là đặc điểm của:",
     {"A": "Phương thức sản xuất tư bản chủ nghĩa", "B": "Chủ nghĩa tư bản giai đoạn tự do cạnh tranh", "C": "Chủ nghĩa tư bản giai đoạn độc quyền", "D": "Phương thức sản xuất phong kiến"}, "C"),

    ("Nguyên nhân của bản chất khủng hoảng kinh tế TBCN là",
     {"A": "Bất ngờ mâu thuẫn của bản chất của CNTB", "B": "Do sản xuất không có kế hoạch", "C": "Do chạy theo lợi nhuận", "D": "Do cạnh tranh gay gắt"}, "A"),

    ("Trong nền kinh tế thị trường định hướng xã hội chủ nghĩa ở Việt Nam, vai trò của kinh tế nhà nước và kinh tế tư nhân đó là",
     {"A": "Kinh tế tư nhân giữ vai trò chủ đạo, kinh tế nhà nước giữ vai trò là một động lực quan trọng", "B": "Kinh tế nhà nước giữ vai trò chủ đạo, kinh tế tư nhân giữ vai trò là một động lực quan trọng", "C": "Kinh tế tư nhân giữ vai trò then chốt, kinh tế nhà nước giữ vai trò quyết định", "D": "Kinh tế nhà nước giữ vai trò quyết định, kinh tế tư nhân giữ vai trò là một động lực quan trọng"}, "D"),

    ("Khi sử dụng hàng hóa sức lao động sẽ tạo ra:",
     {"A": "Giá trị mới - giá trị bản thân nó", "B": "Giá trị sử dụng mới > giá trị sử dụng bản thân nó", "C": "Giá trị mới > giá trị bản thân nó", "D": "Giá trị mới < giá trị bản thân nó"}, "C"),

    ("Các yếu tố duới đây, yếu tố nào không thuộc tư bản bất biến?",
     {"A": "Sức lao động", "B": "Kết cấu hạ tầng sản xuất", "C": "Máy móc, thiết bị, nhà xưởng", "D": "Nguyên vật liệu"}, "A"),

    ("Cơ chế kinh tế của CNTB độc quyền nhà nước gồm:",
     {"A": "Cơ chế thị trường, độc quyền tư nhân và sự can thiệp của nhà nước", "B": "Cơ chế thị trường và độc quyền tư nhân", "C": "Cơ chế thị trường, các nhà tài phiệt và sự điều tiết của nhà nước", "D": "Cơ chế thị trường tự do"}, "A"),

    ("Tư bản tài chính có nguồn gốc từ đâu?",
     {"A": "Quá trình độc quyền hàng hoá trong thương nghiệp và ngân hàng", "B": "Quá trình độc quyền hàng hoá trong thương nghiệp và công nghiệp", "C": "Quá trình độc quyền hàng hoá trong công - nông - thương", "D": "Quá trình độc quyền hàng hoá trong công nghiệp và ngân hàng"}, "A"),

    ("Đại hội nào của Đảng Cộng sản Việt Nam đề cập đến sự cần thiết đổi mới cơ chế quản lý kinh tế?",
     {"A": "Đại hội đảng VII", "B": "Đại hội đảng VI", "C": "Đại hội đảng VIII", "D": "Đại hội đảng V"}, "A"),

    ("Chế độ tham dự của tư bản tài chính được thiết lập do:",
     {"A": "Lợi tức", "B": "Số cổ phiếu khống chế", "C": "Lợi nhuận", "D": "Cổ tức"}, "B"),

    ("Chọn các ý không đúng về sản phẩm và hàng hoá",
     {"A": "Không phải mọi sản phẩm đều là hàng hoá", "B": "Mọi sản phẩm đều là kết quả của sản xuất", "C": "Mọi sản phẩm đều là hàng hoá", "D": "Mọi hàng hoá đều là sản phẩm"}, "C"),

    ("Bóc lột giá trị thặng dư tương đối là hình thức",
     {"A": "Tăng thời gian lao động", "B": "Rút ngắn thời gian lao động cần thiết và thời gian lao động thặng dư", "C": "Rút ngắn thời gian lao động thặng dư", "D": "Tăng cường độ lao động"}, "B"),

    ("Xuất khẩu tư bản là gì?",
     {"A": "Mang tư bản đầu tư ở nước ngoài để sản xuất giá trị thặng dư tại nước ngoài sở tại", "B": "Đặc điểm của chủ nghĩa tư bản tự do cạnh tranh", "C": "Mang hàng hóa ra nước ngoài để thực hiện giá trị của hàng hóa", "D": "Mang tư bản ra nước ngoài mua nguyên nhiên vật liệu sản xuất"}, "A"),

    ("Mức độ giàu có của xã hội phụ thuộc chủ yếu vào:",
     {"A": "Tài nguyên thiên nhiên", "B": "Trình độ khoa học công nghệ", "C": "Khối lượng sản phẩm thặng dư", "D": "Lao động"}, "C"),

    ("Xét về bản chất, thì lợi ích kinh tế được hiểu là:",
     {"A": "Quan hệ xã hội mang tính lịch sử", "B": "Quan hệ kinh tế xã hội", "C": "Quan hệ chính trị mang tính lợi ích", "D": "Quan hệ sản xuất"}, "A"),

    # From PT/19 - Q2
    ("Chọn ý đúng về quan hệ cung - cầu đối với giá trị, giá cả:",
     {"A": "Có ảnh hưởng tới giá cả thị trường", "B": "Chỉ quyết định đến giá cả và có ảnh hưởng đến giá trị", "C": "Quyết định giá trị và giá cả hàng hoá", "D": "Không ảnh hưởng đến giá cả"}, "B"),

    ("Tăng NSLĐ và tăng cường độ lao động giống nhau ở:",
     {"A": "Đều làm giá trị đơn vị hàng hoá giảm", "B": "Đều làm tăng số sản phẩm sản xuất ra trong một đơn vị thời gian", "C": "Đều làm tăng lượng lao động hao phí trong 1 đơn vị thời gian", "D": "Đều làm giá trị hàng hoá không đổi"}, "B"),

    ("Công cụ quản lý vĩ mô của nhà nước trong nền kinh tế thị trường định hướng xã hội chủ nghĩa là?",
     {"A": "Hệ thống các chính sách kinh tế và xã hội", "B": "Thuế, kinh tế tư nhân, kinh tế tập thể", "C": "Kế hoạch và thị trường, hệ thống pháp luật, các công cụ tài chính-tiền tệ, công cụ điều tiết kinh tế đối ngoại", "D": "Kế hoạch và thị trường, kinh tế tư nhân, quản lý tiền tệ"}, "C"),

    ("Hình thức độc quyền nào thống nhất việc sản xuất, tiêu thụ, tài vụ đều do một ban quản trị quản lý?",
     {"A": "Cartel", "B": "Consortium", "C": "Syndicate", "D": "Trust"}, "D"),

    ("Trong những trường hợp nào sau đây của hao phí lao động cá biệt, trường hợp nào không đáp ứng yêu cầu của quy luật giá trị?",
     {"A": "Hao phí lao động cá biệt < hao phí lao động xã hội cần thiết", "B": "Hao phí lao động cá biệt > hao phí lao động xã hội cần thiết", "C": "Hao phí lao động cá biệt = hao phí lao động xã hội cần thiết", "D": "Hao phí lao động cá biệt ≤ hao phí lao động xã hội cần thiết"}, "B"),

    ("Trong các yếu tố sau đây, yếu tố nào được xác định là thực thể giá trị của hàng hóa?",
     {"A": "Lao động giản đơn", "B": "Lao động cụ thể", "C": "Lao động phức tạp", "D": "Lao động trừu tượng"}, "B"),

    ("Phân công lao động xã hội",
     {"A": "Không dẫn đến sự hình thành tư bản độc quyền", "B": "Là một trong những nguyên nhân hình thành chủ nghĩa tư bản độc quyền", "C": "Là một trong những nguyên nhân hình thành chủ nghĩa tư bản độc quyền nhà nước", "D": "Nguyên nhân hình thành chủ nghĩa tư bản"}, "B"),

    ("Chức năng tiền tệ là:",
     {"A": "Phương tiện lưu thông; phương tiện trao đổi; phương tiện cất trữ; tiền tệ, thước đo giá trị", "B": "Phương tiện lưu thông; phương tiện thanh toán; phương tiện mua bán; tiền tệ thế giới, thước đo giá trị", "C": "Phương tiện lưu thông; phương tiện thanh toán; phương tiện cất trữ; thước đo giá trị", "D": "Phương tiện lưu thông; phương tiện thanh toán; phương tiện cất trữ; tiền tệ thế giới, thước đo giá trị"}, "B"),

    ("Một trong những đặc điểm chủ yếu của bất kỳ xã hội nào lấy thị trường làm phương tiện có tính cơ sở để phân phối các nguồn lực kinh tế là:",
     {"A": "Có hệ thống pháp quy kiện toàn và sự quản lý kinh tế, giáo dục của Nhà nước", "B": "Có hệ thống pháp quy kiện toàn và sự quản lý vĩ mô của Nhà nước", "C": "Có hệ thống pháp quy kiện toàn và sự quản lý văn hóa xã hội của Nhà nước", "D": "Có hệ thống pháp quy kiện toàn và sự quản lý vi mô của Nhà nước"}, "B"),

    ("Nhận định \"tự do cạnh tranh để ra tập trung sản xuất và sự tập trung sản xuất này, phát triển tới một mức độ nhất định, lại dẫn tới độc quyền\" là của",
     {"A": "C.Mác", "B": "Ph.Ăngghen", "C": "V.I.Lênin", "D": "A.Smith"}, "C"),

    ("Chọn phương án sai: Lý do để Việt Nam hoàn thiện thể chế kinh tế thị trường định hướng xã hội chủ nghĩa là",
     {"A": "Do thể chế kinh tế thị trường định hướng xã hội chủ nghĩa chưa hoàn thiện", "B": "Do đảng cộng sản lãnh đạo", "C": "Hệ thống thể chế chưa đầy đủ", "D": "Hệ thống thể chế còn kém hiệu lực, hiệu quả, thiếu các yếu tố thị trường và các loại thị trường"}, "B"),

    ("Tích lũy tư bản dẫn đến:",
     {"A": "Hình thành chủ nghĩa tư bản", "B": "Hình thành chủ nghĩa tư bản độc quyền", "C": "Hình thành chủ nghĩa tư bản độc quyền nhà nước", "D": "Hình thành chủ nghĩa xã hội"}, "B"),

    ("Giá trị thặng dư tương đối được hiểu là giá trị thặng dư có được do:",
     {"A": "Tăng sản lượng, làm rút ngắn thời gian lao động cần thiết, từ đó làm tăng thời gian lao động thặng dư", "B": "Tăng năng suất lao động, làm rút ngắn thời gian lao động thặng dư, từ đó làm tăng thời gian lao động cần thiết", "C": "Tăng năng suất lao động, làm rút ngắn thời gian lao động cần thiết, từ đó làm tăng thời gian lao động thặng dư", "D": "Tăng cường độ lao động, làm rút ngắn thời gian lao động cần thiết, từ đó làm tăng thời gian lao động thặng dư"}, "C"),

    ("Lợi nhuận là:",
     {"A": "Hình thức biến tướng của giá trị thặng dư", "B": "Hình thức biến tướng của kết quả sản xuất", "C": "Hình thức biến tướng của chi phí sản xuất", "D": "Doanh thu trừ chi phí"}, "A"),

    ("Chủ nghĩa tư bản độc quyền được xem là:",
     {"A": "Một hình thái kinh tế xã hội", "B": "Một phương thức sản xuất", "C": "Một giai đoạn phát triển của phương thức sản xuất tư bản chủ nghĩa", "D": "Thời kỳ quá độ đi lên chủ nghĩa xã hội"}, "C"),

    ("Nguyên nhân trực tiếp dẫn tới sự hình thành của các tổ chức độc quyền đó là:",
     {"A": "Sự lớn mạnh của các công ty, doanh nghiệp", "B": "Tích lũy tư bản", "C": "Sự thỏa hiệp của các doanh nghiệp với nhau", "D": "Tích tụ và tập trung sản xuất ở mức độ cao"}, "D"),

    ("Có mấy nguyên nhân chính dẫn đến sự hình thành độc quyền nhà nước trong chủ nghĩa tư bản?",
     {"A": "Ba nguyên nhân", "B": "Sáu nguyên nhân", "C": "Năm nguyên nhân", "D": "Bốn nguyên nhân"}, "B"),

    # From PT/20 - Q2
    ("Lượng giá trị của đơn vị hàng hoá thay đổi:",
     {"A": "Tỷ lệ nghịch với năng suất lao động, không phụ thuộc vào cường độ lao động", "B": "Tỷ lệ thuận với năng suất lao động", "C": "Tỷ lệ nghịch với cường độ lao động", "D": "Không thay đổi"}, "A"),

    ("Sự hình thành độc quyền dựa trên các nguyên nhân nào sau đây?",
     {"A": "Sự phát triển của quan hệ sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng", "B": "Sự phát triển của phương thức sản xuất tư bản chủ nghĩa thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng", "C": "Sự phát triển của lực lượng sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng trong sự phát triển của một quốc gia", "D": "Sự phát triển của lực lượng sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng"}, "B"),

    ("Kinh tế thị trường được hiểu là:",
     {"A": "Có cùng bản chất với kinh tế hàng hóa", "B": "Là sản phẩm riêng của chủ nghĩa tư bản", "C": "Tồn tại chủ quan trong thời kỳ quá độ lên chủ nghĩa xã hội", "D": "Do chủ nghĩa tư bản sinh ra"}, "B"),

    ("Đối tượng lao động trong kinh tế chính trị được hiểu là:",
     {"A": "Các vật có trong tự nhiên", "B": "Những vật dùng để truyền dẫn sức lao động của con người", "C": "Những vật mà lao động của con người tác động vào nhằm thay đổi nó cho phù hợp với mục đích của con người", "D": "Các phương án trả lời đều đúng"}, "C"),

    ("Mô hình kinh tế thị trường định hướng xã hội chủ nghĩa ở nước ta được chính thức nêu ra ở Đại hội nào của Đảng Cộng sản Việt Nam?",
     {"A": "Đại hội VIII", "B": "Đại hội VI", "C": "Đại hội IX", "D": "Đại hội X"}, "C"),

    ("Lượng giá trị hàng hóa nhiều hay ít, cao hay thấp, được xác định như thể nào?",
     {"A": "Xác định bằng thời gian lao động giản đơn, trung bình xã hội cần thiết", "B": "Xác định bằng thời gian lao động xã hội cần thiết", "C": "Xác định bằng thời gian lao động giản đơn", "D": "Xác định bằng thời gian lao động cá biệt"}, "A"),

    ("Giá trị sử dụng phản ánh:",
     {"A": "Tính chất xã hội của hàng hóa", "B": "Cả tính chất tư nhân và tính chất xã hội của hàng hóa", "C": "Tính chất tư nhân của hàng hóa", "D": "Giá trị trao đổi"}, "B"),

    ("Hoàn thiện hệ thống luật pháp, cơ chế, chính sách cho hoạt động và phát triển lành mạnh của thị trường chứng khoán, tăng tính minh bạch chống các giao dịch phi pháp, các hành vi rửa tiền là thuộc về:",
     {"A": "Hoàn thiện thể chế về sở hữu và các thành phần kinh tế, loại hình doanh nghiệp và các tổ chức sản xuất kinh doanh", "B": "Hoàn thiện thể chế đảm bảo đồng bộ các yếu tố thị trường và phát triển đồng bộ các loại thị trường", "C": "Hoàn thiện thể chế và vai trò lãnh đạo của Đảng", "D": "Thống nhất nhận thức về nền kinh tế thị trường định hướng XHCN"}, "B"),

    ("Liên kết các doanh nghiệp theo cùng một ngành là theo hình thức:",
     {"A": "Liên kết ngang", "B": "Liên kết dọc", "C": "Cả liên kết dọc và liên kết ngang", "D": "Mọi liên kết khác"}, "A"),

    ("Vai trò của các bộ phận tư bản trong chu chuyển tư bản được xác định trong phạm trù:",
     {"A": "Tư bản cố định và lưu thông tư bản", "B": "Tư bản tài chính và tư bản công nghiệp", "C": "Tư bản cố định và tư bản lưu động", "D": "Tư bản bất biến và tư bản lưu động"}, "C"),

    ("Quan hệ về tỷ lượng trong trao đổi giữa các hàng hóa với nhau do cái gì quy định?",
     {"A": "Do quan hệ cung - cầu", "B": "Do giá trị nội tại của hàng hóa", "C": "Do ngẫu nhiên", "D": "Do tính hữu ích của hàng hóa"}, "B"),

    ("Giá trị cá biệt của hàng hoá do:",
     {"A": "Hao phí lao động của ngành quyết định", "B": "Hao phí lao động cá biệt của người sản xuất nhiều hàng hoá quyết định", "C": "Hao phí lao động cá biệt của người sản xuất quyết định", "D": "Thị trường quyết định"}, "C"),

    ("Tỷ suất giá trị thặng dư là:",
     {"A": "Tỷ lệ phần trăm giữa lượng tư bản bất biến với tư bản khả biến", "B": "Tỷ lệ phần trăm giữa lượng giá trị thặng dư với tư bản khả biến", "C": "Tỷ lệ phần trăm giữa lượng giá trị thặng dư với tư bản bất biến", "D": "Tỷ lệ phần trăm giữa lượng sản phẩm thặng dư với tư bản khả biến"}, "B"),

    ("\"Tư bản tài chính là kết quả của sự hợp nhất giữa tư bản ngân hàng của một số ít ngân hàng độc quyền lớn nhất, với tư bản của những liên minh độc quyền các nhà công nghiệp.\" Câu nói trên của ai?",
     {"A": "V.I Lênin", "B": "C.Mác", "C": "Hồ Chí Minh", "D": "Ph.Ăngghen"}, "B"),

    ("Trong quy luật giá trị thì sản xuất và trao đổi hàng hóa phải dựa trên:",
     {"A": "Cơ sở của hao phí lao động phức tạp cần thiết", "B": "Cơ sở của hao phí lao động cá biệt cần thiết", "C": "Cơ sở của hao phí lao động giản đơn cần thiết", "D": "Cơ sở của hao phí lao động xã hội cần thiết"}, "D"),

    ("Tư duy của Đảng về kinh tế thị trường là:",
     {"A": "Có thể và không cần thiết sử dụng kinh tế thị trường để xây dựng chủ nghĩa xã hội ở nước ta", "B": "Kinh tế thị trường là cái riêng có của chủ nghĩa tư bản", "C": "Không thể và không cần thiết sử dụng kinh tế thị trường để xây dựng chủ nghĩa xã hội ở nước ta", "D": "Có thể và cần thiết sử dụng kinh tế thị trường để xây dựng chủ nghĩa xã hội ở nước ta"}, "D"),

    # From PT/21 - Q2
    ("Trong cùng một thời gian lao động khi số lượng sản phẩm tăng lên còn giá trị một đơn vị hàng hoá và các điều khác không thay đổi thì đó là kết quả của:",
     {"A": "Tăng cường độ lao động", "B": "Tăng NSLĐ", "C": "Của cả tăng NSLĐ và tăng CĐLĐ", "D": "Các phương án trả lời đều sai"}, "A"),

    ("Tỷ lệ giữa lao động phức tạp và lao động giản đơn tăng lên có ảnh hưởng như thế nào đến lượng giá trị được tạo ra trong một đơn vị thời gian?",
     {"A": "Tăng lên", "B": "Giữ nguyên không thay đổi", "C": "Giảm xuống", "D": "Tăng lên nhưng phải gắn với tiến bộ công nghệ"}, "B"),

    ("Quá trình sản xuất là sự kết hợp của các yếu tố:",
     {"A": "Sức lao động với đối tượng lao động và tư liệu lao động", "B": "Lao động với đối tượng lao động và tư liệu lao động", "C": "Sức lao động với công cụ lao động", "D": "Lao động với tư liệu sản xuất"}, "A"),

    ("Hàng hóa sức lao động khác hàng hóa thông thường ở chỗ:",
     {"A": "Khi sử dụng nó sẽ tạo ra một lượng giá trị nhỏ hơn giá trị của bản thân nó", "B": "Khi sử dụng nó sẽ có khả năng tạo ra một lượng giá trị mới lớn hơn giá trị của bản thân nó", "C": "Khi sử dụng nó sẽ tạo ra một lượng giá trị bằng giá trị của bản thân nó", "D": "Các phương án trả lời đều sai"}, "B"),

    ("Tuần hoàn của tư bản công nghiệp là sự thống nhất của những hình thái tuần hoàn nào sau đây?",
     {"A": "Tư bản sản xuất và tư bản hàng hóa; Tư bản lưu thông", "B": "Tư bản sản xuất và tư bản cho vay, Tư bản tiền tệ", "C": "Tư bản sản xuất và tư bản hàng hóa, Tư bản tiền tệ", "D": "Tư bản trao đổi và tư bản hàng hóa, Tư bản tiền tệ"}, "C"),

    ("Lao động giản đơn với lao động phức tạp là:",
     {"A": "Hai lao động giống nhau", "B": "Cùng một lao động", "C": "Hai lao động khác nhau", "D": "Hai công việc khác nhau"}, "C"),

    ("Tư bản bất biến (c) và tư bản khả biến (v) thuộc phạm trù tư bản nào?",
     {"A": "Tư bản tiền tệ", "B": "Tư bản sản xuất", "C": "Tư bản hàng hoá", "D": "Tư bản cho vay"}, "B"),

    ("Nguồn gốc chính của lợi nhuận độc quyền cao xuất phát từ đâu?",
     {"A": "Lao động không công của công nhân làm việc ở các xí nghiệp ngoài độc quyền", "B": "Giá trị thặng dư của các nhà tư bản vừa và nhỏ bị mất đi do thua thiệt về quá trình cạnh tranh", "C": "Lao động thặng dư và lao động tất yếu của người sản xuất vừa và nhỏ", "D": "Lao động của công nhân làm việc trong các xí nghiệp độc quyền"}, "C"),

    ("Bản chất của độc quyền nhà nước trong chủ nghĩa tư bản là:",
     {"A": "Sự kết hợp tổ chức độc quyền tư nhân và nhà nước tư sản", "B": "Nhà nước tư sản can thiệp vào kinh tế, chỉ phối độc quyền", "C": "Các tổ chức độc quyền phụ thuộc vào nhà nước", "D": "Nhằm duy trì lợi ích của nhà nước tư bản"}, "A"),

    ("Chọn câu sai khi nói về kinh tế thị trường:",
     {"A": "Kinh tế thị trường đối lập với kinh tế tự nhiên", "B": "Kinh tế thị trường đối lập với các chế độ xã hội", "C": "Kinh tế thị trường là thành tựu chung của nhân loại", "D": "Kinh tế thị trường phát triển mạnh nhất trong xã hội chủ nghĩa tư bản"}, "B"),

    ("Đại hội nào đã xác định kinh tế thị trường định hướng xã hội chủ nghĩa là \"một kiểu tổ chức kinh tế vừa tuân theo quy luật của kinh tế thị trường vừa dựa trên cơ sở và chịu sự dẫn dắt chỉ phối bởi các nguyên tắc và bản chất của chủ nghĩa xã hội?\"",
     {"A": "Đại hội Đảng toàn quốc lần thứ VI", "B": "Đại hội Đảng toàn quốc lần thứ VII", "C": "Đại hội Đảng toàn quốc lần thứ VIII", "D": "Đại hội Đảng toàn quốc lần thứ IX"}, "A"),

    # From PT/28 - Q1
    ("Kinh tế thị trường đã có mấy mống từ trong xã hội nào?",
     {"A": "Phong kiến", "B": "Chiếm hữu nô lệ", "C": "Tư bản chủ nghĩa", "D": "Xã hội chủ nghĩa"}, "B"),

    ("Sức lao động là:",
     {"A": "Khả năng lao động, được tiêu dùng trong quá trình sản xuất", "B": "Toàn bộ thể lực và trí lực trong một con người đang sống và được vận dụng để sản xuất ra giá trị sử dụng nào đó", "C": "Lao động của con người", "D": "Các phương án trả lời đều đúng"}, "B"),

    ("Sự phát triển đại công nghiệp cơ khí ở Anh bắt đầu từ:",
     {"A": "Các ngành công nghiệp nhẹ", "B": "Các ngành công nghiệp nặng", "C": "Các ngành công nghiệp chế tạo máy", "D": "Ngành dệt"}, "B"),

    ("Lượng tỷ suất lợi nhuận là:",
     {"A": "Luôn luôn nhỏ hơn tỷ suất giá trị thặng dư", "B": "Luôn luôn nhỏ hơn giá trị thặng dư", "C": "Luôn luôn lớn hơn tỷ suất giá trị thặng dư", "D": "Luôn luôn bằng tỷ suất giá trị thặng dư"}, "A"),

    ("Hình thức tổ chức và cơ chế thống trị của tư bản tài chính trong CNTB ngày nay thay đổi là do:",
     {"A": "Nhiều ngành mới ra đời với những quan hệ sản xuất mới", "B": "Sự điều tiết của nhà nước", "C": "Mục đích thu lợi nhuận độc quyền", "D": "Lực lượng sản xuất phát triển, nhiều ngành mới xuất hiện"}, "B"),

    ("Quan điểm về hoàn thiện thế chế thị trường định hướng xã hội chủ nghĩa là:",
     {"A": "Chủ động, tích cực các vấn đề lý luận và thực tiễn, đồng thời nâng cao năng lực lãnh đạo của Đảng, hiệu lực quản lý của Nhà nước", "B": "Tất cả phương án trên", "C": "Đảm bảo tính đồng bộ giữa các bộ phận cấu thành của các thể chế kinh tế, giữa các yếu tố thị trường và các loại thị trường", "D": "Kế thừa có chọn lọc thành tựu phát triển kinh tế thị trường của nhân loại và kinh nghiệm tổng kết từ thực tiễn đổi mới ở nước ta; nhận thức đầy đủ, tôn trọng và vận dụng đúng đắn các quy luật khách quan của kinh tế thị trường"}, "B"),

    ("Về kinh tế, xuất khẩu tư bản nhà nước thường hướng vào:",
     {"A": "Ngành công nghệ mới", "B": "Ngành có vốn chu chuyển nhanh", "C": "Ngành kết cấu hạ tầng", "D": "Ngành tiêu dùng"}, "C"),

    ("Về kinh tế, xuất khẩu tư bản nhà nước nhằm mục đích:",
     {"A": "Tạo môi trường thuận lợi cho xuất khẩu tư bản tư nhân", "B": "Tạo điều kiện cho các nước nhập khẩu tư bản phát triển", "C": "Khống chế kinh tế các nước nhập khẩu tư bản", "D": "Thu lợi nhuận cao"}, "A"),

    ("Những nhân tố chủ yếu ảnh hưởng tới tỷ suất lợi tức là:",
     {"A": "Quan hệ cung cầu của tư bản cho vay; tỷ lệ phân chia lợi nhuận thành lợi tức và lợi nhuận của chủ doanh nghiệp", "B": "Tỷ suất lợi nhuận bình quân; quan hệ cung cầu của tư bản cho vay; tỷ lệ phân chia lợi nhuận thành lợi tức và lợi nhuận của chủ doanh nghiệp", "C": "Tỷ suất lợi nhuận bình quân; tỷ lệ phân chia lợi nhuận thành lợi tức, lợi nhuận của chủ doanh nghiệp", "D": "Tỷ suất lợi nhuận bình quân, quan hệ cung cầu của tư bản cho vay"}, "B"),

    ("Các tổ chức độc quyền hình thành trên cơ sở:",
     {"A": "Liên kết bên ngoài và liên kết bên trong", "B": "Liên kết dọc và liên kết ngang", "C": "Liên kết tự giác và liên kết tự phát", "D": "Sáp nhập và mua lại"}, "A"),

    ("Nhận định nào sau đây là sai?",
     {"A": "Consortium là hình thức tổ chức độc quyền theo liên kết dọc", "B": "Trust là tổ chức độc quyền cao hơn Syndicate", "C": "Các tổ chức độc quyền mở rộng ra nhiều ngành khác nhau là phát triển theo kiểu liên kết dọc", "D": "Các nhà tư bản tham gia Cartel vẫn độc lập về sản xuất nhưng mất độc lập về lưu thông"}, "C"),

    # From PT/29 - Q1
    ("Tỷ suất giá trị thặng dư (m') phản ánh điều gì?",
     {"A": "Chỉ cho nhà tư bản biết nơi đầu tư có lợi", "B": "Hiệu quả của tư bản", "C": "Trình độ bóc lột của tư bản đối với công nhân làm thuê", "D": "Khả năng bị bóc lột của người công nhân làm thuê cho nhà tư bản"}, "C"),

    ("Sản xuất giá trị thặng dư là quy luật kinh tế:",
     {"A": "Tuyệt đối của chủ nghĩa xã hội", "B": "Tuyệt đối của chủ nghĩa tư bản", "C": "Tuyệt đối của doanh nghiệp tư bản", "D": "Của các chế độ phong kiến"}, "B"),

    ("Trong nền sản xuất hàng hóa ngày nay, hình thành những hàng hóa có yếu tố khác với hàng hóa thông thường. Đặc trưng của chúng là:",
     {"A": "Có giá trị, có thể trao đổi, mua bán nhưng không do hao phí lao động trực tiếp tạo ra", "B": "Có giá trị, có giá cả, có thể trao đổi, mua bán nhưng không do hao phí lao động trực tiếp tạo ra", "C": "Có giá trị sử dụng, có giá trị, có thể trao đổi, mua bán nhưng không do hao phí lao động trực tiếp tạo ra", "D": "Có giá trị sử dụng, có giá cả, có thể trao đổi, mua bán nhưng không do hao phí lao động trực tiếp tạo ra"}, "D"),

    ("Những nhân tố nào ảnh hưởng đến quy mô của tích lũy tư bản?",
     {"A": "Trình độ năng suất lao động; trình độ bóc lột sức lao động; sự chênh lệch ngày càng tăng giữa tư bản sử dụng và tư bản đã tiêu dùng; quy mô của tư bản ứng trước", "B": "Trình độ năng suất lao động; trình độ bóc lột sức lao động; sự chênh lệch ngày càng tăng giữa tư bản sử dụng và tư bản đã tiêu dùng", "C": "Sự chênh lệch ngày càng tăng giữa tư bản sử dụng và tư bản đã tiêu dùng; quy mô của tư bản ứng trước, trình độ bóc lột sức lao động", "D": "Cường độ lao động; trình độ bóc lột sức lao động; sự chênh lệch ngày càng tăng giữa tư bản sử dụng và tư bản đã tiêu dùng; quy mô của tư bản ứng trước"}, "A"),

    ("Cạnh tranh giữa các ngành xảy ra khi có sự khác nhau về:",
     {"A": "Tỷ suất lợi nhuận", "B": "Cung cầu các loại hàng hoá", "C": "Giá trị thặng dư siêu ngạch", "D": "Quy mô sản xuất"}, "A"),

    ("Hệ thống lý luận kinh tế chính trị đầu tiên nghiên cứu về sản xuất tư bản chủ nghĩa là:",
     {"A": "Kinh tế chính trị cổ điển", "B": "Chủ nghĩa trọng nông", "C": "Chủ nghĩa trọng thương", "D": "Kinh tế chính trị cổ điển Anh"}, "C"),

    ("Hàng hóa sức lao động ra đời phải dựa trên:",
     {"A": "Ba điều kiện", "B": "Hai điều kiện", "C": "Một điều kiện", "D": "Bốn điều kiện"}, "B"),

    ("Tính hai mặt của lao động sản xuất hàng hóa là:",
     {"A": "Lao động giản đơn, lao động phức tạp", "B": "Lao động cụ thể, lao động trừu tượng", "C": "Lao động tư nhân, lao động xã hội", "D": "Lao động trực tiếp, lao động gián tiếp"}, "B"),

    ("Mâu thuẫn cơ bản của sản xuất hàng hóa là gì?",
     {"A": "Mâu thuẫn giữa lao động tư nhân và lao động xã hội", "B": "Mâu thuẫn giữa lao động cụ thể và lao động trừu tượng", "C": "Mâu thuẫn giữa giá trị và giá cả hàng hóa", "D": "Mâu thuẫn giữa giá trị sử dụng và giá trị"}, "A"),

    ("Khi tăng cường độ lao động sẽ xảy ra các trường hợp dưới đây. Trường hợp nào dưới đây là đúng?",
     {"A": "Số lượng hàng hoá làm ra trong một đơn vị thời gian tăng", "B": "Năng suất lao động thay đổi", "C": "Giá trị 1 đơn vị hàng hoá tăng lên", "D": "Thời gian lao động giảm"}, "A"),

    ("Công thức chung của tư bản là:",
     {"A": "T - H - T", "B": "T - H - T'", "C": "H - T - H", "D": "T' - H - T"}, "B"),

    ("Lao động trừu tượng tạo ra:",
     {"A": "Giá trị sử dụng của hàng hóa", "B": "Giá trị trao đổi của hàng hóa", "C": "Giá trị của hàng hóa", "D": "Giá trị thặng dư"}, "C"),

    ("Trên phương diện kinh tế chính trị tái sản xuất là:",
     {"A": "Là sự khôi phục lại sản xuất", "B": "Là quá trình sản xuất liên tục", "C": "Là quá trình sản xuất được lặp đi lặp lại và phục hồi không ngừng", "D": "Là sự mở rộng sản xuất"}, "C"),

    ("Hàng hóa là gì?",
     {"A": "Là những vật để thỏa mãn nhu cầu tiêu dùng của con người", "B": "Là những vật có giá trị sử dụng cao", "C": "Là hết thảy những vật, những thứ thỏa mãn nhu cầu tiêu dùng của con người và chúng được sản xuất ra để trao đổi, buôn bán", "D": "Là những vật mà trên thị trường luôn khan hiếm"}, "C"),

    ("Kinh tế chính trị cổ điển Anh được hình thành và phát triển trong thời kỳ nào?",
     {"A": "Từ nửa đầu thể kỷ XIX", "B": "Từ cổ đại đến thế kỷ XVII", "C": "Từ cuối thế kỷ XVIII đến nửa đầu thế kỷ XIX", "D": "Từ nửa cuối thế kỷ XVII đến nửa đầu thế kỷ XVIII"}, "C"),

    ("Giá trị sử dụng của hàng hóa là:",
     {"A": "Giá trị trao đổi của nó", "B": "Mức độ khan hiếm của nó", "C": "Công dụng của nó", "D": "Giá cả của nó"}, "C"),

    ("Sự tách biệt về mặt kinh tế giữa các chủ thể sản xuất xuất hiện dựa trên cơ sở nào?",
     {"A": "Sự tách biệt về vai trò sản xuất", "B": "Sự tách biệt về tổ chức sản xuất", "C": "Sự tách biệt về phân phối sản phẩm", "D": "Sự tách biệt về quyền sở hữu"}, "D"),

    ("Ai là người được Mác coi là sáng lập ra kinh tế chính trị tư sản cổ điển?",
     {"A": "David Ricardo", "B": "Adam Smith", "C": "William Petty", "D": "Thomas Mun"}, "B"),

    # From PT/30 - Q1
    ("Quy luật kinh tế cơ bản của chủ nghĩa tư bản là:",
     {"A": "Quy luật đấu tranh giai cấp", "B": "Quy luật giá trị", "C": "Quy luật quan hệ sản xuất phù hợp với lực lượng sản xuất", "D": "Quy luật giá trị thặng dư"}, "D"),

    ("Chọn các ý đúng về tăng năng suất lao động và tăng cường độ lao động:",
     {"A": "Tăng năng suất lao động làm cho số sản phẩm làm ra trong một đơn vị thời gian tăng lên, còn giá trị 1 đơn vị hàng hoá thay đổi", "B": "Tăng cường độ lao động làm cho số sản phẩm làm ra trong 1 đơn vị thời gian tăng lên, còn giá trị 1 đơn vị hàng hoá không thay đổi", "C": "Tăng năng suất lao động dựa trên cơ sở cải tiến kỹ thuật, nâng cao trình độ tay nghề người lao động, còn tăng cường độ lao động thuần túy là tăng lượng lao động hao phí trong 1 đơn vị thời gian", "D": "Các phương án trả lời đều đúng"}, "D"),

    ("Trên quan điểm kinh tế chính trị Mác- Lênin, nguyên nhân làm cho khoa học kỹ thuật càng phát triển là do:",
     {"A": "Nhu cầu vật chất của con người ngày càng phong phú và đa dạng", "B": "Giá trị sử dụng của hàng hóa luôn thay đổi, làm nhu cầu của con người ngày càng đa dạng", "C": "Thị trường hàng hóa ngày càng phong phú với nhiều loại hình thị trường mới ra đời", "D": "Sự phát triển của lực lượng sản xuất"}, "A"),

    ("Phương hướng cơ bản, lâu dài để tăng sản phẩm xã hội?",
     {"A": "Tăng năng suất lao động", "B": "Tăng cường độ lao động", "C": "Kéo dài thời gian lao động", "D": "Mở rộng quy mô sản xuất và nâng cao trình độ khoa học công nghệ"}, "D"),

    ("Thuật ngữ \"kinh tế - chính trị\" được sử dụng lần đầu tiên vào năm nào?",
     {"A": "1615", "B": "1616", "C": "1617", "D": "1618"}, "A"),

    ("Điểm khác biệt giữa dịch vụ và hàng hóa thông thường đó là?",
     {"A": "Dịch vụ không thể cất trữ", "B": "Dịch vụ phục vụ cho người khác", "C": "Dịch vụ nhằm đáp ứng nhu cầu của khách hàng", "D": "Dịch vụ có tính thời điểm"}, "A"),

    ("Để làm rõ vai trò của các bộ phận tư bản trong việc tạo ra giá trị thặng dư, tư bản được chia thành:",
     {"A": "Tư bản độc quyền và tư bản nhà nước", "B": "Tư bản bất biến và tư bản khả biến", "C": "Tư bản cố định và tư bản lưu động", "D": "Tư bản sản xuất và tư bản lưu thông"}, "B"),

    ("Kinh tế chính trị Mác - Lênin có những chức năng nào?",
     {"A": "Chức năng nhận thức, chức năng thực tiễn, chức năng tư tưởng, chức năng khoa học", "B": "Chức năng nhận thức, chức năng thực tiễn, chức năng khoa học, chức năng phương pháp luận", "C": "Chức năng thực tiễn, chức năng tư tưởng, chức năng dự báo, chức năng phương pháp luận", "D": "Chức năng nhận thức, chức năng thực tiễn, chức năng tư tưởng, chức năng phương pháp luận"}, "D"),

    ("Nguồn gốc của tích lũy tư bản là:",
     {"A": "Giá trị của hàng hóa", "B": "Giá trị thặng dư", "C": "Giá trị của hàng hóa sức lao động", "D": "Lợi nhuận"}, "B"),

    ("Lượng lợi nhuận có thể là:",
     {"A": "Bằng, hoặc thấp hơn lượng giá trị thặng dư", "B": "Cao hơn hoặc thấp hơn lượng giá trị thặng dư", "C": "Bằng, cao hơn hoặc thấp hơn lượng giá trị thặng dư", "D": "Bằng, hoặc cao hơn lượng giá trị thặng dư"}, "C"),

    ("Nguồn gốc của giá trị thặng dư từ đâu mà có?",
     {"A": "Mua hàng hóa thấp hơn giá trị thật", "B": "Mua hàng hóa cao hơn giá trị thật", "C": "Mua hàng hóa bằng giá trị thật", "D": "Mua được hàng hóa sức lao động"}, "D"),

    # From PT/31 - Q1
    ("Sản xuất hàng hóa ra đời dựa trên:",
     {"A": "Một điều kiện", "B": "Bốn điều kiện", "C": "Hai điều kiện", "D": "Ba điều kiện"}, "C"),

    ("Thế nào là thời gian lao động xã hội cần thiết?",
     {"A": "Là khoảng thời gian do người có trình độ chuyên môn cao quyết định", "B": "Là khoảng thời gian cần thiết để sản xuất ra một loại hàng hóa nhất định trong điều kiện trình độ kỹ thuật trung bình, trình độ khéo léo trung bình và cường độ lao động trung bình", "C": "Là khoảng thời gian sản xuất của tuyệt đại bộ phận hàng hóa", "D": "Là khoảng thời gian trung bình của ngành"}, "B"),

    ("Tích lũy tư bản là:",
     {"A": "Tư bản hóa giá trị thặng dư", "B": "Tư bản hóa tư liệu tiêu dùng", "C": "Tư bản hóa sức lao động", "D": "Tư bản hóa tư liệu sản xuất"}, "A"),

    ("Kinh tế - chính trị Mác - Lênin đã kế thừa và phát triển trực tiếp những thành tựu của:",
     {"A": "Chủ nghĩa trọng thương", "B": "Chủ nghĩa trọng nông", "C": "Kinh tế chính trị tầm thường", "D": "Kinh tế chính trị cổ điển Anh"}, "D"),

    ("Ai là người đầu tiên phát minh ra tính hai mặt của lao động sản xuất hàng hóa: lao động cụ thể và lao động trừu tượng?",
     {"A": "Ph.Ăngghen", "B": "D.Ricardo", "C": "V.I.Lênin", "D": "C.Mác"}, "D"),

    ("Phương pháp sản xuất giá trị thặng dư tuyệt đối và phương pháp sản xuất giá trị thặng dư tương đối có điểm nào giống nhau?",
     {"A": "Đều làm giảm giá trị sức lao động của công nhân", "B": "Đều làm cho công nhân tốn sức lao động nhiều hơn", "C": "Đều làm tăng tỷ suất giá trị thặng dư", "D": "Đều làm tăng thời gian lao động"}, "C"),

    ("Vì sao hàng hóa có hai thuộc tính là giá trị và giá trị sử dụng?",
     {"A": "Vì có lao động giản đơn và lao động phức tạp", "B": "Vì nhu cầu trong trao đổi hàng hóa", "C": "Vì lao động sản xuất hàng hóa có tính hai mặt là: lao động cụ thể và lao động trừu tượng", "D": "Vì có lao động quá khứ và lao động sống"}, "C"),

    ("Yếu tố quyết định đến giá cả hàng hoá là:",
     {"A": "Giá trị sử dụng của hàng hoá", "B": "Quan hệ cung cầu về hàng hoá", "C": "Giá trị của hàng hoá", "D": "Thị trường"}, "C"),

    ("Thị trường được hiểu là:",
     {"A": "Tổng hòa những quan hệ kinh tế", "B": "Tổng hòa những quan hệ lợi ích", "C": "Tổng hòa các quan hệ trao đổi", "D": "Tổng hòa những quan hệ xã hội"}, "C"),

    ("Quy luật giá trị có tác dụng:",
     {"A": "Các phương án trả lời đều đúng", "B": "Điều tiết sản xuất và lưu thông hàng hoá", "C": "Cải tiến kỹ thuật, tăng năng suất lao động và phân hoá những người sản xuất", "D": "Phân phối thu nhập"}, "A"),

    ("Tư bản khả biến là:",
     {"A": "Bộ phận gián tiếp để tạo ra giá trị thặng dư", "B": "Bộ phận trực tiếp để tạo ra sản phẩm thặng dư", "C": "Bộ phận trực tiếp để tạo ra giá trị sử dụng", "D": "Bộ phận trực tiếp để tạo ra giá trị thặng dư"}, "D"),

    # From PT/32 - Q1
    ("Những đóng góp to lớn của kinh tế chính trị cổ điển Anh vào lý luận kinh tế chính trị của nhân loại đó là:",
     {"A": "Khái quát đúng mục đích của chủ nghĩa tư bản là lợi nhuận", "B": "Rút ra kết luận giá trị là do hao phí lao động tạo ra", "C": "Rút ra được bản chất bóc lột của chủ nghĩa tư bản", "D": "Luận giải về nhiều phạm trù kinh tế như giá trị, sản phẩm ròng, tư bản, tiền lương"}, "D"),

    ("Khối lượng giá trị thặng dư được tính bằng công thức nào?",
     {"A": "M = m × t", "B": "M = m' × v'", "C": "M = m × v", "D": "M = v × c"}, "C"),

    ("Muốn tăng giá trị của một đơn vị hàng hóa cần phải:",
     {"A": "Tăng năng suất lao động", "B": "Các phương án trả lời đều sai", "C": "Tăng cường độ lao động", "D": "Cả A và C"}, "B"),

    ("Lợi nhuận có nguồn gốc từ:",
     {"A": "Lao động không được trả công", "B": "Lao động quá khứ", "C": "Lao động phức tạp", "D": "Lao động giản đơn"}, "A"),

    ("Cơ sở chung của quan hệ trao đổi giữa các hàng hóa là gì?",
     {"A": "Là hao phí lao động kết tinh trong hàng hóa", "B": "Là công dụng của hàng hóa", "C": "Là sự khan hiếm của hàng hóa", "D": "Là nhu cầu của sự tiêu dùng"}, "A"),

    # From PT/33 - Q1
    ("Bản chất tiền tệ là gì?",
     {"A": "Là hàng hoá đặc biệt, làm vật ngang giá cho các hàng hoá khác, thể hiện lao động xã hội kết tĩnh trong hàng hoá", "B": "Phản ánh quan hệ kinh tế giữa những người sản xuất hàng hoá với nhau", "C": "Là phương tiện lưu thông", "D": "Tất cả các phương án"}, "D"),

    ("Thuật ngữ \"kinh tế - chính trị\" được sử dụng lần đầu tiên vào năm nào?",
     {"A": "1615", "B": "1617", "C": "1616", "D": "1618"}, "A"),

    ("Sự phát triển các hình thái giá trị bao gồm:",
     {"A": "Hình thái giá trị mở rộng (đầy đủ); hình thái giá trị chung; hình thái tiền tệ", "B": "Hình thái giá trị ngẫu nhiên, hình thái giá trị chung, hình thái tiền tệ", "C": "Hình thái giá trị ngẫu nhiên; hình thái giá trị thu hẹp; hình thái giá trị chung; hình thái tiền tệ", "D": "Hình thái giá trị ngẫu nhiên; hình thái giá trị mở rộng (đầy đủ); hình thái giá trị chung; hình thái tiền tệ"}, "D"),

    ("Các phương thức sản xuất nối tiếp nhau trong lịch sử theo trình tự nào?",
     {"A": "Cộng sản nguyên thuỷ - chiếm hữu nô lệ - phong kiến - tư bản - chủ nghĩa cộng sản", "B": "Chiếm hữu nô lệ - cộng sản nguyên thuỷ - phong kiến - tư bản - chủ nghĩa cộng sản", "C": "Cộng sản nguyên thuỷ - phong kiến - chiếm hữu nô lệ - tư bản - chủ nghĩa cộng sản", "D": "Phong kiến - chiếm hữu nô lệ - cộng sản nguyên thuỷ - tư bản - chủ nghĩa cộng sản"}, "A"),

    ("Tiền tệ ra đời là do nhu cầu:",
     {"A": "Nhu cầu lưu thông tiền tệ", "B": "Nhu cầu sản xuất hàng hóa và trao đổi hàng hóa", "C": "Nhu cầu sản xuất giá trị", "D": "Nhu cầu lưu thông hàng hóa"}, "B"),

    ("Nguồn gốc của giá trị hàng hóa được tạo ra từ đâu?",
     {"A": "Từ sản xuất", "B": "Cả sản xuất và lưu thông", "C": "Từ những kết quả của sự phát minh", "D": "Từ lưu thông"}, "A"),

    # From PT/34 - Quiz 1
    ("Tiền công trong tư bản chủ nghĩa là gì?",
     {"A": "Giá trị của lao động", "B": "Sự trả công cho lao động", "C": "Giá cả của hàng hóa sức lao động", "D": "Giá trị sức lao động"}, "D"),

    ("Khối lượng giá trị thặng dư phản ánh điều gì?",
     {"A": "Phản ánh giá cả hàng hóa sản xuất được", "B": "Phản ánh giá cả hàng hóa sức lao động", "C": "Phản ánh quy mô giá trị thặng dư thu được", "D": "Phản ánh trình độ khai thác sức lao động làm thuê"}, "C"),

    ("Về nội dung, quy luật giá trị đòi hỏi sản xuất và lưu thông hàng hóa phải dựa trên cơ sở nào?",
     {"A": "Tương quan cung cầu hàng hóa", "B": "Hao phí lao động xã hội cần thiết", "C": "Thời gian lao động cá biệt", "D": "Hao phí lao động cá biệt"}, "B"),

    ("Theo quan điểm của kinh tế chính trị Mác - Lênin, nếu gạt giá trị sử dụng hay tính có ích của các sản phẩm sang một bên thì điều gì lý giải cho việc hai hàng hóa có thể trao đổi được với nhau?",
     {"A": "Chúng cùng là sản phẩm của lao động", "B": "Có lượng thời gian hao phí lao động xã hội cần thiết để sản xuất ra chúng bằng nhau", "C": "Chúng đáp ứng được nhu cầu của 2 bên trao đổi", "D": "Có lượng hao phí vật tư kỹ thuật bằng nhau"}, "B"),

    ("Hình thái đầu tiên của giá trị là gì?",
     {"A": "Hình thái đầy đủ hay mở rộng", "B": "Hình thái tiền tệ", "C": "Hình thái giản đơn hay ngẫu nhiên", "D": "Hình thái chung của giá trị"}, "C"),

    ("Tại sao người ta chọn tiền vàng, bạc làm vật ngang giá chung thay vì các hàng hóa cụ thể?",
     {"A": "Vì nó dễ vận chuyển", "B": "Vì nó thuần nhất, dễ chia nhỏ", "C": "Vì nó có giá trị", "D": "Vì nó dễ bảo quản"}, "C"),

    ("Lợi nhuận bình quân được hình thành bởi cơ chế nào?",
     {"A": "Cạnh tranh nội bộ ngành", "B": "Cạnh tranh giữa các ngành", "C": "Tích lũy tư bản", "D": "Tác động cung cầu trên thị trường"}, "B"),

    ("Giá trị của hàng hoá được quyết định bởi yếu tố nào?",
     {"A": "Nguyên liệu tạo thành hàng hóa", "B": "Sự khan hiếm của hàng hoá", "C": "Công dụng của hàng hoá", "D": "Lao động trừu tượng của người sản xuất kết tĩnh trong hàng hoá"}, "D"),

    ("Máy móc có vai trò gì trong quá trình sản xuất giá trị thặng dư?",
     {"A": "Là điều kiện cần thiết cho việc tạo ra giá trị thăng dư", "B": "Là yếu tố quyết định tạo ra giá trị thăng dư", "C": "Là nguồn gốc tạo ra giá trị thăng dư", "D": "Cùng với sức lao động tạo ra giá trị thăng dư"}, "A"),

    ("Căn cứ vào đâu để phân loại thị trường thành thị trường tư liệu tiêu dùng và thị trường tư liệu sản xuất?",
     {"A": "Đối tượng mua bán cụ thể trên thị trường", "B": "Phạm vi các quan hệ trên thị trường", "C": "Tính chất và cơ chế vận hành của thị trường", "D": "Tính chất của các yếu tố được trao đổi, mua bán"}, "A"),

    ("Số tiền trội ra lớn hơn sau quá trình lưu thông tư bản chủ nghĩa được gọi là gì?",
     {"A": "Giá trị sử dụng", "B": "Giá trị siêu ngạch", "C": "Giá trị của hàng hóa", "D": "Giá trị thặng dư"}, "D"),

    ("Giá trị của hàng hóa sức lao động do các bộ phận nào hợp thành?",
     {"A": "Giá trị tư liệu sinh hoạt cần thiết để tái sản xuất ra sức lao động", "B": "Giá trị những tư liệu sinh hoạt cần thiết để nuôi con người lao động", "C": "Giá trị đầu tư máy móc để người lao động sử dụng", "D": "Phí tổn đào tạo người lao động"}, "A"),

    ("Giá trị mới tạo ra trong quá trình sản xuất tư bản chủ nghĩa do yếu tố nào tạo ra?",
     {"A": "Lao động trừu tượng của công nhân", "B": "Tư bản lưu động", "C": "Tư bản khả biến", "D": "Lao động cụ thể của công nhân"}, "A"),

    ("Trong thời cổ đại, các tư tưởng kinh tế thường xuất hiện ở đâu?",
     {"A": "Trong kinh thánh của nhà thờ", "B": "Trong tác phẩm triết học, luận lý", "C": "Trong thần thoại", "D": "Trong lý luận của các nhà kinh tế học"}, "B"),

    ("Dựa vào căn cứ nào để chia tư bản ra thành tư bản cố định và tư bản lưu động?",
     {"A": "Phương thức chu chuyển giá trị của tư bản sản xuất vào giá trị sản phẩm", "B": "Sự thay đổi về lượng trong quá trình sản xuất", "C": "Tốc độ chu chuyển chung của tư bản", "D": "Vai trò các bộ phận tư bản trong quá trình sản xuất giá trị thặng dư"}, "A"),

    ("Ai là người đầu tiên đưa ra thuật ngữ khoa học \"Kinh tế chính trị\"?",
     {"A": "Autoine de Montchrétien", "B": "William Petty", "C": "Francois Quesney", "D": "Tomas Mun"}, "A"),

    ("Để sản xuất giá trị thặng dư tuyệt đối nhà tư bản phải làm gì?",
     {"A": "Giảm độ dài của thời gian lao động tất yếu trong điều kiện độ dài ngày lao động không đổi", "B": "Giảm thời gian lao động thặng dư và tăng thời gian lao động tất yếu", "C": "Kéo dài độ dài ngày lao động đồng thời tăng thời gian lao động tất yếu lên tương ứng", "D": "Kéo dài độ dài ngày lao động vượt quá thời gian lao động tất yếu trong khi năng suất lao động, giá trị sức lao động và thời gian lao động tất yếu không đổi"}, "D"),

    ("Thế nào là lao động giản đơn?",
     {"A": "Là lao động không cần trải qua đào tạo một cách hệ thống, chuyên sâu về chuyên môn, kỹ năng, nghiệp vụ cũng có thể thao tác được", "B": "Là lao động làm ra các hàng hóa chất lượng thấp", "C": "Là lao động làm công việc đơn giản, không cần suy nghĩ", "D": "Là lao động chỉ làm một công đoạn của quá trình tạo ra hàng hoá"}, "A"),

    ("Theo quan điểm của kinh tế chính trị Mác - Lênin thì đâu là phát biểu đúng khi nói về lao động và sức lao động?",
     {"A": "Lao động là hàng hóa", "B": "Sức lao động là hàng hóa", "C": "Lao động và sức lao động đều không phải là hàng hóa", "D": "Lao động và sức lao động đều là hàng hóa"}, "B"),

    ("Căn cứ vào đâu để phân biệt thị trường trong nước và thị trường quốc tế?",
     {"A": "Căn cứ vào đầu vào và đầu ra của sản xuất", "B": "Căn cứ vào mục đích sử dụng hàng hóa", "C": "Căn cứ vào tính chất và cơ chế vận hành của thị trường", "D": "Căn cứ vào phạm vi hoạt động"}, "D"),

    ("Độ dài ngày lao động bao gồm thời gian nào?",
     {"A": "Thời gian lao động tất yếu", "B": "Thời gian lao động thặng dư", "C": "Thời gian lao động cần thiết", "D": "Thời gian lao động phức tạp"}, "B"),

    ("Tiền công là gì?",
     {"A": "Là giá cả của hàng hóa được sản xuất ra", "B": "Là giá cả của hàng hóa sức lao động", "C": "Là giá trị của hàng hóa sức lao động", "D": "Là giá trị sử dụng của hàng hóa sức lao động"}, "B"),

    ("Nhân tố nào ảnh hưởng đến tỷ suất lợi nhuận?",
     {"A": "Cấu tạo hữu cơ của tư bản", "B": "Tỷ suất giá trị thặng dư", "C": "Cung cầu hàng hóa trên thị trường", "D": "Tốc độ chu chuyển của tư bản"}, "B"),

    ("Khái niệm nào dùng để đề cập đến việc đầu tư tư bản ra nước ngoài nhằm mục đích thu được giá trị thặng dư và các nguồn lợi nhuận khác?",
     {"A": "Xuất khẩu tư bản", "B": "Tập trung tư bản", "C": "Tích tụ tư bản", "D": "Xuất khẩu hàng hóa"}, "A"),

    # From PT/35 - Q2
    ("Chọn ý đúng về tăng cường độ lao động: khi cường độ lao động tăng lên thì:",
     {"A": "Số lượng hàng hoá làm ra trong một đơn vị thời gian tăng lên", "B": "Số lượng lao động hao phí trong thời gian đó không thay đổi", "C": "Giá trị 1 đơn vị hàng hoá giảm đi", "D": "Số lượng hàng hóa làm ra của một người tăng lên"}, "A"),

    ("Trong kinh tế hàng hóa, cạnh tranh có tác dụng:",
     {"A": "Nó làm cho sản xuất thiếu tính nhân văn", "B": "Nó buộc người sản xuất phải thường xuyên năng động, nhạy bén", "C": "Nó làm cho sản xuất mang tính nhân văn hơn", "D": "Nó làm tăng giá cả"}, "B"),

    ("Hàng hóa sức lao động ra đời phải dựa trên:",
     {"A": "Ba điều kiện", "B": "Một điều kiện", "C": "Hai điều kiện", "D": "Bốn điều kiện"}, "C"),

    ("Khoa học kỹ thuật càng phát triển làm cho:",
     {"A": "Giá trị sử dụng của hàng hóa ngày càng phong phú và đa dạng", "B": "Giá trị sử dụng của hàng hóa luôn thay đổi", "C": "Giá trị sử dụng của hàng hóa biến thiên theo thị trường", "D": "Giá trị của hàng hóa ngày càng phong phú và đa dạng với nhiều sản phẩm"}, "A"),

    ("Để tiền biến thành tư bản cần:",
     {"A": "Phải tích lũy một lượng tiền lớn", "B": "Phải tích lũy một lượng tiền lớn; tiền cần phải được đưa vào kinh doanh tư bản với mục đích thu giá trị thặng dư", "C": "Phải tích lũy được một lượng hàng hóa lớn; hàng hóa cần phải được đưa vào kinh doanh tư bản với mục đích thu giá trị thặng dư", "D": "Phải tích lũy được một lượng máy móc lớn; máy móc cần phải được đưa vào kinh doanh tư bản với mục đích thu giá trị thặng dư"}, "B"),

    ("Thế nào là tư bản cho vay?",
     {"A": "Là tư bản hàng hóa mà người chủ của nó nhường cho người khác sử dụng ở trong một thời gian nhất định để thu lợi tức", "B": "Là tư bản tiền tệ mà người chủ của nó nhường cho người khác sử dụng ở trong một thời gian nhất định để thu lợi tức", "C": "Là tư bản tiền tệ mà người chủ của nó nhường cho người khác sử dụng ở trong một thời gian nhất định để thu lợi nhuận", "D": "Là tư bản sản xuất mà người chủ của nó nhường cho người khác sử dụng ở trong một thời gian nhất định để thu lợi tức"}, "B"),

    ("Thời gian chu chuyển của tư bản được hiểu:",
     {"A": "Thời gian sản xuất + thời gian bán hàng", "B": "Thời gian sản xuất + thời gian lưu thông", "C": "Thời gian dự trữ sản xuất + thời gian lưu thông", "D": "Thời gian sản xuất + thời gian tiếp thị"}, "B"),

    ("Học thuyết kinh tế nào của C.Mác được coi là hòn đá tảng?",
     {"A": "Học thuyết giá trị thặng dư", "B": "Học thuyết tiền tệ", "C": "Học thuyết cung cầu", "D": "Học thuyết giá trị"}, "A"),

    ("Phương pháp sản xuất giá trị thặng dư tuyệt đối và phương pháp sản xuất giá trị thặng dư tương đối có điểm nào giống nhau?",
     {"A": "Đều làm tăng tỷ suất giá trị thặng dư", "B": "Đều làm cho công nhân tốn sức lao động nhiều hơn", "C": "Đều làm giảm giá trị sức lao động của công nhân", "D": "Đều làm tăng thời gian lao động"}, "A"),

    ("Xét về bản chất, thì lợi ích kinh tế được hiểu là:",
     {"A": "Quan hệ kinh tế xã hội", "B": "Quan hệ xã hội, mang tính lịch sử", "C": "Quan hệ sản xuất", "D": "Quan hệ chính trị mang tính lợi ích"}, "B"),

    ("Chọn phương án sai: Lý do để Việt Nam hoàn thiện thể chế kinh tế thị trường định hướng xã hội chủ nghĩa là:",
     {"A": "Do thể chế kinh tế thị trường định hướng xã hội chủ nghĩa chưa hoàn thiện", "B": "Hệ thống thể chế chưa đầy đủ", "C": "Hệ thống thể chế còn kém hiệu lực, hiệu quả, thiếu các yếu tố thị trường và các loại thị trường", "D": "Do đảng cộng sản lãnh đạo"}, "D"),

    ("Nguyên nhân trực tiếp dẫn tới sự hình thành của các tổ chức độc quyền đó là:",
     {"A": "Tích lũy tư bản", "B": "Tích tụ và tập trung sản xuất ở mức độ cao", "C": "Sự lớn mạnh của các công ty, doanh nghiệp", "D": "Sự thỏa hiệp của các doanh nghiệp với nhau"}, "B"),

    ("Quan điểm \"đổi mới phải luôn luôn quán triệt quan điểm \"dân là gốc\" vì lợi ích của nhân dân, dựa vào nhân dân, phát huy vai trò làm chủ, tinh thần trách nhiệm, sức sáng tạo và mọi người lực của nhân dân; phát huy sức mạnh đại đoàn kết dân tộc\" được đưa ra trong đại hội nào?",
     {"A": "Đại hội đảng X", "B": "Đại hội đảng XI", "C": "Đại hội đảng XII", "D": "Đại hội đảng XIII"}, "C"),

    ("Sự hình thành độc quyền dựa trên các nguyên nhân nào sau đây?",
     {"A": "Sự phát triển của lực lượng sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng", "B": "Sự phát triển của quan hệ sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng", "C": "Sự phát triển của phương thức sản xuất tư bản chủ nghĩa thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng sự phát triển của hệ thống tín dụng", "D": "Sự phát triển của lực lượng sản xuất thúc đẩy các tổ chức độc quyền; cạnh tranh; khủng hoảng trong sự phát triển của một quốc gia"}, "C"),

    ("Chọn câu sai khi nói về đặc điểm của kinh tế thị trường:",
     {"A": "Kinh tế thị trường là kinh tế hàng hoá phát triển cao", "B": "Kinh tế thị trường lấy khoa học công nghệ hiện đại làm cơ sở", "C": "Kinh tế thị trường chỉ có thể phát triển mạnh ở xã hội phong kiến", "D": "Kinh tế thị trường đạt đến trình độ cao trong CNTB"}, "C"),

    ("Xuất khẩu tư bản được coi là đặc điểm của:",
     {"A": "Phương thức sản xuất phong kiến", "B": "Phương thức sản xuất tư bản chủ nghĩa", "C": "Chủ nghĩa tư bản giai đoạn tự do cạnh tranh", "D": "Chủ nghĩa tư bản giai đoạn độc quyền"}, "D"),

    ("Kinh tế thị trường đã hình thành trong xã hội nào?",
     {"A": "Phong kiến", "B": "Chiếm hữu nô lệ", "C": "Tư bản chủ nghĩa", "D": "Xã hội chủ nghĩa"}, "B"),

    ("Quan điểm về hoàn thiện thể chế thị trường định hướng xã hội chủ nghĩa là:",
     {"A": "Đảm bảo tính đồng bộ giữa các bộ phận cấu thành của các thể chế kinh tế, giữa các yếu tố thị trường và các loại thị trường", "B": "Chủ động, tích cực các vấn đề lý luận và thực tiễn, đồng thời nâng cao năng lực lãnh đạo của Đảng, hiệu lực quản lý của Nhà nước", "C": "Kế thừa có chọn lọc thành tựu phát triển kinh tế thị trường của nhân loại và kinh nghiệm tổng kết từ thực tiễn đổi mới ở nước ta; nhận thức đầy đủ, tôn trọng và vận dụng đúng đắn các quy luật khách quan của kinh tế thị trường", "D": "Tất cả phương án trên"}, "D"),

    ("Một trong những tác động tích cực của độc quyền đối với nền kinh tế đó là:",
     {"A": "Tập trung các nguồn lực trong việc nghiên cứu phát triển và khai thác các tiến bộ của khoa học kỹ thuật", "B": "Tăng sức mua của người tiêu dùng, từ đó nâng cao năng lực cạnh tranh của các tổ chức độc quyền", "C": "Tạo ra sức mạnh về chính trị, quân sự cho các quốc gia phát triển", "D": "Bị chỉ phối bởi các nhóm lợi ích cục bộ từ đó làm gia tăng sự phân hóa giàu nghèo"}, "A"),

    # From PT/36 - Quiz 2
    ("Kinh tế thị trường định hướng xã hội chủ nghĩa ở Việt Nam đang hướng tới điều gì?",
     {"A": "Nâng cao đời sống nhân dân", "B": "Xây dựng cơ sở vật chất - kỹ thuật của chủ nghĩa xã hội", "C": "Phát triển nhiều thành phần kinh tế, trong đó kinh tế tư nhân giữ vai trò chủ đạo", "D": "Phát triển lực lượng sản xuất"}, "B"),

    ("Lý luận về độc quyền, độc quyền nhà nước là của ai?",
     {"A": "Engels", "B": "D.Ricardo", "C": "V.I.Lenin", "D": "Karl Marx"}, "C"),

    ("Các tổ chức độc quyền tư nhân không thể hoặc không muốn đầu tư vào những ngành như thế nào?",
     {"A": "Đầu tư lớn, thu hồi vốn chậm, ít lợi nhuận", "B": "Đầu tư vừa đủ, khả năng sinh lời nhanh, thu được lợi nhuận siêu ngạch", "C": "Đầu tư lớn, có khả năng thu hồi vốn với tỷ suất lợi nhuận cao", "D": "Đầu tư nhỏ, thu hồi vốn nhanh, sinh lợi nhuận siêu ngạch"}, "A"),

    ("Lịch sử thế giới đã chứng minh những nước có nền kinh tế thị trường phát triển nhanh đều là những nước như thế nào?",
     {"A": "Biết phát huy sức mạnh về vốn trong nền kinh tế", "B": "Biết phát huy sức mạnh về trí tuệ trong nền kinh tế", "C": "Biết thỏa mãn được các quan hệ kinh tế với các nước xã hội chủ nghĩa", "D": "Biết mở cửa và hội nhập"}, "D"),

    ("Xét về nội dung kinh tế, đâu là cơ sở, điều kiện của sản xuất?",
     {"A": "Quan hệ phân phối", "B": "Thành phần kinh tế", "C": "Quan hệ quản lý", "D": "Sở hữu"}, "D"),

    ("Đâu được xem là yếu tố quan trọng đảm bảo tính định hướng xã hội chủ nghĩa của nền kinh tế thị trường?",
     {"A": "Mọi chủ thể được quyền sản xuất kinh doanh trong nền kinh tế thị trường", "B": "Nhà nước quản lý nền kinh tế thị trường", "C": "Nhân dân làm chủ trong nền kinh tế thị trường", "D": "Đảng lãnh đạo nền kinh tế thị trường"}, "C"),

    ("Những quy tắc, luật pháp, bộ máy quản lý và cơ chế vận hành nhằm điều chỉnh các hoạt động của con người trong một chế độ xã hội. Đây là khái niệm gì?",
     {"A": "Thể chế chính trị", "B": "Thể chế kinh tế thị trường", "C": "Thể chế kinh tế", "D": "Thể chế"}, "C"),

    ("Trong các nhân tố sau đây, nhân tố nào ảnh hưởng đến quan hệ lợi ích kinh tế?",
     {"A": "Khả năng phân phối của các doanh nghiệp lớn", "B": "Sự can thiệp của \"bàn tay vô hình\" trong nền kinh tế", "C": "Lợi nhuận mà nhà sản xuất thu được trong các hoạt động kinh tế", "D": "Địa vị của chủ thể trong hệ thống quan hệ sản xuất xã hội"}, "D"),

    ("Sở hữu trong độc quyền nhà nước trong chủ nghĩa tư bản là sở hữu tập thể của đối tượng nào?",
     {"A": "Sở hữu của giai cấp tư sản", "B": "Sở hữu của đại đa số nhân dân", "C": "Sở hữu nhà nước", "D": "Sở hữu của tư bản độc quyền"}, "C"),

    ("Lý do cần phải hoàn thiện thể chế kinh tế thị trường định hướng xã hội chủ nghĩa ở Việt Nam là gì?",
     {"A": "Do hệ thống thể chế dù đã đầy đủ các yếu tố thị trường nhưng lại thiếu các loại thị trường", "B": "Do thể chế còn chưa đồng bộ", "C": "Do hệ thống thể chế còn kém hiệu lực, hiệu quả", "D": "Do hệ thống thể chế chưa đầy đủ"}, "A"),

    ("Độc quyền nhà nước trong chủ nghĩa tư bản hình thành nhằm mục đích gì?",
     {"A": "Tăng cường tích lũy trong một lĩnh vực duy nhất là thương nghiệp", "B": "Tiếp tục duy trì, phát triển chủ nghĩa tư bản", "C": "Phục vụ lợi ích của các tổ chức độc quyền tư nhân", "D": "Giảm quy mô tích tụ và tập trung sản xuất"}, "B"),

    ("Xét về sự thống nhất trong các quan hệ lợi ích kinh tế, sản lượng đầu ra và các yếu tố đầu vào đều được thực hiện thông qua yếu tố nào trong nền kinh tế thị trường?",
     {"A": "Thị trường", "B": "Chủ thể kinh tế", "C": "Thành phần kinh tế", "D": "Chính sách của Nhà nước"}, "A"),

    ("Phát triển kinh tế thị trường định hướng xã hội chủ nghĩa ở Việt Nam đã phá vỡ vấn đề nào trong nền kinh tế trước đây?",
     {"A": "Nguyên tắc ngang giá trong thị trường", "B": "Môi trường cạnh tranh", "C": "Kinh tế hỗn hợp", "D": "Tính chất tự cấp, tự túc, lạc hậu"}, "D"),

    ("Xuất khẩu tư bản có thể được thực hiện dưới hình thức nào?",
     {"A": "Thông qua xuất khẩu hàng hóa", "B": "Tài phiệt", "C": "Đầu tư trực tiếp", "D": "Tập đoàn độc quyền"}, "C"),

    ("Dự báo: \"tự do cạnh tranh đẻ ra tập trung sản xuất và sự tập trung sản xuất này, khi phát triển tới một mức độ nhất định, lại dẫn tới độc quyền\" là của ai?",
     {"A": "C.Mác", "B": "A.Smith", "C": "Ph.Ăngghen", "D": "V.I.Lênin"}, "A"),

    ("Theo lý luận của V.I.Lênin, về mặt lịch sử, các hình thức tổ chức độc quyền cơ bản được xếp như thế nào theo thứ tự từ thấp đến cao?",
     {"A": "Cartel, Trust, Consortium, Syndicate", "B": "Cartel, Syndicate, Trust, Consortium", "C": "Consortium, Trust, Cartel, Syndicate", "D": "Consortium, Cartel, Syndicate, Trust"}, "B"),

    ("Dựa vào điều gì mà độc quyền ngân hàng \"cử\" đại diện của mình vào các cơ quan quản lý của độc quyền công nghiệp để theo dõi việc sử dụng tiền vay?",
     {"A": "Dựa vào việc tích tụ, tập trung trong độc quyền ngân hàng", "B": "Dựa vào việc tích tụ, tập trung trong độc quyền công nghiệp", "C": "Dựa vào các quy định của nhà nước về điều kiện cho vay", "D": "Dựa vào địa vị người chủ cho vay"}, "A"),

    ("Xét về biểu hiện mới của độc quyền, sự kết hợp của hàng chục hãng vừa và nhỏ không có sự liên quan trực tiếp về sản xuất hoặc dịch vụ cho sản xuất nhằm thu lợi nhuận từ kinh doanh chứng khoán. Đây là đặc điểm của hình thức tổ chức độc quyền nào?",
     {"A": "Conglomerate", "B": "Syndicate", "C": "Concern", "D": "Trust"}, "A"),

    ("Do chiếm được vị trí độc quyền về sản xuất và tiêu thụ hàng hóa nên các tổ chức độc quyền có thể làm được điều gì?",
     {"A": "Áp đặt giá cả độc quyền", "B": "Áp đặt giá cả cạnh tranh", "C": "Xuất khẩu hàng hóa", "D": "Đầu tư trực tiếp"}, "A"),

    ("Theo quan điểm của Kinh tế chính trị Mác - Lênin, trong nền kinh tế thị trường, ở đâu có hoạt động sản xuất kinh doanh, lao động, ở đó có [1]...và [2]...?",
     {"A": "[1] lợi ích vật chất; [2] lợi ích kinh tế", "B": "[1] quan hệ lợi ích; [2] lợi ích tính thần", "C": "[1] lợi ích tính thần; [2] lợi ích vật chất", "D": "[1] quan hệ lợi ích; [2] lợi ích kinh tế"}, "D"),

    # From Quiz/37
    ("Trong công thức W = c + v + m, hao phí lao động quá khứ là đại lượng nào?",
     {"A": "v", "B": "v + m", "C": "c", "D": "c + v"}, "C"),

    ("Năng suất lao động ảnh hưởng như thế nào đến lượng giá trị hàng hoá?",
     {"A": "Tuỳ theo trường hợp cụ thể mà năng suất lao động có thể làm tăng hoặc giảm lượng giá trị trong 1 đơn vị hàng hoá", "B": "Năng suất lao động tăng thì lượng giá trị hàng hoá trong 1 đơn vị hàng hoá sẽ giảm", "C": "Năng suất lao động tăng thì lượng giá trị trong 1 đơn vị hàng hoá sẽ tăng", "D": "Năng suất lao động không làm thay đổi lượng giá trị trong 1 đơn vị hàng hoá"}, "D"),

    ("Karl Marx đã tạo ra bước nhảy vọt về lý luận khoa học so với D.Ricardo khi phát hiện ra điều gì?",
     {"A": "Giá trị sử dụng của hàng hóa", "B": "Lao động phức tạp của sản xuất hàng hóa", "C": "Giá trị - lao động", "D": "Tính hai mặt của lao động sản xuất hàng hóa"}, "D"),

    ("Thuật ngữ khoa học kinh tế chính trị được xuất hiện ở châu Âu năm 1615 trong tác phẩm nào?",
     {"A": "Lược khảo về kinh tế chính trị", "B": "Của cải của các dân tộc", "C": "Bộ Tư bản", "D": "Chuyên luận về kinh tế chính trị"}, "A"),

    ("C.Mác gọi hàng hoá nào là tư bản giả?",
     {"A": "Thương hiệu, danh tiếng", "B": "Chứng khoán, chứng quyền", "C": "Dịch vụ", "D": "Quyền sử dụng đất"}, "D"),

    ("Lý luận kinh tế chính trị của Mác thuộc dòng nào của lý thuyết kinh tế chính trị sau Adam Smith?",
     {"A": "Dòng lý thuyết thể hiện", "B": "Dòng lý thuyết vi mô", "C": "Dòng lý thuyết khai thác", "D": "Dòng lý thuyết vĩ mô"}, "C"),

    ("Thị trường có sự tham gia của nhà nước được gọi là gì?",
     {"A": "Thị trường có điều tiết", "B": "Thị trường tự do", "C": "Thị trường cạnh tranh hoàn hảo", "D": "Thị trường cạnh tranh không hoàn hảo"}, "A"),

    ("Hình thái đầu tiên của giá trị là gì?",
     {"A": "Hình thái đầy đủ hay mở rộng", "B": "Hình thái giản đơn hay ngẫu nhiên", "C": "Hình thái chung của giá trị", "D": "Hình thái tiền tệ"}, "B"),

    ("Giáo dục, y tế, nhà ở thuộc loại hàng hoá nào?",
     {"A": "Hàng hoá cá nhân", "B": "Đây không phải là hàng hoá", "C": "Hàng hoá khuyến dụng", "D": "Hàng hoá công cộng"}, "C"),

    ("Theo quy luật cung cầu, khi cung > cầu thì giá cả hàng hóa sẽ như thế nào so với giá trị của nó?",
     {"A": "Giá cả vận động ngoài giá trị", "B": "Giá cả bằng giá trị", "C": "Giá cả lớn hơn giá trị", "D": "Giá cả nhỏ hơn giá trị"}, "D"),

    ("Chủ nghĩa trọng nông hướng việc nghiên cứu vào lĩnh vực nào?",
     {"A": "Lĩnh vực công nghiệp", "B": "Lĩnh vực sản xuất", "C": "Lĩnh vực thương nghiệp", "D": "Lĩnh vực tiêu dùng"}, "B"),

    ("Đặc trưng của hàng hóa dịch vụ là gì?",
     {"A": "Là hàng hóa được bày bán trên thị trường", "B": "Quá trình sản xuất đồng thời với quá trình tiêu dùng nó", "C": "Là hàng hóa tồn tại dưới dạng hữu hình", "D": "Là hàng hóa do người nông dân làm ra"}, "B"),

    ("Mâu thuẫn giữa lao động cụ thể và lao động trừu tượng xuất hiện khi nào?",
     {"A": "Khi hao phí lao động cá biệt bằng hao phí lao động xã hội", "B": "Khi hao phí lao động cá biệt cao hơn hao phí lao động xã hội", "C": "Khi hao phí lao động cá biệt chỉ bằng một nửa hao phí lao động xã hội", "D": "Khi hao phí lao động cá biệt nhỏ hơn hao phí lao động xã hội"}, "B"),

    ("Sắp xếp các hình thái của giá trị theo trình tự phát triển từ thấp đến cao?",
     {"A": "Hình thái chung của giá trị, Hình thái giá trị ngẫu nhiên, Hình thái tiền, Hình thái giá trị đầy đủ", "B": "Hình thái giá trị ngẫu nhiên, Hình thái giá trị đầy đủ, Hình thái chung của giá trị, Hình thái tiền", "C": "Hình thái giá trị đầy đủ, Hình thái giá trị ngẫu nhiên, Hình thái tiền, Hình thái chung của giá trị", "D": "Hình thái tiền, Hình thái giá trị ngẫu nhiên, Hình thái giá trị đầy đủ, Hình thái chung của giá trị"}, "B"),

    ("Chủ nghĩa trọng thương gắn với vai trò thống trị nền kinh tế của đối tượng nào?",
     {"A": "Nông dân", "B": "Địa chủ nông nghiệp", "C": "Tư bản thương nghiệp", "D": "Tư bản công nghiệp"}, "C"),

    ("Chủ nghĩa trọng thương đặc biệt coi trọng vai trò hoạt động trong lĩnh vực nào?",
     {"A": "Tiền tệ", "B": "Công nghiệp", "C": "Nông nghiệp", "D": "Lưu thông"}, "D"),

    ("Chủ nghĩa trọng nông ra đời trong khoảng thời gian nào?",
     {"A": "Thế kỷ XVII - XVIII", "B": "Thế kỷ X - XI", "C": "Thế kỷ XV - XVI", "D": "Thế kỷ XIII - XIV"}, "C"),

    ("Ai là người đầu tiên đưa ra thuật ngữ khoa học \"Kinh tế chính trị\"?",
     {"A": "Francois Quesney", "B": "William Petty", "C": "Tomas Mun", "D": "Autoine de Montchrétien"}, "D"),

    ("Theo quy luật giá trị, để tránh không bị phá sản thì người sản xuất sẽ phải làm gì?",
     {"A": "Tìm cách làm cho giá trị cá biệt của mình nhỏ hơn hoặc bằng giá trị xã hội", "B": "Tìm cách làm cho giá trị cá biệt của mình cao nhất trên thị trường", "C": "Tìm cách làm cho giá trị cá biệt của mình cao hơn giá trị xã hội", "D": "Tìm cách giữ nguyên giá trị cá biệt của mình"}, "A"),
]

def normalize_question(text):
    """Create a normalized version for deduplication."""
    text = re.sub(r'[^\w\sÀ-ɏ]', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.lower().strip()

def main():
    # Deduplicate
    seen = {}
    unique_questions = []

    for q_data in MANUAL_QUESTIONS:
        question, options, correct = q_data
        norm = normalize_question(question)
        if norm not in seen:
            seen[norm] = len(unique_questions)
            unique_questions.append({
                'question': question,
                'options': options,
                'correct': correct,
                'multi': False
            })

    print(f"Total unique questions: {len(unique_questions)}")

    # Sort alphabetically
    unique_questions.sort(key=lambda x: normalize_question(x['question']))

    # Generate beautiful markdown
    output = """# MLN122 - Tổng Hợp Câu Hỏi Ôn Tập

> **Môn:** Kinh Tế Chính Trị Mác - Lênin
> **Nguồn:** Tổng hợp từ các bài kiểm tra và quiz
> **Tổng số câu:** {total}

---

""".format(total=len(unique_questions))

    for i, q in enumerate(unique_questions, 1):
        output += f"## Câu {i}\n\n"
        output += f"{q['question']}\n\n"

        # Output options
        for opt_letter in ['A', 'B', 'C', 'D']:
            if opt_letter in q['options']:
                is_correct = q['correct'] == opt_letter
                marker = "**T**" if is_correct else " "
                output += f"- [{marker}] {q['options'][opt_letter]}\n"

        output += "\n---\n\n"

    # Write output
    output_path = "MLN122_TongHop_CauHoi.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(output)

    print(f"\nOutput written to: {output_path}")

if __name__ == "__main__":
    main()
