import fitz  # PyMuPDF
from PIL import Image
from rich import print
import os

def extract_pdf_info(pdf_path):
    doc = fitz.open(pdf_path)
    print(f"[bold green]📄 文件名：[/] {os.path.basename(pdf_path)}")
    print(f"📦 页数：{doc.page_count}")
    print(f"📄 Metadata: {doc.metadata}\n")

    for i in range(min(3, doc.page_count)):
        page = doc.load_page(i)
        text = page.get_text()
        print(f"[cyan]🧾 第 {i+1} 页内容：[/]\n{text[:200]}...\n")

        # 保存缩略图
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
        img_path = f"page_{i+1}.png"
        pix.save(img_path)
        print(f"[green]🖼️ 第 {i+1} 页缩略图保存为：{img_path}\n")

    doc.close()

if __name__ == "__main__":
    pdf_path = "sample.pdf"  # 替换为你本地 PDF 路径
    extract_pdf_info(pdf_path)
