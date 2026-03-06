import os
import argparse
from pathlib import Path
from rich.console import Console
from rich.tree import Tree
from rich.panel import Panel

# 初始化炫酷的终端输出
console = Console()

# 默认忽略的文件夹和文件扩展名（不喂给大模型）
IGNORE_DIRS = {'.git', '.venv', '__pycache__', 'node_modules', 'dist', 'build'}
IGNORE_EXTS = {'.pyc', '.exe', '.jpg', '.png', '.pdf', '.zip', '.tar', '.gz'}

def is_ignored(path: Path) -> bool:
    """判断文件或文件夹是否应该被忽略"""
    if path.name in IGNORE_DIRS:
        return True
    if path.suffix in IGNORE_EXTS:
        return True
    return False

def build_tree(dir_path: Path, tree: Tree):
    """递归构建目录树展示"""
    paths = sorted(dir_path.iterdir(), key=lambda x: (x.is_file(), x.name))
    for path in paths:
        if is_ignored(path):
            continue
        if path.is_dir():
            branch = tree.add(f"[bold blue]📂 {path.name}[/bold blue]")
            build_tree(path, branch)
        else:
            tree.add(f"[green]📄 {path.name}[/green]")

def generate_prompt(dir_path: Path) -> str:
    """提取所有代码内容拼接成 Prompt"""
    prompt = "以下是我的项目代码，请阅读并理解：\n\n"
    
    paths = sorted(dir_path.rglob('*'))
    for path in paths:
        # 跳过文件夹和被忽略的文件
        if not path.is_file() or any(part in IGNORE_DIRS for part in path.parts) or is_ignored(path):
            continue
            
        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            # 加上分隔符和相对路径
            rel_path = path.relative_to(dir_path)
            prompt += f"--- File: {rel_path} ---\n```\n{content}\n```\n\n"
        except UnicodeDecodeError:
            # 忽略非文本文件（如二进制文件）
            continue
            
    return prompt

def main():
    # 命令行参数解析
    parser = argparse.ArgumentParser(description="🚀 Repo Whisperer: 把代码仓库一键转化为 AI Prompt")
    parser.add_argument("path", nargs="?", default=".", help="要扫描的文件夹路径 (默认: 当前目录)")
    parser.add_argument("-o", "--output", default="ai_context.txt", help="输出的文件名")
    args = parser.parse_args()

    target_dir = Path(args.path).resolve()
    
    if not target_dir.is_dir():
        console.print(f"[bold red]❌ 错误: 找不到文件夹 {target_dir}[/bold red]")
        return

    # 1. 打印炫酷的目录树
    console.print(Panel(f"正在扫描: [bold cyan]{target_dir}[/bold cyan]", title="Repo Whisperer", border_style="green"))
    tree = Tree(f"[bold blue]📂 {target_dir.name}[/bold blue]")
    build_tree(target_dir, tree)
    console.print(tree)
    console.print()

    # 2. 生成并保存 Prompt 内容
    with console.status("[bold yellow]正在提取代码并生成 AI Prompt...[/bold yellow]"):
        full_prompt = generate_prompt(target_dir)
        
        output_path = target_dir / args.output
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_prompt)

    console.print(f"✅ [bold green]大功告成！[/bold green] 代码上下文已保存至: [bold cyan]{output_path}[/bold cyan]")
    console.print("👉 现在你可以打开这个文件，把它复制喂给 ChatGPT/Claude 啦！")

if __name__ == "__main__":
    main()