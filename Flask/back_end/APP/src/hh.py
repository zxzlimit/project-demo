from docx import Document
from docx.shared import Cm
from docx.shared import Pt,RGBColor#字号，颜色



def Word_Processing(zbh,name,xhgg,jcrq,czr,sydd,bbr,zzc,zzrq,t1,t2,t3,t4,t5,sydw):

    path = r'./APP/src/模板.docx'
    doc = Document(path)

    # 先替换红色的字
    for paragraph in doc.paragraphs:
            if 'A' in paragraph.text and paragraph.runs[0].font.color.rgb == (255, 0, 0):
                paragraph.text = paragraph.text.replace('A', '编号:'+ zbh)
                paragraph.runs[0].font.bold = True
                paragraph.runs[0].font.size = Pt(26)
                paragraph.runs[0].font.name = '宋体'


            if '挖掘机' in paragraph.text and paragraph.runs[0].font.color.rgb == (255, 0, 0):
                paragraph.text = paragraph.text.replace('挖掘机', name)
                paragraph.runs[0].font.bold = True
                paragraph.runs[0].font.size = Pt(26)
                paragraph.runs[0].font.name = '宋体'

            if 'B' in paragraph.text and paragraph.runs[0].font.color.rgb == (255, 0, 0):
                paragraph.text = paragraph.text.replace('B',"(" + xhgg + ")")
                paragraph.runs[0].font.bold = True
                paragraph.runs[0].font.size = Pt(24)
                paragraph.runs[0].font.name = '宋体'

            if 'C' in paragraph.text and paragraph.runs[0].font.color.rgb == (255, 0, 0):
                paragraph.text = paragraph.text.replace('C', "   104国道新昌莊前至关岭段改建工程EPC02标                           自编号：" + zbh)
                paragraph.runs[0].font.size = Pt(10)
                paragraph.runs[0].font.name = '宋体'

    for section in doc.sections:
        for paragraph in section.footer.paragraphs:
            if 'C' in paragraph.text and paragraph.runs[0].font.color.rgb == (255, 0, 0):
                paragraph.text = paragraph.text.replace('C', "   104国道新昌莊前至关岭段改建工程EPC02标                             自编号：" + zbh)


    #替换表格中的内容
    #设备名称
    doc.tables[0].cell(2, 2).paragraphs[0].add_run(name)
    doc.tables[0].cell(2, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(2, 2).paragraphs[0].runs[0].font.name = '宋体'
    #型号规格
    doc.tables[0].cell(2, 4).paragraphs[0].add_run(xhgg)
    doc.tables[0].cell(2, 4).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(2, 4).paragraphs[0].runs[0].font.name = '宋体'
    #自编号
    doc.tables[0].cell(2, 6).paragraphs[0].add_run(zbh)
    doc.tables[0].cell(2, 6).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(2, 6).paragraphs[0].runs[0].font.name = '宋体'
    #制造厂
    doc.tables[0].cell(3, 2).paragraphs[0].add_run(zzc)
    doc.tables[0].cell(3, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(3, 2).paragraphs[0].runs[0].font.name = '宋体'
    #制造日期
    doc.tables[0].cell(4, 2).paragraphs[0].add_run(zzrq)
    doc.tables[0].cell(4, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(4, 2).paragraphs[0].runs[0].font.name = '宋体'
    #出厂日期
    doc.tables[0].cell(4, 4).paragraphs[0].add_run(zzrq)
    doc.tables[0].cell(4, 4).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(4, 4).paragraphs[0].runs[0].font.name = '宋体'
    # 验收日期
    doc.tables[0].cell(5, 2).paragraphs[0].add_run(jcrq)
    doc.tables[0].cell(5, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(5, 2).paragraphs[0].runs[0].font.name = '宋体'

    #验收里面的设备名称
    doc.tables[0].cell(8, 2).paragraphs[0].add_run(name)
    doc.tables[0].cell(8, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[0].cell(8, 2).paragraphs[0].runs[0].font.name = '宋体'


    # 第二个表格
    # 设备名称
    doc.tables[1].cell(0, 2).paragraphs[0].add_run(name)
    doc.tables[1].cell(0, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(0, 2).paragraphs[0].runs[0].font.name = '宋体'
    #型号规格
    doc.tables[1].cell(0, 4).paragraphs[0].add_run(xhgg)
    doc.tables[1].cell(0, 4).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(0, 4).paragraphs[0].runs[0].font.name = '宋体'
    # 自编号
    doc.tables[1].cell(0, 6).paragraphs[0].add_run(zbh)
    doc.tables[1].cell(0, 6).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(0, 6).paragraphs[0].runs[0].font.name = '宋体'
    # 制造厂
    doc.tables[1].cell(1, 2).paragraphs[0].add_run(zzc)
    doc.tables[1].cell(1, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(1, 2).paragraphs[0].runs[0].font.name = '宋体'
    #出厂日期
    doc.tables[1].cell(1, 4).paragraphs[0].add_run(zzrq)
    doc.tables[1].cell(1, 4).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(1, 4).paragraphs[0].runs[0].font.name = '宋体'
    # 使用地点
    doc.tables[1].cell(1, 6).paragraphs[0].add_run(sydw)
    doc.tables[1].cell(1, 6).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(1, 6).paragraphs[0].runs[0].font.name = '宋体'
    # 操作人
    doc.tables[1].cell(2, 2).paragraphs[0].add_run(czr)
    doc.tables[1].cell(2, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(2, 2).paragraphs[0].runs[0].font.name = '宋体'
    # 进场日期
    doc.tables[1].cell(2, 4).paragraphs[0].add_run(jcrq)
    doc.tables[1].cell(2, 4).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[1].cell(2, 4).paragraphs[0].runs[0].font.name = '宋体'


    # 第三个表格
    #设备名称
    doc.tables[2].cell(0, 1).paragraphs[0].add_run(name)
    doc.tables[2].cell(0, 1).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(0, 1).paragraphs[0].runs[0].font.name = '宋体'
    # 型号规格
    doc.tables[2].cell(0, 3).paragraphs[0].add_run(xhgg)
    doc.tables[2].cell(0, 3).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(0, 3).paragraphs[0].runs[0].font.name = '宋体'
    # 设备编号
    doc.tables[2].cell(0, 7).paragraphs[0].add_run(zbh)
    doc.tables[2].cell(0, 7).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(0, 7).paragraphs[0].runs[0].font.name = '宋体'

    #进场日期
    doc.tables[2].cell(4, 2).paragraphs[0].add_run(jcrq)
    doc.tables[2].cell(4, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(4, 2).paragraphs[0].runs[0].font.name = '宋体'
    # 制造单位
    doc.tables[2].cell(5, 2).paragraphs[0].add_run(zzc)
    doc.tables[2].cell(5, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(5, 2).paragraphs[0].runs[0].font.name = '宋体'

    # 姓名
    doc.tables[2].cell(12, 2).paragraphs[0].add_run(czr)
    doc.tables[2].cell(12, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(12, 2).paragraphs[0].runs[0].font.name = '宋体'
    # 使用班组
    doc.tables[2].cell(15, 2).paragraphs[0].add_run(sydd)
    doc.tables[2].cell(15, 2).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(15, 2).paragraphs[0].runs[0].font.name = '宋体'
    # 负责人
    doc.tables[2].cell(15, 6).paragraphs[0].add_run(bbr)
    doc.tables[2].cell(15, 6).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[2].cell(15, 6).paragraphs[0].runs[0].font.name = '宋体'



    # 第四个表格
    # 设备名称
    doc.tables[3].cell(0, 1).paragraphs[0].add_run(name)
    doc.tables[3].cell(0, 1).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[3].cell(0, 1).paragraphs[0].runs[0].font.name = '宋体'

    doc.tables[3].cell(0, 3).paragraphs[0].add_run(xhgg)
    doc.tables[3].cell(0, 3).paragraphs[0].runs[0].font.size = Pt(10)
    doc.tables[3].cell(0, 3).paragraphs[0].runs[0].font.name = '宋体'


    # 插入图片
    run1 = doc.tables[3].cell(1, 2).paragraphs[0].add_run()
    run1.add_picture(t1, width=Cm(13), height=Cm(18))

    run2 = doc.tables[3].cell(2, 2).paragraphs[0].add_run()
    run2.add_picture(t2, width=Cm(13), height=Cm(18))

    run3 = doc.tables[3].cell(3, 2).paragraphs[0].add_run()
    run3.add_picture(t3, width=Cm(13), height=Cm(18))

    run4 = doc.tables[3].cell(4, 2).paragraphs[0].add_run()
    run4.add_picture(t4, width=Cm(13), height=Cm(18))

    run5 = doc.tables[3].cell(5, 2).paragraphs[0].add_run()
    run5.add_picture(t5, width=Cm(13), height=Cm(18))


    path_zong = f'./APP/static/shebei/{zbh}/{zbh}.docx'

    doc.save(path_zong)


