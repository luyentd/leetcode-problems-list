import csv

def parse_list_txt(input_file, output_file):
    problems = []

    with open(input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # loại bỏ các dòng trắng thừa cuối file nếu có
    lines = [line.strip() for line in lines if line.strip() != "" or line == "\n"]

    # duyệt 4 dòng một nhóm
    for i in range(0, len(lines), 4):
        if i + 2 >= len(lines):
            break

        # Dòng 1: "1. Two Sum"
        first_line = lines[i].strip()
        if "." in first_line:
            idx, title = first_line.split(".", 1)
            idx = idx.strip()
            title = title.strip()
        else:
            continue

        # Dòng 2: phần trăm
        percent = lines[i+1].strip()

        # Dòng 3: mức độ
        level = lines[i+2].strip()

        problems.append([idx, title, percent, level])

    # ghi ra file CSV
    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Số thứ tự", "Tên bài", "Phần trăm", "Mức độ"])
        writer.writerows(problems)

if __name__ == "__main__":
    parse_list_txt("leetcode_problems_list.txt", "problem.csv")
