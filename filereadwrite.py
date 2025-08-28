def modify_file_content(input_filename, output_filename):
    # Opening the input file in read mode
    infile = open(input_filename, 'r')
    lines = infile.readlines()
    infile.close()

    # Modifying the content
    modified_lines = []
    index = 1
    for line in lines:
        modified_line = str(index) + ": " + line.upper()
        modified_lines.append(modified_line)
        index += 1

    # Modified content to the output file
    outfile = open(output_filename, 'w')
    outfile.writelines(modified_lines)
    outfile.close()
    print("Modified content has been written to '" + output_filename + "'.")

# Example
modify_file_content('original.txt', 'modified.txt')
