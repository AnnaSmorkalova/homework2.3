files = ['1.txt', '2.txt', '3.txt']

file_info = []

for filename in files:
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        file_info.append({
            'name': filename,
            'line_count': len(lines),
            'content': lines
        })


def get_line_count(item):
    return item['line_count']


sorted_files = sorted(file_info, key=get_line_count)

with open('final_file.txt', 'w', encoding='utf-8') as result_file:
    for i, file_data in enumerate(sorted_files):
        result_file.write(file_data['name'] + '\n')
        result_file.write(str(file_data['line_count']) + '\n')

        for line in file_data['content']:
            result_file.write(line)

        if i < len(sorted_files) - 1:
            result_file.write('\n')