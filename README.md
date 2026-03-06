Repo Whisperer 🚀 (仓库低语者)

在 AI 编程时代，如何优雅地把一整个项目的代码喂给大模型？
Repo Whisperer 是一个极简、炫酷的命令行工具，它能一键扫描你的代码目录，自动过滤垃圾文件，并将所有核心代码打包成完美的 Markdown 上下文，供 ChatGPT / Claude 等大模型直接阅读。

✨ 特性

🎨 炫酷终端 UI：基于 rich 库，提供直观的彩色目录树展示。

🛡️ 智能过滤：自动跳过 .git, __pycache__, node_modules 以及二进制文件。

⚡ 开箱即用：无需配置 API Key，纯本地提取。

🛠️ 安装

# 克隆仓库
git clone [https://github.com/你的用户名/repo-whisperer.git](https://github.com/你的用户名/repo-whisperer.git)
cd repo-whisperer

# 安装依赖项 (建议在虚拟环境中运行)
pip install -r requirements.txt


🚀 快速使用

在你的任意代码项目目录下运行：

python 路径/到/whisperer.py


或者指定某个文件夹：

python whisperer.py ../my-other-project


程序运行后，会在当前目录下生成一个 ai_context.txt 文件。直接打开它，全选复制，发送给 AI 吧！