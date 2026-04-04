import os
import shutil
from pathlib import Path

class FileProcessor:
    def __init__(self, source_dir):
        self.source_dir = Path(source_dir)
    
    def bulk_rename(self, pattern, replace_with):
        count = 0
        for file in self.source_dir.glob('*'):
            if file.is_file() and pattern in file.name:
                new_name = file.name.replace(pattern, replace_with)
                file.rename(file.parent / new_name)
                print(f"✓ Renamed: {file.name}")
                count += 1
        return count
    
    def organize_by_ext(self):
        count = 0
        for file in self.source_dir.glob('*'):
            if file.is_file():
                ext = file.suffix[1:] if file.suffix else 'other'
                ext_folder = self.source_dir / ext
                ext_folder.mkdir(exist_ok=True)
                shutil.move(str(file), str(ext_folder / file.name))
                print(f"✓ Moved: {file.name}")
                count += 1
        return count
    
    def backup_files(self, backup_dir='backup'):
        backup_path = self.source_dir / backup_dir
        backup_path.mkdir(exist_ok=True)
        
        count = 0
        for file in self.source_dir.glob('*'):
            if file.is_file():
                shutil.copy2(str(file), str(backup_path / file.name))
                print(f"✓ Backed up: {file.name}")
                count += 1
        return count

if __name__ == "__main__":
    # Create test folder
    os.makedirs("test_files", exist_ok=True)
    
    # Create sample files
    for i in range(3):
        with open(f"test_files/doc_{i}.txt", "w") as f:
            f.write(f"Sample {i}")
    
    processor = FileProcessor("test_files")
    
    print("File Processor - Automation Script")
    print("=" * 50)
    
    print("\n1. Bulk Rename:")
    processor.bulk_rename("doc_", "file_")
    
    print("\n2. Backup Files:")
    processor.backup_files()
    
    print("\n✓ Complete!")