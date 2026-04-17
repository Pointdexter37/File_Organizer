import os
import shutil

#file type mapping
FILE_TYPES = {
    "image" :[".jpg", ".jpeg", ".png", ".gif"],
    "Documents" : [".pdf", ".docx", ".txt"],
    "videos" : [".mp4",".mkv" , ".avi"],
    "Music" :[".mp3", ".wav"]
}

def get_category(file):
    for category , extension in FILE_TYPES.items():
        for ext in extension:
            if file.lower().endswith(ext):
                return category
            
    return "Others"

def organize_folder(path):
    for file in os.listdir(path):
        file_path = os.path.join(path , file)
        
        if os.path.isfile(file_path):
            category = get_category(file)
            
            category_path = os.path.join(path , category)
            
            
            #Create a folder if not exit
            
            if not os.path.exists(category_path):
                os.makedirs(category_path)
                
            
            shutil.move(file_path , os.path.join(category_path, file))
            
            
        print("files are successfully organized")
        
        
if __name__  == "__main__":
    folder_path = input("Enter Foler input: ")
    organize_folder(folder_path)
            