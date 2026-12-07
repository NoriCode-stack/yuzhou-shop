# -*- coding: utf-8 -*-
"""生成课程设计报告 Word 文档。"""
from helpers import new_document, page_number_footer, new_section
import r1
import r2

OUT = 'D:/JAVA/yuzhou-shop/docs/钧都优品-课程设计Ⅲ实习报告.docx'


def main():
    doc = new_document()
    r1.cover(doc)
    doc.add_page_break()
    r1.abstract(doc)
    r1.toc(doc)

    sec = new_section(doc)
    page_number_footer(sec, 1)

    r1.chapter1(doc)
    r1.chapter2(doc)
    r1.chapter3(doc)
    r2.chapter4(doc)
    r2.chapter5(doc)
    r2.chapter6(doc)
    r2.chapter7(doc)
    doc.add_page_break()
    r2.references(doc)
    r2.appendix(doc)
    doc.save(OUT)
    print('saved', OUT)


if __name__ == '__main__':
    main()
