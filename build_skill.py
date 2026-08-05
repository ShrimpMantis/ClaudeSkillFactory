import os
import zipfile

def package_claude_skill():
    folder_to_zip = "stMemeFactory"
    output_zip = "90s-tng-meme-factory.zip"
    
    if not os.path.exists(folder_to_zip):
        print(f"❌ Error: Cannot find folder '{folder_to_zip}'")
        print("Please ensure your folder is named exactly that and contains your SKILL.md file.")
        return

    print(f"📦 Packaging '{folder_to_zip}' into Claude Skill format...")
    
    with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk(folder_to_zip):
            for file in files:
                file_path = os.path.join(root, file)
                # Keep the internal zip structure relative to the folder
                arcname = os.path.relpath(file_path, os.path.dirname(folder_to_zip))
                zipf.write(file_path, arcname)
                print(f" ➕ Added: {file}")
                
    print(f"🚀 Success! Your Claude Skill is ready: '{output_zip}'")
    print("👉 Next Step: Go to Claude > Customize > Skills and upload this zip file.")

if __name__ == "__main__":
    package_claude_skill()
