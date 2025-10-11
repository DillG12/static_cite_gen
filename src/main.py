from textnode import TextNode
from textnode import TextType
from html_funcs import markdown_to_html_node
import re
import os
import shutil
import sys

def initial_dest_prep(destination):
    if os.path.exists(destination):
        shutil.rmtree(destination)
        os.mkdir(destination)


def copy_files_recursive(source_dir_path, dest_dir_path):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for filename in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        print(f" * {from_path} -> {dest_path}")
        if os.path.isfile(from_path):
            shutil.copy(from_path, dest_path)
        else:
            copy_files_recursive(from_path, dest_path)

def extract_title(markdown):
    for line in markdown.splitlines():
        if line.startswith("# "):
           title = line[2:]
           clean_title = title.strip()
           return clean_title
        
    raise Exception("No title found")
        
def generate_page(from_path, template_path, dest_path, basepath):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}.")
    with open(from_path, "r") as file:
        md = file.read()
    with open(template_path, "r") as temp_file:
        temp_content = temp_file.read()
    node = markdown_to_html_node(md)
    html = node.to_html()
    title = extract_title(md)
    new_temp = temp_content.replace("{{ Title }}", title)
    full_page = new_temp.replace("{{ Content }}", html)
    full_page = full_page.replace('href="/', f'href="{basepath}')
    full_page = full_page.replace('src="/', f'src="{basepath}')
    try:
        os.makedirs(os.path.dirname(dest_path), exist_ok=True)
        with open(dest_path, "w") as f:
            f.write(full_page)
    except OSError as e:
        raise OSError(f"Failed to write {dest_path}: {e}") from e
    
def render_all_content(content_dir, out_dir, template_path, basepath):
    if not os.path.exists(content_dir):
        return
    for root, _, files in os.walk(content_dir):
        for file in files:
            if file.endswith(".md"):
                md_path = os.path.join(root, file)
                print(md_path)
                rel = os.path.relpath(md_path, content_dir)
                rel_html = rel[:-3] + ".html"
                dest_path = os.path.join(out_dir, rel_html)
                print(dest_path)
                os.makedirs(os.path.dirname(dest_path), exist_ok=True)
                generate_page(md_path, template_path, dest_path, basepath)

            
    

        
dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
template_path = "./template.html"




    


def main():
    if len(sys.argv) < 2:
        basepath = "/"
    else:
        basepath = sys.argv[1]
    if not basepath.startswith("/"):
        basepath = "/" + basepath
    if not basepath.endswith("/"):
        basepath = basepath + "/"

    
    initial_dest_prep(dir_path_docs)
    copy_files_recursive(dir_path_static, dir_path_docs)
    render_all_content(dir_path_content, dir_path_docs, template_path, basepath)
    generate_page(
        os.path.join(dir_path_content, "index.md"), 
        template_path, 
        os.path.join(dir_path_docs, "index.html"),
        basepath
        )


if __name__ == "__main__":
    main()
