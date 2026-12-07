import csv
import hashlib
import os

vfs_data = {}
vfs_hash = "not calculated"
vfs_name = "not loaded"
current_node_id = 1

def load_vfs(file_path: str):
    global vfs_data, vfs_hash, vfs_name 
    
    if not file_path or not os.path.exists(file_path):
        vfs_name = "not found"
        vfs_hash = "N/A"
        vfs_data = {}
        return
    
    vfs_name = os.path.basename(file_path)

    try:
        with open(file_path, "rb") as f:
            file_bytes = f.read()
            vfs_hash = hashlib.sha256(file_bytes).hexdigest()
        vfs_data = {}
        with open(file_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter=';')
            for row in reader:
                node_id = row["id"]
                vfs_data[node_id] = {
                    "id": node_id,
                    "parent_id": row["parent_id"].strip() or None,
                    "name": row["name"].strip(),
                    "type": row["type"].strip(),
                    "content": row.get("content", "").strip()
                }
    except Exception as e:
        vfs_name = "error"
        vfs_hash = f"Error: {e}"
        vfs_data = {}

def resolve_path(current_id, path_str):
    path_parts = path_str.split("/")
    if path_str[0]=="/":
        current_id = 1
    
    for part in path_parts:
        if part == "" or part == ".":
            pass
        elif part == "..":
            """не забыть про ошибку если его не существует или мы в корне"""
            current_id = vfs_data[current_id]["parent_id"]
        else:
            for id in vfs_data.keys():
                is_child = vfs_data[id]["parent_id"] == current_id
                is_this = vfs_data[id]["name"] == part
                if is_child and is_this:
                    current_id = id
                    break
                else:
                    return "__NOT_EXIST__"
                
    return current_id

def get_path(current_id):
    result_path = ""
    for id in vfs_data.keys():
        if vfs_data[id]["parent_id"] == current_id:
            result_path += "\\"
            result_path += vfs_data[current_id]["name"]