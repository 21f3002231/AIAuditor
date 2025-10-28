from src.sop_parser import parse_pdf, parse_text_file, combine_rules_and_sops

pdf_text = parse_pdf("sample_sop.pdf")   # place a PDF in backend folder
txt_text = parse_text_file("sample_sop.txt")  # optional text file

manual_rules = "Rule 1: Always validate data.\nRule 2: Report discrepancies immediately."

combined = combine_rules_and_sops(manual_rules, pdf_text + "\n" + txt_text)
print(combined[:500])  # print first 500 characters
