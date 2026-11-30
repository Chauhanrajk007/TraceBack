# build_full_report.py
import docx
import builder_part1
import builder_chapters_1_to_3
import builder_chapters_4_to_5
import builder_chapters_6_to_9

def main():
    print("Initializing Document...")
    doc = docx.Document()
    
    print("Building Front Matter...")
    h_chapter, h_section, h_subsection, p_body = builder_part1.build_front_matter_and_ch123(doc)
    
    print("Building Chapters 1 to 3...")
    builder_chapters_1_to_3.build_ch1_to_ch3(doc, h_chapter, h_section, h_subsection, p_body)
    
    print("Building Chapters 4 to 5...")
    builder_chapters_4_to_5.build_ch4_to_ch5(doc, h_chapter, h_section, h_subsection, p_body)
    
    print("Building Chapters 6 to 9, References, Base Paper, Appendix...")
    builder_chapters_6_to_9.build_ch6_to_ch9(doc, h_chapter, h_section, h_subsection, p_body)
    
    output_path = "TRACEBACK_URE_PROJECT_REPORT.docx"
    doc.save(output_path)
    print(f"Report saved successfully as {output_path}!")

if __name__ == "__main__":
    main()
