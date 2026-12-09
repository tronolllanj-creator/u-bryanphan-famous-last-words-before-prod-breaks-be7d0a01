import os

# Entry program for famous-last-words-before-prod-breaks
# Claims bug fix by deleting the detector, moments before prod breaks.

LINE = "I deleted the memory leak detector, so technically the memory leak is gone forever right before this database migration."  # the entry line

def main():
    # Determine the output directory from environment or default
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    # Path to the required entry file
    file_path = os.path.join(output_dir, 'entry.txt')
    
    # Write exactly one line with a trailing newline
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(LINE + '\n')

if __name__ == '__main__':
    main()
