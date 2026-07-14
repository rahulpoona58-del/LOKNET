import os
import re

workspace_dir = r"c:\Users\rahul\Desktop\VSCode_Projects\LOKNET"
output_file = r"C:\Users\rahul\.gemini\antigravity\brain\9092f077-b544-4707-9a0a-cf5d908b628d\scratch\audit_evidence.txt"

def count_source_files(path, extensions):
    count = 0
    files_list = []
    for root, dirs, files in os.walk(path):
        if "node_modules" in root or ".next" in root or "__pycache__" in root or "dist" in root:
            continue
        for f in files:
            if any(f.endswith(ext) for ext in extensions):
                count += 1
                files_list.append(os.path.relpath(os.path.join(root, f), workspace_dir))
    return count, files_list

def extract_endpoints(file_path):
    endpoints = []
    if not os.path.exists(file_path):
        return endpoints
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    matches = re.findall(r"@(app|router)\.(get|post|put|delete|patch|websocket)\(\s*[\"']([^\"']+)[\"']", content)
    for match in matches:
        endpoints.append(f"{match[1].upper()} {match[2]}")
    return endpoints

def extract_db_tables(file_path):
    tables = []
    if not os.path.exists(file_path):
        return tables
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    matches = re.findall(r"class\s+([A-Za-z0-9_]+)\(Base\):", content)
    for match in matches:
        tables.append(match)
    # Also support class model without Base
    matches2 = re.findall(r"class\s+(Db[A-Za-z0-9_]+)", content)
    for m in matches2:
        if m not in tables:
            tables.append(m)
    return list(set(tables))

def scan_nextjs_routes(app_dir):
    pages = []
    layouts = []
    for root, dirs, files in os.walk(app_dir):
        if "node_modules" in root or ".next" in root:
            continue
        for f in files:
            if f in ["page.tsx", "page.js"]:
                pages.append(os.path.relpath(os.path.join(root, f), app_dir))
            elif f in ["layout.tsx", "layout.js"]:
                layouts.append(os.path.relpath(os.path.join(root, f), app_dir))
    return pages, layouts

results = []

services = ["auth-service", "gis-service", "digital-twin-service", "ai-service", "project-service", "api-gateway"]
for s in services:
    path = os.path.join(workspace_dir, "services", s)
    src_ext = [".py", ".ts", ".js"]
    cnt, files = count_source_files(path, src_ext)
    
    main_file = ""
    for mf in ["main.py", "src/index.ts", "index.ts"]:
        if os.path.exists(os.path.join(path, mf)):
            main_file = mf
            break
            
    endpoints = []
    if main_file:
        endpoints = extract_endpoints(os.path.join(path, main_file))
        
    tables = []
    models_path = os.path.join(path, "models.py")
    if os.path.exists(models_path):
        tables = extract_db_tables(models_path)
        
    results.append(f"SERVICE: {s}")
    results.append(f"Folder Path: services/{s}")
    results.append(f"Main Files: {main_file}")
    results.append(f"Source Files Count: {cnt}")
    results.append("Source Files:")
    for f in files:
        results.append(f"  - {f}")
    results.append(f"Endpoints Count: {len(endpoints)}")
    results.append("Endpoints:")
    for ep in endpoints:
        results.append(f"  - {ep}")
    results.append(f"Database Tables Count: {len(tables)}")
    results.append("Database Tables:")
    for tb in tables:
        results.append(f"  - {tb}")
    results.append("-" * 50)

apps = ["citizen-web", "admin-web", "developer-portal"]
for a in apps:
    path = os.path.join(workspace_dir, "apps", a)
    src_ext = [".ts", ".tsx", ".js", ".jsx"]
    cnt, files = count_source_files(path, src_ext)
    pages, layouts = scan_nextjs_routes(os.path.join(path, "src"))
    
    results.append(f"APPLICATION: {a}")
    results.append(f"Folder Path: apps/{a}")
    results.append(f"Source Files Count: {cnt}")
    results.append(f"Pages Count: {len(pages)}")
    results.append("Pages:")
    for p in pages:
        results.append(f"  - {p}")
    results.append(f"Layouts Count: {len(layouts)}")
    results.append("Layouts:")
    for l in layouts:
        results.append(f"  - {l}")
    results.append("-" * 50)

os.makedirs(os.path.dirname(output_file), exist_ok=True)
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(results))
print("Scanned successfully.")
